from sqlalchemy.orm import Session
from ..models.models import ChatHistory, User
from ..utils.openai_client import get_ai_tutor_response

def process_tutor_chat(db: Session, user: User, message: str):
    history = db.query(ChatHistory).filter(ChatHistory.user_id == user.id).order_by(ChatHistory.timestamp.desc()).limit(10).all()
    history.reverse()
    
    ai_resp = get_ai_tutor_response(message, history)
    
    chat_entry = ChatHistory(
        user_id=user.id,
        user_message=message,
        ai_response=ai_resp
    )
    db.add(chat_entry)
    db.commit()
    db.refresh(chat_entry)
    return chat_entry
