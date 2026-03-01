from sqlalchemy.orm import Session
from ..models.models import Lesson
from ..schemas.schemas import LessonCreate

def create_new_lesson(db: Session, lesson_data: LessonCreate):
    new_lesson = Lesson(**lesson_data.dict())
    db.add(new_lesson)
    db.commit()
    db.refresh(new_lesson)
    return new_lesson

def delete_existing_lesson(db: Session, lesson_id: int):
    lesson = db.query(Lesson).filter(Lesson.id == lesson_id).first()
    if lesson:
        db.delete(lesson)
        db.commit()
        return True
    return False
