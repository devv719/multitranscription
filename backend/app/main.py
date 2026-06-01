"""FastAPI main application."""

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.config import get_settings
from app.db.database import Base, engine
from app.api import health, uploads, transcriptions, export

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

settings = get_settings()

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="AI Transcriber",
    description="AI-powered audio transcription and summarization",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.api_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(uploads.router)
app.include_router(transcriptions.router)
app.include_router(export.router)


@app.on_event("startup")
async def startup_event():
    """Startup event."""
    logger.info("Starting AI Transcriber API")
    logger.info(f"Database: {settings.database_url}")
    logger.info(f"Whisper Model: {settings.whisper_model}")
    logger.info(f"CUDA: {settings.use_cuda}")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event."""
    logger.info("Shutting down AI Transcriber API")


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug,
    )
