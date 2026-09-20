from fastapi import APIRouter, HTTPException, Depends, File, UploadFile, Form
from pydantic import BaseModel
from typing import List, Optional
import uuid
import os
import shutil
from auth import decode_access_token
from database import db

router = APIRouter()
quizzes_collection = db["quizzes"]
submissions_collection = db["quiz_submissions"]
papers_collection = db["question_papers"]
paper_submissions_collection = db["paper_submissions"]

# Ensure uploads directory for papers exists
UPLOAD_DIR = "uploads/papers"
ANSWERS_DIR = "uploads/answers"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(ANSWERS_DIR, exist_ok=True)

class Question(BaseModel):
    text: str
    options: List[str]
    correctAnswerIndex: int

class QuizCreate(BaseModel):
    title: str
    classLevel: int
    subject: str
    questions: List[Question]

class QuizSubmit(BaseModel):
    answers: List[int]

@router.post("/quiz")
async def create_quiz(quiz: QuizCreate, token: dict = Depends(decode_access_token)):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can create quizzes")
        
    quiz_dict = quiz.model_dump()
    quiz_dict["id"] = str(uuid.uuid4())
    quiz_dict["teacher_id"] = token.get("sub")
    
    await quizzes_collection.insert_one(quiz_dict)
    return {"message": "Quiz created successfully", "id": quiz_dict["id"]}

@router.get("/quiz")
async def get_quizzes(classLevel: int, subject: str, token: dict = Depends(decode_access_token)):
    cursor = quizzes_collection.find({"classLevel": classLevel, "subject": subject})
    quizzes = await cursor.to_list(length=1000)
    
    # Strip correct answers if student
    is_student = token.get("role") == "student"
    result = []
    for q in quizzes:
        q_out = {
            "id": q["id"],
            "title": q["title"],
            "classLevel": q["classLevel"],
            "subject": q["subject"],
            "questions": []
        }
        for idx, qt in enumerate(q["questions"]):
            clean_q = {"text": qt["text"], "options": qt["options"]}
            if not is_student:
                clean_q["correctAnswerIndex"] = qt["correctAnswerIndex"]
            q_out["questions"].append(clean_q)
        result.append(q_out)
        
    return result

@router.post("/quiz/{quiz_id}/submit")
async def submit_quiz(quiz_id: str, submission: QuizSubmit, token: dict = Depends(decode_access_token)):
    if token.get("role") != "student":
        raise HTTPException(status_code=403, detail="Only students can submit quizzes")
        
    quiz = await quizzes_collection.find_one({"id": quiz_id})
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
        
    # Grade it
    score = 0
    total = len(quiz["questions"])
    for i, ans in enumerate(submission.answers):
        if i < total and quiz["questions"][i]["correctAnswerIndex"] == ans:
            score += 1
            
    sub_dict = {
        "id": str(uuid.uuid4()),
        "quiz_id": quiz_id,
        "quiz_title": quiz["title"],
        "student_id": token.get("sub"),
        "student_name": token.get("name"),
        "classLevel": quiz["classLevel"],
        "subject": quiz["subject"],
        "score": score,
        "total": total
    }
    
    await submissions_collection.insert_one(sub_dict)
    return {"message": "Quiz submitted", "score": score, "total": total}

@router.get("/submissions")
async def get_submissions(token: dict = Depends(decode_access_token)):
    query = {}
    role = token.get("role")
    if role == "student":
        sub_id = token.get("sub")
        query["$or"] = [{"student_id": sub_id}, {"studentId": sub_id}]
        
    cursor = submissions_collection.find(query)
    subs = await cursor.to_list(length=1000)
    
    result = []
    for s in subs:
        raw_class = s.get("classLevel") if s.get("classLevel") is not None else s.get("class", "")
        clean_class = str(raw_class).replace("Class", "").strip()

        result.append({
            "id": str(s.get("id") or s.get("_id")),
            "quiz_title": s.get("quiz_title") or s.get("quizTitle") or "Quiz",
            "student_id": str(s.get("student_id") or s.get("studentId") or ""),
            "student_name": s.get("student_name") or s.get("studentName") or "Student",
            "classLevel": clean_class,
            "subject": s.get("subject", "General"),
            "score": s.get("score", 0),
            "total": s.get("total") if s.get("total") is not None else s.get("maxScore", 0)
        })
    return result

