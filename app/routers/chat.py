from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.models import User
from ..schemas.schemas import ChatMessage, ChatOut
from ..routers.deps import get_current_user
from ..services.chat_service import process_tutor_chat

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("/", response_model=ChatOut)
def chat_tutor(msg: ChatMessage, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return process_tutor_chat(db, current_user, msg.message)
