import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
import uuid

async def seed_users():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = client.edubot
    users = db.users

    # Clear existing
    await users.delete_many({})

    # Passwords
    hashed_password = bcrypt.hashpw("password123".encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    seed_data = [
        {
            "id": str(uuid.uuid4()),
            "email": "admin@edubot.com",
            "hashed_password": hashed_password,
            "role": "admin",
            "name": "Super Admin"
        },
        {
            "id": str(uuid.uuid4()),
            "email": "teacher@edubot.com",
            "hashed_password": hashed_password,
            "role": "teacher",
            "name": "Mr. Smith"
        },
        {
            "id": str(uuid.uuid4()),
            "email": "student@edubot.com",
            "hashed_password": hashed_password,
            "role": "student",
            "name": "Alice"
        }
    ]

    await users.insert_many(seed_data)
    print("Database seeded with Admin, Teacher, and Student!")

asyncio.run(seed_users())
