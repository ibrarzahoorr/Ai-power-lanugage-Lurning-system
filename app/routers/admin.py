from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.models import User, Quiz, SpeakingResult
from ..schemas.schemas import UserOut
from ..routers.deps import get_admin_user

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/users", response_model=List[UserOut])
def list_users(db: Session = Depends(get_db), admin = Depends(get_admin_user)):
    return db.query(User).all()

@router.get("/user/{user_id}/progress")
def view_user_progress(user_id: int, db: Session = Depends(get_db), admin = Depends(get_admin_user)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    quizzes = db.query(Quiz).filter(Quiz.user_id == user_id).all()
    speaking = db.query(SpeakingResult).filter(SpeakingResult.user_id == user_id).all()
    
    return {
        "user_name": user.name,
        "email": user.email,
        "level": user.level,
        "quizzes": quizzes,
        "speaking_results": speaking
    }
