from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


class TranscriptionResponse(BaseModel):
    """Response schema for transcription."""
    
    id: str
    filename: str
    duration: float
    language: str
    transcript: str
    summary: Optional[str] = None
    key_points: Optional[List[str]] = None
    action_items: Optional[List[str]] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TranscriptionUpdate(BaseModel):
    """Schema for updating transcription."""
    
    transcript: Optional[str] = None
    summary: Optional[str] = None
    key_points: Optional[List[str]] = None
    action_items: Optional[List[str]] = None


class SummaryResponse(BaseModel):
    """Response schema for summary generation."""
    
    summary: str
    key_points: List[str]
    action_items: List[str]
