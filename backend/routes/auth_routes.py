from fastapi import APIRouter, HTTPException, status
from models import UserCreate, UserLogin, Token
from database import users_collection
from auth import get_password_hash, verify_password, create_access_token

router = APIRouter()

@router.post("/register", response_model=Token)
async def register(user: UserCreate):
    # Check if user exists
    existing_user = await users_collection.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Hash password
    user_dict = user.model_dump()
    user_dict["password"] = get_password_hash(user_dict["password"])
    
    # Insert user
    result = await users_collection.insert_one(user_dict)
    
    # Create token
    access_token = create_access_token(data={"sub": str(result.inserted_id), "role": user.role, "email": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
async def login(user: UserLogin):
    db_user = await users_collection.find_one({"email": user.email})
    
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    token_data = {
        "sub": str(db_user["_id"]),
        "role": db_user["role"],
        "email": db_user["email"],
        "name": db_user.get("name", ""),
        "classLevel": db_user.get("classLevel", ""),
        "subject": db_user.get("subject", "")
    }
    access_token = create_access_token(data=token_data)
    return {"access_token": access_token, "token_type": "bearer"}