@router.post("/paper")
async def upload_paper(
    title: str = Form(...),
    subject: str = Form(...),
    classLevel: int = Form(...),
    file: UploadFile = File(...),
    token: dict = Depends(decode_access_token)
):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can upload papers")
        
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")
    
    content = await file.read()
    
    with open(file_path, "wb") as buffer:
    
        buffer.write(content)
        
    paper_doc = {
        "id": file_id,
        "title": title,
        "subject": subject,
        "classLevel": classLevel,
        "file_path": file_path,
        "filename": file.filename,
        "teacher_id": token.get("sub")
    }
    
    await papers_collection.insert_one(paper_doc)
    return {"message": "Question paper uploaded", "id": file_id}

@router.get("/paper")
async def get_papers(classLevel: int, subject: str, token: dict = Depends(decode_access_token)):
    cursor = papers_collection.find({"classLevel": classLevel, "subject": subject})
    papers = await cursor.to_list(length=1000)
    
    result = []
    for p in papers:
        result.append({
            "id": p["id"],
            "title": p["title"],
            "subject": p["subject"],
            "classLevel": p["classLevel"],
            "filename": p["filename"]
        })
    return result

@router.post("/paper/{paper_id}/submit")
async def submit_paper_answer(
    paper_id: str,
    file: UploadFile = File(...),
    token: dict = Depends(decode_access_token)
):
    if token.get("role") != "student":
        raise HTTPException(status_code=403, detail="Only students can submit answers")
    
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(ANSWERS_DIR, unique_filename)
    
    content = await file.read()
    
    with open(file_path, "wb") as buffer:
    
        buffer.write(content)
        
    paper = await papers_collection.find_one({"id": paper_id})
    paper_title = paper.get("title") if paper else "Question Paper"
    class_level = paper.get("classLevel") if paper else None
    subject = paper.get("subject") if paper else None

    submission = {
        "id": str(uuid.uuid4()),
        "paper_id": paper_id,
        "paper_title": paper_title,
        "classLevel": class_level,
        "subject": subject,
        "student_id": token.get("sub"),
        "student_name": token.get("name"),
        "filename": unique_filename,
        "original_filename": file.filename,
        "marks": None,
        "status": "submitted"
    }
    
    await paper_submissions_collection.insert_one(submission)
    return {"message": "Answer uploaded successfully", "id": submission["id"]}

@router.get("/paper/submissions")
async def get_paper_submissions(token: dict = Depends(decode_access_token)):
    role = token.get("role")
    if role not in ("teacher", "student"):
        raise HTTPException(status_code=403, detail="Unauthorized")
    
    query = {}
    if role == "student":
        query["student_id"] = token.get("sub")

    cursor = paper_submissions_collection.find(query)
    submissions = await cursor.to_list(length=1000)
    
    result = []
    for sub in submissions:
        # Get paper details to ensure classLevel and subject are always populated
        paper = await papers_collection.find_one({"id": sub.get("paper_id")})
        paper_title = (paper.get("title") if paper else None) or sub.get("paper_title") or "Question Paper"
        class_level = sub.get("classLevel") if sub.get("classLevel") is not None else (paper.get("classLevel") if paper else "")
        subject = sub.get("subject") or (paper.get("subject") if paper else "")

        result.append({
            "id": str(sub.get("id") or sub.get("_id")),
            "paper_id": sub.get("paper_id"),
            "paper_title": paper_title,
            "classLevel": str(class_level) if class_level is not None else "",
            "subject": str(subject) if subject else "",
            "student_id": str(sub.get("student_id", "")),
            "student_name": sub.get("student_name", "Student"),
            "filename": sub.get("filename", ""),
            "original_filename": sub.get("original_filename", ""),
            "marks": sub.get("marks"),
            "status": sub.get("status", "submitted")
        })
    return result

