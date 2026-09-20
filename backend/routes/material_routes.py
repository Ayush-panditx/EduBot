from fastapi import APIRouter, File, UploadFile, Form, HTTPException, Depends
from pydantic import BaseModel
import shutil
import os
import uuid
import PyPDF2
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

from chromadb import Documents, EmbeddingFunction, Embeddings
from google import genai as new_genai
from database import materials_collection
from auth import decode_access_token
from metrics import MATERIALS_UPLOADED_TOTAL

router = APIRouter()

# Initialize ChromaDB (Local Vector DB)
chroma_client = chromadb.PersistentClient(path="./chroma_db")

gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY not found in environment")

# Initialize modern google-genai client
genai_client = new_genai.Client(api_key=gemini_api_key)



gemini_ef = SentenceTransformerEmbeddingFunction(model_name='all-MiniLM-L6-v2')
collection = chroma_client.get_or_create_collection(name="syllabus_materials", embedding_function=gemini_ef)

# Ensure uploads directory exists
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_material(
    title: str = Form(...),
    subject: str = Form(...),
    classLevel: int = Form(...),
    file: UploadFile = File(...),
    token_payload: dict = Depends(decode_access_token)
):
    if token_payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Only admins can upload materials")

    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    # 1. Save file locally (Option A) or GridFS (Option B). We'll save locally for simplicity and speed.
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")
    
    content = await file.read()
    with open(file_path, "wb") as buffer:
        buffer.write(content)

    # 2. Extract Text from PDF
    extracted_text = ""
    try:
        with open(file_path, "rb") as f:
            pdf_reader = PyPDF2.PdfReader(f)
            for page in pdf_reader.pages:
                text = page.extract_text()
                if text:
                    extracted_text += text + "\n"
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read PDF: {str(e)}")

    if not extracted_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract any text from the PDF")

    # 3. Chunk the text (simple chunking by paragraphs/length)
    # A more robust chunker from LangChain could be used here, but this works for a start.
    chunk_size = 1000
    chunks = [extracted_text[i:i+chunk_size] for i in range(0, len(extracted_text), chunk_size)]
    
    # 4. Insert record into MongoDB with 'uploading' status first
    material_doc = {
        "id": file_id,
        "file_id": file_id,
        "title": title,
        "subject": subject,
        "classLevel": classLevel,
        "uploadedBy": token_payload.get("sub"),
        "file_path": file_path,
        "filename": file.filename,
        "chunks_count": 0,
        "status": "uploading"
    }
    insert_result = await materials_collection.insert_one(material_doc)
    doc_id = insert_result.inserted_id

    # 5. Generate Embeddings & Store in ChromaDB, update status accordingly
    ids = [f"{file_id}_chunk_{i}" for i in range(len(chunks))]
    metadatas = [{"subject": subject, "classLevel": classLevel, "title": title, "file_id": file_id} for _ in chunks]
    try:
        collection.add(
            documents=chunks,
            metadatas=metadatas,
            ids=ids
        )
        await materials_collection.update_one(
            {"_id": doc_id},
            {"$set": {"chunks_count": len(chunks), "status": "success"}}
        )
        MATERIALS_UPLOADED_TOTAL.labels(subject=subject, class_level=str(classLevel), status="success").inc()
    except Exception as e:
        await materials_collection.update_one(
            {"_id": doc_id},
            {"$set": {"status": "failed"}}
        )
        MATERIALS_UPLOADED_TOTAL.labels(subject=subject, class_level=str(classLevel), status="failed").inc()
        raise HTTPException(status_code=500, detail=f"Failed to vectorize text: {str(e)}")

    return {"message": "Material uploaded and vectorized successfully!", "file_id": file_id}

