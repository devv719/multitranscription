"""Transcription management endpoints."""

import json
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.transcription_service import TranscriptionService
from app.schemas.transcription import TranscriptionResponse, TranscriptionUpdate

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/transcriptions", tags=["transcriptions"])

# Initialize service
transcription_service = TranscriptionService()


@router.get("/{transcription_id}", response_model=TranscriptionResponse)
async def get_transcription(
    transcription_id: str,
    db: Session = Depends(get_db),
):
    """Get transcription by ID."""
    try:
        transcription = transcription_service.get_transcription(db, transcription_id)
        
        response_data = transcription.to_dict()
        if response_data["key_points"]:
            response_data["key_points"] = json.loads(response_data["key_points"])
        if response_data["action_items"]:
            response_data["action_items"] = json.loads(response_data["action_items"])
        
        return response_data
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{transcription_id}", response_model=TranscriptionResponse)
async def update_transcription(
    transcription_id: str,
    update: TranscriptionUpdate,
    db: Session = Depends(get_db),
):
    """Update transcription transcript and regenerate summary."""
    try:
        if update.transcript is None:
            raise HTTPException(status_code=400, detail="Transcript cannot be empty")
        
        transcription = transcription_service.update_transcript(
            db, transcription_id, update.transcript
        )
        
        response_data = transcription.to_dict()
        if response_data["key_points"]:
            response_data["key_points"] = json.loads(response_data["key_points"])
        if response_data["action_items"]:
            response_data["action_items"] = json.loads(response_data["action_items"])
        
        return response_data
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error updating transcription: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{transcription_id}")
async def delete_transcription(
    transcription_id: str,
    db: Session = Depends(get_db),
):
    """Delete transcription."""
    try:
        transcription_service.delete_transcription(db, transcription_id)
        return {"message": "Transcription deleted"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/", response_model=list[TranscriptionResponse])
async def list_transcriptions(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):
    """List all transcriptions."""
    transcriptions = transcription_service.list_transcriptions(db, skip, limit)
    
    results = []
    for transcription in transcriptions:
        response_data = transcription.to_dict()
        if response_data["key_points"]:
            response_data["key_points"] = json.loads(response_data["key_points"])
        if response_data["action_items"]:
            response_data["action_items"] = json.loads(response_data["action_items"])
        results.append(response_data)
    
    return results
