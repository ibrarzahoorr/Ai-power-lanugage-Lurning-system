from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from .database import engine, Base
from .routers import auth, assessment, lessons, chat, quiz, speaking, progress, admin
from .models import models
import os

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Language Learning System",
    description="A complete production-ready AI Powered Language Learning System",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers FIRST so they take precedence over static files
app.include_router(auth.router)
app.include_router(assessment.router)
app.include_router(lessons.router)
app.include_router(chat.router)
app.include_router(quiz.router)
app.include_router(speaking.router)
app.include_router(progress.router)
app.include_router(admin.router)

# Mount Static Files at Root
if not os.path.exists("static"):
    os.makedirs("static")

# We mount static files at root AFTER routers to serve index.html and assets
app.mount("/", StaticFiles(directory="static", html=True), name="static")
