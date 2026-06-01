"""Export endpoints for downloading transcripts and summaries."""

import json
import logging
from io import BytesIO
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from app.db.database import get_db
from app.services.transcription_service import TranscriptionService

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/export", tags=["export"])

transcription_service = TranscriptionService()


@router.get("/{transcription_id}/transcript.txt")
async def download_transcript(
    transcription_id: str,
    db: Session = Depends(get_db),
):
    """Download transcript as TXT file."""
    try:
        transcription = transcription_service.get_transcription(db, transcription_id)
        
        # Create text content
        content = f"Transcription: {transcription.filename}\n"
        content += f"Duration: {transcription.duration:.2f} seconds\n"
        content += f"Language: {transcription.language}\n"
        content += f"Date: {transcription.created_at.isoformat()}\n"
        content += "\n" + "=" * 80 + "\n"
        content += "TRANSCRIPT\n"
        content += "=" * 80 + "\n\n"
        content += transcription.transcript
        
        # Create file response
        filename = f"{transcription.filename.split('.')[0]}_transcript.txt"
        return StreamingResponse(
            BytesIO(content.encode()),
            media_type="text/plain",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{transcription_id}/summary.pdf")
async def download_summary(
    transcription_id: str,
    db: Session = Depends(get_db),
):
    """Download summary as PDF file."""
    try:
        transcription = transcription_service.get_transcription(db, transcription_id)
        
        # Create PDF
        pdf_buffer = BytesIO()
        doc = SimpleDocTemplate(pdf_buffer, pagesize=letter)
        story = []
        
        # Define styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            "CustomTitle",
            parent=styles["Heading1"],
            fontSize=24,
            textColor="#6B21A8",
            spaceAfter=30,
        )
        heading_style = ParagraphStyle(
            "CustomHeading",
            parent=styles["Heading2"],
            fontSize=14,
            textColor="#6B21A8",
            spaceAfter=12,
            spaceBefore=12,
        )
        
        # Title
        story.append(Paragraph(transcription.filename, title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Metadata
        metadata = f"<b>Duration:</b> {transcription.duration:.2f}s | <b>Language:</b> {transcription.language} | <b>Date:</b> {transcription.created_at.strftime('%Y-%m-%d %H:%M')}"
        story.append(Paragraph(metadata, styles["Normal"]))
        story.append(Spacer(1, 0.3*inch))
        
        # Summary
        if transcription.summary:
            story.append(Paragraph("Summary", heading_style))
            story.append(Paragraph(transcription.summary, styles["Normal"]))
            story.append(Spacer(1, 0.2*inch))
        
        # Key Points
        if transcription.key_points:
            story.append(Paragraph("Key Points", heading_style))
            key_points = json.loads(transcription.key_points)
            for point in key_points:
                story.append(Paragraph(f"• {point}", styles["Normal"]))
            story.append(Spacer(1, 0.2*inch))
        
        # Action Items
        if transcription.action_items:
            story.append(Paragraph("Action Items", heading_style))
            action_items = json.loads(transcription.action_items)
            for item in action_items:
                story.append(Paragraph(f"• {item}", styles["Normal"]))
        
        # Build PDF
        doc.build(story)
        pdf_buffer.seek(0)
        
        filename = f"{transcription.filename.split('.')[0]}_summary.pdf"
        return StreamingResponse(
            pdf_buffer,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
