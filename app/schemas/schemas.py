from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from ..models.models import UserRole, UserLevel

# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    password: str
    role: Optional[UserRole] = UserRole.STUDENT

class UserOut(UserBase):
    id: int
    level: UserLevel
    role: UserRole
    created_at: datetime

    class Config:
        from_attributes = True

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Lesson Schemas
class LessonBase(BaseModel):
    title: str
    content: str
    vocabulary: Optional[str] = None
    grammar_explanation: Optional[str] = None
    example_sentences: Optional[str] = None
    difficulty: UserLevel

class LessonCreate(LessonBase):
    pass

class LessonOut(LessonBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Quiz Schemas
class QuizCreate(BaseModel):
    score: float

class QuizOut(BaseModel):
    id: int
    user_id: int
    score: float
    created_at: datetime

    class Config:
        from_attributes = True

# Chat Schemas
class ChatMessage(BaseModel):
    message: str

class ChatOut(BaseModel):
    id: int
    user_id: int
    user_message: str
    ai_response: str
    timestamp: datetime

    class Config:
        from_attributes = True

# Speaking Schemas
class SpeakingResultOut(BaseModel):
    id: int
    user_id: int
    transcription: str
    pronunciation_score: float
    feedback: str
    created_at: datetime

    class Config:
        from_attributes = True

# Assessment Schema
class AssessmentSubmit(BaseModel):
    answers: List[str]

# Quiz Gen Schema
class GeneratedQuiz(BaseModel):
    question: str
    options: List[str]
    correct_answer: str

class QuizList(BaseModel):
    quizzes: List[GeneratedQuiz]
