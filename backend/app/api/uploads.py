"""Upload endpoints for audio files."""

import logging
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.file_service import FileService
from app.services.transcription_service import TranscriptionService
from app.schemas.transcription import TranscriptionResponse

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/uploads", tags=["uploads"])

# Lazy initialize service
transcription_service = None

def get_transcription_service():
    global transcription_service
    if transcription_service is None:
        transcription_service = TranscriptionService()
    return transcription_service


@router.post("/transcribe", response_model=TranscriptionResponse)
async def upload_and_transcribe(
    file: UploadFile = File(...),
    generate_summary: bool = True,
    db: Session = Depends(get_db),
):
    """
    Upload audio file and transcribe it.
    
    Supports: MP3, WAV, M4A, FLAC, OGG, WebM
    """
    try:
        # Save uploaded file
        file_path = FileService.save_upload(file)
        logger.info(f"File saved: {file_path}")
        
        # Create transcription
        service = get_transcription_service()
        transcription = service.create_transcription(
            db=db,
            file_path=file_path,
            filename=file.filename,
            generate_summary=generate_summary,
        )
        
        logger.info(f"Transcription created: {transcription.id}")
        
        # Parse key_points and action_items from JSON
        response_data = transcription.to_dict()
        if response_data["key_points"]:
            import json
            response_data["key_points"] = json.loads(response_data["key_points"])
        if response_data["action_items"]:
            import json
            response_data["action_items"] = json.loads(response_data["action_items"])
        
        return response_data
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error uploading file: {e}")
        raise HTTPException(status_code=500, detail=str(e))
