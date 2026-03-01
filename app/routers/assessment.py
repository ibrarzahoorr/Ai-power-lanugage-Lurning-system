from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.models import User
from ..schemas.schemas import AssessmentSubmit, UserOut
from ..routers.deps import get_current_user
from ..services.user_service import evaluate_and_update_level

router = APIRouter(prefix="/assessment", tags=["assessment"])

@router.post("/submit", response_model=UserOut)
def submit_assessment(data: AssessmentSubmit, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return evaluate_and_update_level(db, current_user, data.answers)
