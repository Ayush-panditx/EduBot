import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.auth_routes import router as auth_router
from routes.material_routes import router as material_router
from routes.chat_routes import router as chat_router
from routes.admin_routes import router as admin_router
from routes.assessment_routes import router as assessment_router
from routes.support_routes import router as support_router

from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="EduBOT API")

# Configure CORS so Next.js frontend can talk to FastAPI
cors_origins = [origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000").split(",") if origin.strip()]
allow_wildcard = "*" in cors_origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if allow_wildcard else cors_origins,
    allow_credentials=not allow_wildcard,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Expose Prometheus metrics at /metrics
Instrumentator().instrument(app).expose(app, endpoint="/metrics")

app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
app.include_router(material_router, prefix="/api/materials", tags=["materials"])
from fastapi.staticfiles import StaticFiles
import os

app.include_router(chat_router, prefix="/api/chat", tags=["chat"])
app.include_router(admin_router, prefix="/api/admin", tags=["admin"])
app.include_router(assessment_router, prefix="/api/assessments", tags=["assessments"])
app.include_router(support_router, prefix="/api/support", tags=["support"])

os.makedirs("uploads/papers", exist_ok=True)
os.makedirs("uploads/answers", exist_ok=True)
app.mount("/downloads/papers", StaticFiles(directory="uploads/papers"), name="papers")
app.mount("/downloads/answers", StaticFiles(directory="uploads/answers"), name="answers")
app.mount("/downloads/syllabus", StaticFiles(directory="uploads"), name="syllabus")

@app.get("/")
async def root():
    return {"message": "Welcome to EduBOT API!"}

