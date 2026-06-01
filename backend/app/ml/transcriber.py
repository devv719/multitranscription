"""Whisper transcriber using faster-whisper."""

import logging
from pathlib import Path
from faster_whisper import WhisperModel
from .device import should_use_cuda

logger = logging.getLogger(__name__)


class WhisperTranscriber:
    """Wrapper for faster-whisper transcription."""
    
    def __init__(self, model_size: str = "small", use_cuda: str = "auto"):
        """
        Initialize Whisper transcriber.
        
        Args:
            model_size: "tiny", "base", "small", "medium", "large"
            use_cuda: "auto", "true", "false"
        """
        self.model_size = model_size
        self.device = "cuda" if should_use_cuda(use_cuda) else "cpu"
        self.compute_type = "float32" if self.device == "cpu" else "float16"
        
        logger.info(
            f"Loading Whisper {model_size} model on {self.device} "
            f"({self.compute_type})"
        )
        
        self.model = WhisperModel(
            model_size,
            device=self.device,
            compute_type=self.compute_type,
            download_root="./models",
        )
    
    def transcribe(self, audio_path: str, language: str = None) -> dict:
        """
        Transcribe audio file.
        
        Args:
            audio_path: Path to audio file
            language: Language code (e.g., "en", "fr"). If None, auto-detect.
        
        Returns:
            Dict with transcript and metadata
        """
        if not Path(audio_path).exists():
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        logger.info(f"Transcribing {audio_path}")
        
        segments, info = self.model.transcribe(
            audio_path,
            language=language,
            beam_size=5,
            best_of=5,
        )
        
        # Combine segments into full transcript
        full_transcript = " ".join(segment.text for segment in segments)
        
        return {
            "transcript": full_transcript,
            "language": info.language,
            "duration": info.duration,
        }