class GradeSubmit(BaseModel):
    marks: str

@router.put("/paper/submissions/{submission_id}/marks")
async def grade_paper_submission(submission_id: str, grade: GradeSubmit, token: dict = Depends(decode_access_token)):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can grade papers")
        
    result = await paper_submissions_collection.update_one(
        {"id": submission_id},
        {"$set": {"marks": grade.marks, "status": "graded"}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Submission not found")
        
    return {"message": "Marks assigned successfully"}

@router.put("/quiz/{quiz_id}")
async def update_quiz(quiz_id: str, quiz: QuizCreate, token: dict = Depends(decode_access_token)):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can update quizzes")
        
    quiz_dict = quiz.model_dump()
    # Ensure ID doesn't change
    result = await quizzes_collection.update_one(
        {"id": quiz_id},
        {"$set": {
            "title": quiz_dict["title"],
            "classLevel": quiz_dict["classLevel"],
            "subject": quiz_dict["subject"],
            "questions": quiz_dict["questions"]
        }}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Quiz not found")
        
    return {"message": "Quiz updated successfully"}

@router.delete("/quiz/{quiz_id}")
async def delete_quiz(quiz_id: str, token: dict = Depends(decode_access_token)):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can delete quizzes")
        
    result = await quizzes_collection.delete_one({"id": quiz_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Quiz not found")
        
    # Cascading delete for submissions
    await submissions_collection.delete_many({"quiz_id": quiz_id})
    
    return {"message": "Quiz deleted successfully"}

@router.delete("/paper/{paper_id}")
async def delete_paper(paper_id: str, token: dict = Depends(decode_access_token)):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can delete papers")
    
    result = await papers_collection.delete_one({"id": paper_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Paper not found")
        
    # Cascading delete for paper submissions
    await paper_submissions_collection.delete_many({"paper_id": paper_id})
    
    return {"message": "Paper deleted successfully"}

from typing import Optional

@router.put("/paper/{paper_id}")
async def update_paper(
    paper_id: str, 
    title: str = Form(...), 
    file: Optional[UploadFile] = File(None), 
    token: dict = Depends(decode_access_token)
):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can update papers")
    
    update_data = {"title": title}
    
    if file:
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are supported")
        
        file_path = os.path.join(UPLOAD_DIR, f"{paper_id}_{file.filename}")
        content = await file.read()
        with open(file_path, "wb") as buffer:
            buffer.write(content)
            
        update_data["filename"] = file.filename
        update_data["file_path"] = file_path
        
    result = await papers_collection.update_one(
        {"id": paper_id},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Paper not found")
    return {"message": "Paper updated successfully"}


@router.delete("/submissions/{submission_id}")
@router.delete("/quiz/submissions/{submission_id}")
async def delete_quiz_submission(submission_id: str, token: dict = Depends(decode_access_token)):
    if token.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can delete quiz submissions")
        
    from bson import ObjectId
    id_filter = [{"id": submission_id}]
    if ObjectId.is_valid(submission_id):
        id_filter.append({"_id": ObjectId(submission_id)})
        
    result = await submissions_collection.delete_one({"$or": id_filter})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Submission not found")
        
    return {"message": "Quiz submission deleted successfully"}

@router.delete("/paper/submissions/{submission_id}")
async def delete_paper_submission(submission_id: str, token: dict = Depends(decode_access_token)):
    role = token.get("role")
    if role not in ("student", "teacher"):
        raise HTTPException(status_code=403, detail="Unauthorized")
    
    from bson import ObjectId
    id_filter = [{"id": submission_id}]
    if ObjectId.is_valid(submission_id):
        id_filter.append({"_id": ObjectId(submission_id)})
        
    query = {"$or": id_filter}
    if role == "student":
        query["student_id"] = token.get("sub")

    result = await paper_submissions_collection.delete_one(query)
        
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Submission not found or unauthorized")
        
    return {"message": "Answer sheet submission deleted successfully"}

