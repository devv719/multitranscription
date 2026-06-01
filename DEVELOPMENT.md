# Development Guide for AI Transcriber

## Architecture Overview

### Backend Flow
1. User uploads audio file → FastAPI receives it
2. FileService validates and saves file
3. TranscriptionService calls WhisperTranscriber
4. Transcribed text is saved to database
5. TextSummarizer generates summary and key points
6. Results returned to frontend

### Frontend Flow
1. User drags/drops audio file
2. App.jsx handles upload via API
3. Shows progress bar during transcription
4. Displays transcript, summary, and action items
5. User can edit transcript (regenerates summary)
6. Can export as TXT or PDF

## Key Components

### Backend Services

**WhisperTranscriber**
- Wraps faster-whisper library
- Handles device detection (CPU/GPU)
- Configurable model size
- Returns transcript + metadata

**TextSummarizer**
- Uses facebook/bart-large-cnn model
- Extracts key points via TF-IDF
- Identifies action items via verb matching
- Configurable summary length

**TranscriptionService**
- Orchestrates ML models
- Manages database transactions
- Handles transcript updates
- Regenerates summaries on changes

### Frontend Components

**App.jsx**
- Main container and state manager
- Layout: sidebar + main content
- Handles all API calls
- Toast notifications

**DropZone.jsx**
- Drag-and-drop interface
- File validation
- Framer Motion animations

**AudioPlayer.jsx**
- Playback controls
- Seekable progress bar
- Download buttons

**TranscriptPanel.jsx**
- Editable text display
- Edit mode toggle
- Triggers summary regeneration

**SummaryPanel.jsx**
- Summary display
- Key points list
- Action items checklist

**TranscriptionCard.jsx**
- Sidebar history items
- Click to select
- Quick preview

## Development Workflow

### Adding a New Feature

1. **Backend**
   - Add endpoint in `app/api/`
   - Create service method in `app/services/`
   - Update schema in `app/schemas/`
   - Test with curl or FastAPI docs

2. **Frontend**
   - Add API call in `src/utils/api.js`
   - Create/update hook in `src/hooks/`
   - Add component in `src/components/`
   - Update App.jsx to use new feature

3. **Database**
   - Add field to model in `app/models/`
   - Migrations handled automatically

### Example: Add Language Support

Backend:
```python
# app/models/transcription.py
language = Column(String, default="en")

# app/api/uploads.py
@router.post("/transcribe")
def upload_and_transcribe(
    file: UploadFile,
    language: str = "en",  # Add parameter
    ...
):
    result = transcriber.transcribe(file_path, language)
```

Frontend:
```jsx
// src/components/App.jsx
const [language, setLanguage] = useState("en");

// Add language selector UI
<select value={language} onChange={e => setLanguage(e.target.value)}>
  <option value="en">English</option>
  <option value="es">Spanish</option>
  // ...
</select>

// Pass to upload
await uploadAndTranscribe(file, language);
```

## Performance Optimization

### Backend
- Use GPU for faster transcription: `USE_CUDA=true`
- Cache models after first download
- Consider async processing for large files
- Monitor memory usage with large models

### Frontend
- Code splitting: Vite handles automatically
- Lazy load components if needed
- Optimize re-renders with React.memo
- Cache API responses

## Debugging

### Backend Logs
```bash
# Show detailed logs
export LOG_LEVEL=debug
uvicorn app.main:app --reload
```

### API Testing
```bash
# Check health
curl http://localhost:8000/health

# View API docs
http://localhost:8000/docs

# Test upload
curl -X POST -F "file=@audio.mp3" http://localhost:8000/api/uploads/transcribe
```

### Frontend
- React DevTools browser extension
- Network tab in Chrome DevTools
- Console for errors

## Testing

### Backend Unit Tests
```bash
pip install pytest pytest-asyncio
pytest tests/ -v
```

### Frontend Tests
```bash
npm install --save-dev vitest @testing-library/react
npm test
```

## Deployment Checklist

- [ ] Update environment variables
- [ ] Set DEBUG=False
- [ ] Configure database backup
- [ ] Enable CORS for production domain
- [ ] Set up monitoring/logging
- [ ] Configure storage limits
- [ ] Set up SSL/HTTPS
- [ ] Test all API endpoints
- [ ] Run security audit
- [ ] Document for team

## Common Issues & Solutions

### Issue: CUDA not detected
```bash
# Verify GPU
python -c "import torch; print(torch.cuda.is_available())"

# Use CPU
export USE_CUDA=false
```

### Issue: Slow transcription
- Use smaller model: `WHISPER_MODEL=tiny`
- Enable GPU: `USE_CUDA=true`
- Reduce audio quality

### Issue: Memory errors
- Reduce model size
- Process shorter audio
- Close other applications
- Increase swap space

## Future Enhancements

1. **Real-time Streaming**: WebSocket support for live transcription
2. **Batch Processing**: Queue system with Celery
3. **Multi-language**: Automatic language detection
4. **Speaker Diarization**: Identify different speakers
5. **Custom Models**: Fine-tune on domain-specific data
6. **API Authentication**: Add user accounts
7. **Cloud Storage**: S3/GCS integration
8. **Advanced Summaries**: Multi-level abstracts
9. **Webhook Support**: Notify when transcription completes
10. **Mobile App**: React Native version

## Resources

- Whisper: https://github.com/openai/whisper
- faster-whisper: https://github.com/guillaumekln/faster-whisper
- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- Tailwind CSS: https://tailwindcss.com/
- Framer Motion: https://www.framer.com/motion/

