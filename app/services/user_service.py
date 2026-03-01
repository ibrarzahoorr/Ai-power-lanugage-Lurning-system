from sqlalchemy.orm import Session
from ..models.models import User, UserLevel
from ..utils.openai_client import assess_user_level

def evaluate_and_update_level(db: Session, user: User, answers: list):
    level_str = assess_user_level(answers)
    try:
        user.level = UserLevel(level_str)
    except ValueError:
        user.level = UserLevel.BEGINNER
    db.commit()
    db.refresh(user)
    return user
