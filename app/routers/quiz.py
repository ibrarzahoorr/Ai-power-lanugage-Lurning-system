from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.models import User
from ..schemas.schemas import QuizCreate, QuizOut, QuizList
from ..routers.deps import get_current_user
from ..services.quiz_service import get_generated_quiz, save_quiz_score

router = APIRouter(prefix="/quiz", tags=["quiz"])

@router.get("/generate", response_model=QuizList)
def generate_quiz(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    quiz_data = get_generated_quiz(current_user)
    return {"quizzes": quiz_data if isinstance(quiz_data, list) else quiz_data.get("quizzes", [])}

@router.post("/submit", response_model=QuizOut)
def submit_quiz_score(data: QuizCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return save_quiz_score(db, current_user, data.score)
