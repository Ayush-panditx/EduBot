from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
import os
import time
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

from chromadb import Documents, EmbeddingFunction, Embeddings
from google import genai as new_genai
from auth import decode_access_token
from metrics import CHAT_QUERIES_TOTAL, VECTOR_SEARCH_DURATION_SECONDS

router = APIRouter()

gemini_api_key = os.getenv("GEMINI_API_KEY")
genai_client = new_genai.Client(api_key=gemini_api_key)

def generate_ai_response_with_resilience(prompt: str) -> str:
    """
    Generates AI response prioritizing 'gemini-3.6-flash'.
    Handles 503 UNAVAILABLE and 429 spikes with automatic retries,
    and seamlessly falls back to backup flash models if gemini-3.6-flash is temporarily unavailable.
    """
    models_to_try = ['gemini-3.6-flash', 'gemini-3.5-flash', 'gemini-3.8-flash']
    last_error = None

    for model_name in models_to_try:
        for attempt in range(2):
            try:
                response = genai_client.models.generate_content(
                    model=model_name,
                    contents=prompt
                )
                if response and response.text:
                    return response.text
            except Exception as e:
                last_error = e
                err_msg = str(e)
                print(f"[AI Generation] {model_name} attempt {attempt+1} encountered: {err_msg[:120]}")
                if any(code in err_msg for code in ["503", "429", "UNAVAILABLE", "ResourceExhausted", "high demand"]):
                    time.sleep(1.0)
                    continue
                else:
                    break

    return f"I'm sorry, I am currently experiencing high demand and cannot answer your question right now. Please try again in a moment. (Error: {str(last_error)})"

chroma_client = chromadb.PersistentClient(path="./chroma_db")

gemini_ef = SentenceTransformerEmbeddingFunction(model_name='all-MiniLM-L6-v2')
collection = chroma_client.get_or_create_collection(name="syllabus_materials", embedding_function=gemini_ef)

class ChatRequest(BaseModel):
    question: str
    subject: str
    classLevel: int

@router.post("/ask")
async def chat_with_edubot(request: ChatRequest, token_payload: dict = Depends(decode_access_token)):
    if token_payload.get("role") != "student":
        raise HTTPException(status_code=403, detail="Only students can chat with EduBOT")

    # 1. Retrieve Context from Vector DB (RAG)
    try:
        with VECTOR_SEARCH_DURATION_SECONDS.labels(subject=request.subject, class_level=str(request.classLevel)).time():
            results = collection.query(
                query_texts=[request.question],
                n_results=3,
                where={"$and": [{"subject": request.subject}, {"classLevel": request.classLevel}]}
            )
    except Exception as e:
        print(f"Vector search exception: {e}")
        CHAT_QUERIES_TOTAL.labels(subject=request.subject, class_level=str(request.classLevel), grounded_context_used="false", status="error").inc()
        raise HTTPException(status_code=500, detail=f"Vector search failed: {str(e)}")

    # 2. Strict Syllabus Constraint Check
    if not results['documents'] or not results['documents'][0]:
        CHAT_QUERIES_TOTAL.labels(subject=request.subject, class_level=str(request.classLevel), grounded_context_used="false", status="restricted").inc()
        answer = "I am restricted to your syllabus! I couldn't find information about this in your study materials. Please ask a question related to your current chapters."
        import datetime
        from database import chats_collection
        import uuid
        chat_doc = {
            "id": str(uuid.uuid4()),
            "student_id": token_payload.get("sub"),
            "student_name": token_payload.get("name"),
            "subject": request.subject,
            "classLevel": request.classLevel,
            "question": request.question,
            "answer": answer,
            "timestamp": datetime.datetime.utcnow().isoformat()
        }
        await chats_collection.insert_one(chat_doc)
        return {"answer": answer, "grounded_context_used": False}

    context = "\n\n".join(results['documents'][0])
    
    # 3. Dynamic Prompt Engineering based on Class Level
    tone_instruction = ""
    if request.classLevel <= 8:
        tone_instruction = "Use simple words, fun analogies, and a very encouraging, engaging tone suitable for middle schoolers."
    else:
        tone_instruction = "Use detailed explanations, scientific formulas where applicable, and a mature academic tone suitable for high schoolers."

    system_prompt = f"""
You are EduBOT, a highly intelligent and engaging tutor for a Class {request.classLevel} student studying {request.subject}.

CRITICAL BUSINESS CONSTRAINT:
You MUST answer the student's question strictly using ONLY the provided Syllabus Context below. 
If the context does not contain the answer, you must refuse to answer and say it is out of syllabus. 
Do not use your own external knowledge to answer facts outside the context.

FORMATTING GUIDELINE:
DO NOT use Markdown (like **bold** or *italics*). DO NOT use LaTeX (like $$math$$). Use plain text and simple spacing. Use CAPITAL LETTERS for emphasis. 

TONE GUIDELINE:
{tone_instruction}

Syllabus Context:
{context}

Student's Question: {request.question}
"""

    # 4. Generate Answer using Gemini (prioritizing gemini-3.6-flash with resilience)
    answer = generate_ai_response_with_resilience(system_prompt)

    import datetime
    from database import chats_collection
    import uuid
    chat_doc = {
        "id": str(uuid.uuid4()),
        "student_id": token_payload.get("sub"),
        "student_name": token_payload.get("name"),
        "subject": request.subject,
        "classLevel": request.classLevel,
        "question": request.question,
        "answer": answer,
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    await chats_collection.insert_one(chat_doc)
    CHAT_QUERIES_TOTAL.labels(subject=request.subject, class_level=str(request.classLevel), grounded_context_used="true", status="answered").inc()
    
    return {"answer": answer, "grounded_context_used": True}


@router.get("/history")
async def get_history(student_id: str = None, token: dict = Depends(decode_access_token)):
    role = token.get("role")
    target_student = student_id
    
    if role == "student":
        target_student = token.get("sub")
    elif role == "teacher":
        if not target_student:
            raise HTTPException(status_code=400, detail="Teacher must provide student_id")
    else:
        raise HTTPException(status_code=403, detail="Unauthorized")
        
    from database import chats_collection, users_collection
    from bson import ObjectId

    possible_ids = [target_student]
    try:
        user_query = [{"id": target_student}, {"email": target_student}]
        if ObjectId.is_valid(target_student):
            user_query.append({"_id": ObjectId(target_student)})
        
        user = await users_collection.find_one({"$or": user_query})
        if user:
            possible_ids.append(str(user["_id"]))
            if user.get("id"):
                possible_ids.append(str(user["id"]))
            if user.get("name"):
                possible_ids.append(user["name"])
    except Exception as e:
        print(f"Error resolving student identifiers: {e}")

    cursor = chats_collection.find({
        "$or": [
            {"student_id": {"$in": possible_ids}},
            {"studentId": {"$in": possible_ids}},
            {"student_name": {"$in": possible_ids}}
        ]
    })
    history = await cursor.to_list(length=1000)
    
    for h in history:
        h["_id"] = str(h["_id"])
        
    history.sort(key=lambda x: x.get("timestamp", ""), reverse=True)
    return history
