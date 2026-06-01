"""Transcription service for managing transcription workflow."""

import json
import logging
import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.transcription import Transcription
from app.ml.transcriber import WhisperTranscriber
from app.ml.summarizer import TextSummarizer
from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


class TranscriptionService:
    """Service for managing transcription and summarization."""
    
    def __init__(self):
        """Initialize ML models."""
        self.transcriber = WhisperTranscriber(
            model_size=settings.whisper_model,
            use_cuda=settings.use_cuda,
        )
        self.summarizer = TextSummarizer(use_cuda=settings.use_cuda)
    
    def create_transcription(
        self,
        db: Session,
        file_path: str,
        filename: str,
        generate_summary: bool = True,
    ) -> Transcription:
        """
        Create transcription from audio file.
        
        Args:
            db: Database session
            file_path: Path to audio file
            filename: Original filename
            generate_summary: Whether to generate summary
        
        Returns:
            Transcription model instance
        """
        # Transcribe audio
        transcription_result = self.transcriber.transcribe(file_path)
        
        # Create transcription record
        transcription_id = str(uuid.uuid4())
        transcription = Transcription(
            id=transcription_id,
            filename=filename,
            file_path=file_path,
            duration=transcription_result["duration"],
            transcript=transcription_result["transcript"],
            language=transcription_result["language"],
        )
        
        # Generate summary if requested
        if generate_summary and transcription_result["transcript"]:
            try:
                summary_result = self.summarizer.summarize(
                    transcription_result["transcript"]
                )
                transcription.summary = summary_result["summary"]
                transcription.key_points = json.dumps(summary_result["key_points"])
                transcription.action_items = json.dumps(
                    summary_result["action_items"]
                )
            except Exception as e:
                logger.error(f"Error generating summary: {e}")
        
        db.add(transcription)
        db.commit()
        db.refresh(transcription)
        
        return transcription
    
    def update_transcript(
        self,
        db: Session,
        transcription_id: str,
        transcript: str,
    ) -> Transcription:
        """
        Update transcript and regenerate summary.
        
        Args:
            db: Database session
            transcription_id: ID of transcription to update
            transcript: New transcript text
        
        Returns:
            Updated Transcription instance
        """
        transcription = db.query(Transcription).filter(
            Transcription.id == transcription_id
        ).first()
        
        if not transcription:
            raise ValueError(f"Transcription {transcription_id} not found")
        
        transcription.transcript = transcript
        transcription.updated_at = datetime.utcnow()
        
        # Regenerate summary
        if transcript:
            try:
                summary_result = self.summarizer.summarize(transcript)
                transcription.summary = summary_result["summary"]
                transcription.key_points = json.dumps(summary_result["key_points"])
                transcription.action_items = json.dumps(
                    summary_result["action_items"]
                )
            except Exception as e:
                logger.error(f"Error regenerating summary: {e}")
        
        db.commit()
        db.refresh(transcription)
        
        return transcription
    
    def get_transcription(
        self,
        db: Session,
        transcription_id: str,
    ) -> Transcription:
        """Get transcription by ID."""
        transcription = db.query(Transcription).filter(
            Transcription.id == transcription_id
        ).first()
        
        if not transcription:
            raise ValueError(f"Transcription {transcription_id} not found")
        
        return transcription
    
    def list_transcriptions(self, db: Session, skip: int = 0, limit: int = 20):
        """List all transcriptions with pagination."""
        return db.query(Transcription).offset(skip).limit(limit).all()
    
    def delete_transcription(
        self,
        db: Session,
        transcription_id: str,
    ) -> bool:
        """Delete transcription by ID."""
        transcription = db.query(Transcription).filter(
            Transcription.id == transcription_id
        ).first()
        
        if not transcription:
            raise ValueError(f"Transcription {transcription_id} not found")
        
        db.delete(transcription)
        db.commit()
        
        return True
