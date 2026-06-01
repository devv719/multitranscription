from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, Float, Integer
from app.db.database import Base


class Transcription(Base):
    """Transcription model for storing audio transcriptions and summaries."""
    
    __tablename__ = "transcriptions"
    
    id = Column(String, primary_key=True, index=True)
    filename = Column(String, unique=True, index=True)
    file_path = Column(String)
    duration = Column(Float)  # Duration in seconds
    
    # Transcription data
    transcript = Column(Text)
    language = Column(String, default="en")
    
    # Summary data
    summary = Column(Text, nullable=True)
    key_points = Column(Text, nullable=True)  # JSON string
    action_items = Column(Text, nullable=True)  # JSON string
    
    # Processing metadata
    transcription_tokens = Column(Integer, default=0)
    summary_tokens = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert model to dictionary."""
        return {
            "id": self.id,
            "filename": self.filename,
            "duration": self.duration,
            "language": self.language,
            "transcript": self.transcript,
            "summary": self.summary,
            "key_points": self.key_points,
            "action_items": self.action_items,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
