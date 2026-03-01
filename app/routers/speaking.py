from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.models import User
from ..schemas.schemas import SpeakingResultOut
from ..routers.deps import get_current_user
from ..services.speaking_service import process_speaking_upload

router = APIRouter(prefix="/speaking", tags=["speaking"])

@router.post("/upload", response_model=SpeakingResultOut)
async def upload_audio(file: UploadFile = File(...), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    contents = await file.read()
    return await process_speaking_upload(db, current_user, contents)
