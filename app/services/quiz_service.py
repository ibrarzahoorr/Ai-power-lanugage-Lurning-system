from sqlalchemy.orm import Session
from ..models.models import Quiz, User
from ..utils.openai_client import generate_dynamic_quiz

def get_generated_quiz(user: User):
    difficulty = user.level.value if user.level else "Beginner"
    return generate_dynamic_quiz(difficulty)

def save_quiz_score(db: Session, user: User, score: float):
    new_score = Quiz(
        user_id=user.id,
        score=score
    )
    db.add(new_score)
    db.commit()
    db.refresh(new_score)
    return new_score
