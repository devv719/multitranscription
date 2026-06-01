"""File handling service."""

import os
import shutil
import uuid
from pathlib import Path
from fastapi import UploadFile
from app.config import get_settings

settings = get_settings()


class FileService:
    """Service for handling file uploads and storage."""
    
    @staticmethod
    def save_upload(upload_file: UploadFile) -> str:
        """
        Save uploaded file to disk.
        
        Args:
            upload_file: FastAPI UploadFile
        
        Returns:
            File path
        """
        # Validate file type
        allowed_extensions = {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".webm"}
        file_ext = Path(upload_file.filename).suffix.lower()
        
        if file_ext not in allowed_extensions:
            raise ValueError(
                f"File type {file_ext} not supported. "
                f"Allowed: {allowed_extensions}"
            )
        
        # Generate unique filename
        unique_id = str(uuid.uuid4())[:8]
        filename = f"{unique_id}_{upload_file.filename}"
        filepath = os.path.join(settings.upload_dir, filename)
        
        # Save file
        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)
        
        return filepath
    
    @staticmethod
    def get_file_size(filepath: str) -> int:
        """Get file size in bytes."""
        return os.path.getsize(filepath)
    
    @staticmethod
    def delete_file(filepath: str) -> bool:
        """Delete file from disk."""
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
            return True
        except Exception as e:
            print(f"Error deleting file: {e}")
            return False