async def sync_past_uploaded_materials():
    """Ensure all materials from ChromaDB and the uploads directory appear in MongoDB."""
    try:
        # 1. Sync any vectors in ChromaDB that are missing from MongoDB
        meta = collection.get(include=["metadatas"])
        fids = {}
        for m in meta.get("metadatas", []):
            fid = m.get("file_id")
            if fid:
                fids.setdefault(fid, []).append(m)

        import glob
        for fid, ms in fids.items():
            sample = ms[0]
            existing = await materials_collection.find_one({
                "$or": [{"file_path": {"$regex": fid}}, {"file_id": fid}, {"id": fid}]
            })
            if not existing:
                matches = glob.glob(f"{UPLOAD_DIR}/{fid}*")
                file_path = matches[0].replace("\\", "/") if matches else f"{UPLOAD_DIR}/{fid}_{sample.get('title')}.pdf"
                filename = os.path.basename(file_path).split("_", 1)[-1] if "_" in os.path.basename(file_path) else os.path.basename(file_path)
                doc = {
                    "id": fid,
                    "file_id": fid,
                    "title": sample.get("title", "Science"),
                    "subject": sample.get("subject", "Science"),
                    "classLevel": int(sample.get("classLevel", 6)),
                    "file_path": file_path,
                    "filename": filename,
                    "chunks_count": len(ms),
                    "status": "success"
                }
                await materials_collection.insert_one(doc)
            else:
                if existing.get("chunks_count") != len(ms):
                    await materials_collection.update_one(
                        {"_id": existing["_id"]},
                        {"$set": {"chunks_count": len(ms), "status": "success"}}
                    )

        # 2. Sync any standalone PDF files in uploads/ that aren't tracked
        all_pdfs = [p.replace("\\", "/") for p in glob.glob(f"{UPLOAD_DIR}/*.pdf")]
        for p in all_pdfs:
            base = os.path.basename(p)
            if base.startswith("dummy"):
                continue
            parts = base.split("_", 1)
            fid = parts[0] if len(parts) > 1 else str(uuid.uuid4())
            fname = parts[1] if len(parts) > 1 else base

            existing = await materials_collection.find_one({
                "$or": [{"file_path": p}, {"filename": fname}]
            })
            if not existing:
                class_num = 6
                for c in ["6", "7", "8", "9", "10", "11", "12"]:
                    if f" {c}" in fname or f"_{c}" in fname or f"-{c}" in fname:
                        class_num = int(c)
                        break
                subject = "Science"
                for s in ["Science", "Mathematics", "Hindi", "English", "Social Science", "Sanskrit"]:
                    if s.lower() in fname.lower():
                        subject = s
                        break
                doc = {
                    "id": fid,
                    "file_id": fid,
                    "title": f"{subject} Class {class_num}",
                    "subject": subject,
                    "classLevel": class_num,
                    "file_path": p,
                    "filename": fname,
                    "chunks_count": 0,
                    "status": "success"
                }
                await materials_collection.insert_one(doc)
    except Exception as e:
        print(f"Error syncing past materials: {e}")

@router.get("/")
async def get_materials(sync: bool = False, token_payload: dict = Depends(decode_access_token)):
    if token_payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Only admins can view materials")
        
    # Sync if requested or if collection is empty
    count = await materials_collection.count_documents({})
    if sync or count == 0:
        await sync_past_uploaded_materials()

    cursor = materials_collection.find({}).sort("classLevel", 1)
    materials = await cursor.to_list(length=1000)
    
    result = []
    for m in materials:
        result.append({
            "id": str(m.get("_id")),
            "title": m.get("title"),
            "subject": m.get("subject"),
            "classLevel": m.get("classLevel"),
            "filename": m.get("filename"),
            "chunks_count": m.get("chunks_count", 0),
            "status": m.get("status", "success")
        })
    return result

@router.get("/student")
async def get_materials_student(classLevel: int, subject: str, token_payload: dict = Depends(decode_access_token)):
    if token_payload.get("role") != "student":
        raise HTTPException(status_code=403, detail="Only students can view materials")
        
    cursor = materials_collection.find({"classLevel": classLevel, "subject": subject})
    materials = await cursor.to_list(length=1000)
    
    result = []
    for m in materials:
        import os
        base = os.path.basename(m.get("file_path", "")) if m.get("file_path") else m.get("filename")
        result.append({
            "id": str(m.get("_id")),
            "title": m.get("title"),
            "subject": m.get("subject"),
            "classLevel": m.get("classLevel"),
            "filename": m.get("filename"),
            "download_name": base
        })
    return result

@router.delete("/{material_id}")
async def delete_material(material_id: str, token_payload: dict = Depends(decode_access_token)):
    if token_payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Only admins can delete materials")
        
    from bson import ObjectId
    try:
        obj_id = ObjectId(material_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid material ID")
        
    material = await materials_collection.find_one({"_id": obj_id})
    if not material:
        raise HTTPException(status_code=404, detail="Material not found")
        
    # Delete from MongoDB
    await materials_collection.delete_one({"_id": obj_id})
    
    # Try to delete from ChromaDB by file_id or classLevel
    try:
        if material.get("file_id"):
            collection.delete(where={"file_id": material.get("file_id")})
        elif material.get("classLevel") is not None:
            collection.delete(where={"classLevel": int(material.get("classLevel"))})
    except Exception as e:
        print(f"Error deleting from ChromaDB: {e}")
        
    # Try to delete local file
    try:
        file_path = material.get("file_path")
        if file_path:
            for fp in [file_path, file_path.replace("/", "\\"), file_path.replace("\\", "/")]:
                if os.path.exists(fp):
                    os.remove(fp)
                    break
    except Exception as e:
        print(f"Error removing local file: {e}")
        
    return {"message": "Material deleted successfully"}
        
    return {"message": "Material deleted successfully"}

