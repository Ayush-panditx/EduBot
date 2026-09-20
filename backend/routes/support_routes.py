from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
import datetime
import random
from auth import decode_access_token
from database import tickets_collection

router = APIRouter()

class TicketCreate(BaseModel):
    teacher_id: str
    subject: str
    body: str

class TicketReply(BaseModel):
    body: str

@router.post("/")
async def create_ticket(ticket: TicketCreate, token: dict = Depends(decode_access_token)):
    if token.get("role") != "student":
        raise HTTPException(status_code=403, detail="Only students can raise support tickets")
    
    ticket_id = str(random.randint(100000, 999999))
    new_ticket = {
        "id": ticket_id,
        "student_id": token.get("sub"),
        "student_name": token.get("name"),
        "student_email": token.get("email"),
        "teacher_id": ticket.teacher_id,
        "subject": ticket.subject,
        "status": "open",
        "created_at": datetime.datetime.utcnow().isoformat(),
        "history": [{
            "sender_id": token.get("sub"),
            "sender_name": token.get("name"),
            "sender_role": token.get("role"),
            "body": ticket.body,
            "timestamp": datetime.datetime.utcnow().isoformat()
        }]
    }
    await tickets_collection.insert_one(new_ticket)
    return {"message": "Support ticket created successfully", "id": ticket_id}

@router.get("/")
async def get_tickets(token: dict = Depends(decode_access_token)):
    role = token.get("role")
    user_id = token.get("sub")
    
    if role == "student":
        cursor = tickets_collection.find({"student_id": user_id})
    elif role == "teacher":
        cursor = tickets_collection.find({"teacher_id": user_id})
    else:
        raise HTTPException(status_code=403, detail="Unauthorized")
        
    tickets = await cursor.to_list(length=1000)
    
    # Strip MongoDB _id
    for t in tickets:
        t["_id"] = str(t["_id"])
        
    # Sort by created_at descending
    tickets.sort(key=lambda x: x.get("created_at", ""), reverse=True)
    return tickets

@router.post("/{ticket_id}/reply")
async def reply_ticket(ticket_id: str, reply: TicketReply, token: dict = Depends(decode_access_token)):
    ticket = await tickets_collection.find_one({"id": ticket_id})
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
        
    # Verify participant
    user_id = token.get("sub")
    if user_id not in [ticket["student_id"], ticket["teacher_id"]]:
        raise HTTPException(status_code=403, detail="Not authorized to view this ticket")
        
    new_msg = {
        "sender_id": user_id,
        "sender_name": token.get("name"),
        "sender_role": token.get("role"),
        "body": reply.body,
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    
    await tickets_collection.update_one(
        {"id": ticket_id},
        {"$push": {"history": new_msg}, "$set": {"status": "open"}}
    )
    return {"message": "Reply added successfully"}

@router.put("/{ticket_id}/resolve")
async def resolve_ticket(ticket_id: str, token: dict = Depends(decode_access_token)):
    ticket = await tickets_collection.find_one({"id": ticket_id})
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
        
    user_id = token.get("sub")
    if user_id not in [ticket["student_id"], ticket["teacher_id"]]:
        raise HTTPException(status_code=403, detail="Not authorized to resolve this ticket")
        
    await tickets_collection.update_one(
        {"id": ticket_id},
        {"$set": {"status": "resolved"}}
    )
    return {"message": "Ticket resolved"}

@router.get("/teachers")
async def get_teachers(token: dict = Depends(decode_access_token)):
    from database import users_collection
    cursor = users_collection.find({"role": "teacher"})
    teachers = await cursor.to_list(length=1000)
    return [{"id": str(t["_id"]), "name": t["name"], "email": t["email"]} for t in teachers]
