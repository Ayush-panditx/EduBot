from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel
from typing import Optional, List
from database import users_collection
from auth import get_password_hash, decode_access_token
import uuid
import chromadb
from bson import ObjectId
from routes.material_routes import collection # to get material count

router = APIRouter()

class UserCreateAdmin(BaseModel):
    name: str
    email: str
    password: str
    role: str # student or teacher
    classLevel: Optional[str] = None # for student
    subject: Optional[str] = None # for teacher

class UserUpdateAdmin(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    classLevel: Optional[str] = None
    subject: Optional[str] = None

@router.get("/stats")
async def get_stats():
    # Get students
    students_cursor = users_collection.find({"role": "student"})
    students = await students_cursor.to_list(length=1000)
    
    total_students = len(students)
    
    # Material count from chroma
    try:
        materials_count = collection.count()
    except:
        materials_count = 0
        
    return {
        "total_documents": materials_count,
        "active_students": total_students,
        "system_status": "Online"
    }

@router.get("/users")
async def get_users(token: dict = Depends(decode_access_token)):
    role = token.get("role")
    if role not in ["admin", "teacher"]:
        raise HTTPException(status_code=403, detail="Not authorized")
        
    query = {"role": {"$in": ["student", "teacher"]}}
    if role == "teacher":
        query = {"role": "student"}
        
    cursor = users_collection.find(query)
    users = await cursor.to_list(length=1000)
    
    # Format for frontend
    result = []
    for u in users:
        result.append({
            "id": str(u.get("_id")),
            "custom_id": str(u.get("id", "")),
            "name": u.get("name", ""),
            "email": u.get("email", ""),
            "role": u.get("role", ""),
            "classLevel": str(u.get("classLevel", "")),
            "subject": u.get("subject", "")
        })
    return result

@router.post("/users")
async def create_user(user: UserCreateAdmin, token: dict = Depends(decode_access_token)):
    if token.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    existing_user = await users_collection.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    user_dict = user.model_dump()
    user_dict["id"] = str(uuid.uuid4())
    user_dict["password"] = get_password_hash(user_dict["password"])
    
    await users_collection.insert_one(user_dict)
    return {"message": "User created successfully"}

@router.put("/users/{user_id}")
async def update_user(user_id: str, user: UserUpdateAdmin, token: dict = Depends(decode_access_token)):
    if token.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    update_data = {k: v for k, v in user.model_dump().items() if v is not None and v != ""}
    if "password" in update_data:
        update_data["password"] = get_password_hash(update_data["password"])
        
    result = await users_collection.update_one({"id": user_id}, {"$set": update_data})
    
    # Fallback if _id is string (just in case)
    if result.modified_count == 0:
        try:
            await users_collection.update_one({"_id": ObjectId(user_id)}, {"$set": update_data})
        except:
            pass
        
    return {"message": "User updated successfully"}

@router.delete("/users/{user_id}")
async def delete_user(user_id: str):
    result = await users_collection.delete_one({"id": user_id})
    if result.deleted_count == 0:
        try:
            await users_collection.delete_one({"_id": ObjectId(user_id)})
        except:
            pass
    return {"message": "User deleted successfully"}
