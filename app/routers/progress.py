from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..database import get_db
from ..models.models import User, Quiz, SpeakingResult
from ..routers.deps import get_current_user

router = APIRouter(prefix="/progress", tags=["progress"])

@router.get("/analytics")
def get_analytics(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Average quiz score
    avg_quiz = db.query(func.avg(Quiz.score)).filter(Quiz.user_id == current_user.id).scalar() or 0
    
    # Average speaking score
    avg_speaking = db.query(func.avg(SpeakingResult.pronunciation_score)).filter(SpeakingResult.user_id == current_user.id).scalar() or 0
    
    # Lessons count - This would require a LessonCompletion model for more accuracy, 
    # but for now we track how many unique types of interactions they had.
    quiz_count = db.query(Quiz).filter(Quiz.user_id == current_user.id).count()
    speaking_count = db.query(SpeakingResult).filter(SpeakingResult.user_id == current_user.id).count()
    
    return {
        "user_level": current_user.level,
        "average_quiz_score": round(avg_quiz, 2),
        "average_speaking_score": round(avg_speaking, 2),
        "quizzes_completed": quiz_count,
        "speaking_practice_count": speaking_count
    }
