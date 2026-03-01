from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..schemas.schemas import LessonCreate, LessonOut
from ..models.models import Lesson
from ..routers.deps import get_current_user, get_admin_user
from ..services.lesson_service import create_new_lesson, delete_existing_lesson

router = APIRouter(prefix="/lessons", tags=["lessons"])

@router.post("/", response_model=LessonOut)
def create_lesson(lesson: LessonCreate, db: Session = Depends(get_db), admin: str = Depends(get_admin_user)):
    return create_new_lesson(db, lesson)

@router.get("/", response_model=List[LessonOut])
def get_lessons(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return db.query(Lesson).all()

@router.get("/{lesson_id}", response_model=LessonOut)
def get_lesson(lesson_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return lesson

@router.delete("/{lesson_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_lesson(lesson_id: int, db: Session = Depends(get_db), admin = Depends(get_admin_user)):
    if not delete_existing_lesson(db, lesson_id):
        raise HTTPException(status_code=404, detail="Lesson not found")
    return None
