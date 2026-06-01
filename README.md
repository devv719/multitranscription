# 🎓 AI Transcriber - Complete Production-Ready Codebase

A modern, full-stack AI-powered audio transcription and summarization web application with a beautiful SaaS-style UI. Built with FastAPI, React, Whisper AI, and Tailwind CSS.

![License](https://img.shields.io/badge/license-MIT-purple)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![React](https://img.shields.io/badge/react-18-blue)
![FastAPI](https://img.shields.io/badge/fastapi-0.104+-green)
![Tailwind](https://img.shields.io/badge/tailwind-v4-38B2AC)

---

## ✨ Features

- **🎤 Audio Upload** — Drag-and-drop support (MP3, WAV, M4A, FLAC, OGG, WebM)
- **📝 AI Transcription** — Powered by OpenAI Whisper (via faster-whisper)
- **🤖 AI Summarization** — Automatic summaries, key points, and action items
- **✏️ Transcript Editor** — Edit transcripts and regenerate summaries
- **🔊 Audio Player** — Built-in player with playback controls
- **📥 Export** — Download as TXT or PDF
- **📱 Responsive Design** — Mobile, tablet, and desktop optimized
- **🗃️ SQLite Persistence** — Transcriptions persist across restarts
- **🎨 Modern UI** — Light theme with purple accents + Framer Motion animations
- **⚡ Optimized** — CPU-first with automatic GPU (CUDA) detection
- **🐳 Docker Ready** — Complete Docker setup included

---

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI
- **Database**: SQLite + SQLAlchemy ORM
- **Transcription**: faster-whisper (optimized Whisper)
- **Summarization**: Transformers (facebook/bart-large-cnn)
- **PDF Export**: ReportLab
- **Server**: Uvicorn

### Frontend
- **Framework**: React 18 + Vite
- **Styling**: Tailwind CSS v4
- **Animations**: Framer Motion
- **HTTP Client**: Axios
- **File Upload**: React Dropzone
- **Notifications**: React Hot Toast

---

## 📋 Prerequisites

- **Python** 3.11 or higher
- **Node.js** 18 or higher (with npm)
- **FFmpeg** — Required for audio processing
- ~6GB RAM (CPU mode) or GPU with CUDA support (optional)

### Install FFmpeg

**Windows:**
```bash
choco install ffmpeg
# or
winget install FFmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

---

## 🚀 Quick Start (3 minutes)

### 1. Clone & Navigate
```bash
git clone <repo-url>
cd ai-transcriber
```

### 2. Run Setup Script

**macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

**Windows:**
```bash
setup.bat
```

### 3. Start Development Servers

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 4. Open in Browser
- **Frontend**: http://localhost:5173
- **API Docs**: http://localhost:8000/docs

---

## 🐳 Docker (1 command)

```bash
docker-compose up --build
```

Then open:
- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:8000

---

## 📁 Project Structure

```
ai-transcriber/
├── backend/
│   ├── app/
│   │   ├── api/                 # API routes
│   │   │   ├── health.py
│   │   │   ├── uploads.py
│   │   │   ├── transcriptions.py
│   │   │   └── export.py
│   │   ├── models/              # SQLAlchemy ORM models
│   │   │   └── transcription.py
│   │   ├── schemas/             # Pydantic request/response schemas
│   │   │   └── transcription.py
│   │   ├── services/            # Business logic
│   │   │   ├── file_service.py
│   │   │   └── transcription_service.py
│   │   ├── ml/                  # ML models wrapper
│   │   │   ├── device.py
│   │   │   ├── transcriber.py
│   │   │   └── summarizer.py
│   │   ├── db/                  # Database setup
│   │   │   ├── __init__.py
│   │   │   └── database.py
│   │   ├── config.py            # Configuration & settings
│   │   └── main.py              # FastAPI app
│   ├── requirements.txt
│   ├── .env.example
│   └── .gitignore
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── App.jsx          # Main container
│   │   │   ├── DropZone.jsx     # File upload
│   │   │   ├── AudioPlayer.jsx  # Audio playback
│   │   │   ├── TranscriptPanel.jsx  # Transcript editor
│   │   │   ├── SummaryPanel.jsx     # Summary display
│   │   │   └── TranscriptionCard.jsx  # History items
│   │   ├── hooks/
│   │   │   └── useTranscription.js
│   │   ├── utils/
│   │   │   └── api.js           # API client
│   │   ├── styles/
│   │   │   └── globals.css      # Global styles
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── .gitignore
├── Dockerfile.backend
├── Dockerfile.frontend
├── docker-compose.yml
├── setup.sh                     # Unix setup script
├── setup.bat                    # Windows setup script
├── README.md
└── DEVELOPMENT.md
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Server health check |
| POST | `/api/uploads/transcribe` | Upload audio & transcribe |
| GET | `/api/transcriptions` | List all transcriptions |
| GET | `/api/transcriptions/{id}` | Get specific transcription |
| PUT | `/api/transcriptions/{id}` | Update transcript |
| DELETE | `/api/transcriptions/{id}` | Delete transcription |
| GET | `/api/export/{id}/transcript.txt` | Download as TXT |
| GET | `/api/export/{id}/summary.pdf` | Download as PDF |

### Example: Upload & Transcribe

```bash
curl -X POST \
  -F "file=@lecture.mp3" \
  http://localhost:8000/api/uploads/transcribe
```

Response:
```json
{
  "id": "abc-123",
  "filename": "lecture.mp3",
  "duration": 120.5,
  "language": "en",
  "transcript": "...",
  "summary": "...",
  "key_points": ["point1", "point2"],
  "action_items": ["item1", "item2"],
  "created_at": "2024-01-01T12:00:00"
}
```

---

## ⚙️ Configuration

### Backend Environment (.env)

```ini
# Debug & Logging
DEBUG=False
LOG_LEVEL=info

# Database
DATABASE_URL=sqlite:///./ai_transcriber.db

# Model Configuration
WHISPER_MODEL=small         # tiny, base, small, medium, large
USE_CUDA=auto              # auto, true, false

# API
API_HOST=0.0.0.0
API_PORT=8000
API_CORS_ORIGINS=http://localhost:5173,http://localhost:3000

# File Storage
MAX_UPLOAD_SIZE=500000000   # 500MB
UPLOAD_DIR=./uploads
TEMP_DIR=./temp
```

### Whisper Model Comparison

| Model | Size | VRAM (GPU) | Speed | Quality | Recommended For |
|-------|------|-----------|-------|---------|-----------------|
| tiny | 39M | 1GB | Fastest | Basic | Testing |
| base | 74M | 1GB | Fast | Good | Most users |
| small | 244M | 2GB | Medium | Better | **Default** |
| medium | 769M | 5GB | Slow | Great | Powerful machines |
| large | 1.5B | 10GB+ | Slowest | Best | High-end GPUs |

### Hardware Requirements

| GPU | VRAM | Max Model |
|-----|------|-----------|
| RTX 3090 | 24GB | Large |
| RTX 3080 Ti | 12GB | Medium |
| RTX 3060 | 12GB | Medium |
| RTX 3060 | 6GB | Base |
| CPU Only | 8GB+ | Small (slow) |

---

## 🧪 Development

### Backend Development
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

### Frontend Development
```bash
cd frontend
npm run dev
```

### Build for Production
```bash
cd frontend
npm run build
npm run preview
```

### Format Code
```bash
# Frontend
cd frontend
npm run format

# Backend
cd backend
black app/ && isort app/
```

---

## 📚 Documentation

- **[DEVELOPMENT.md](DEVELOPMENT.md)** - Architecture, component guide, and development tips
- **API Docs** - Available at `http://localhost:8000/docs` (Swagger UI)

## 🚨 Troubleshooting

### Issue: CUDA not detected
```bash
export USE_CUDA=false
```

### Issue: Out of memory
- Use smaller model: `WHISPER_MODEL=tiny`
- Reduce audio file size
- Close other applications

### Issue: Port already in use
```bash
# Backend on different port
uvicorn app.main:app --port 8001

# Frontend on different port
npm run dev -- --port 5174
```

### Issue: FFmpeg not found
- **macOS**: `brew install ffmpeg`
- **Ubuntu**: `sudo apt-get install ffmpeg`
- **Windows**: `choco install ffmpeg` or `winget install FFmpeg`

## 📦 Production Deployment

### AWS EC2 / DigitalOcean
1. SSH into server
2. Install dependencies: `sudo apt-get install python3.11 nodejs npm ffmpeg`
3. Clone repository and setup as above
4. Use systemd for backend service
5. Use Nginx as reverse proxy

### Heroku
```bash
heroku create ai-transcriber
git push heroku main
```

### Docker
```bash
docker-compose -f docker-compose.yml up -d
```

## 📊 Performance Tips

1. **Enable GPU** - Set `USE_CUDA=true` for 10-100x speedup
2. **Cache models** - Models auto-cache after first use (~5GB)
3. **Use smaller model** - Start with `small`, upgrade if needed
4. **Compress audio** - Use MP3 instead of WAV to reduce file size

## 🔐 Security Notes

- No authentication (single-user portfolio project)
- File validation: Audio-only, 500MB max
- CORS configured for development
- Not production-ready for multi-user scenarios

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m "Add feature"`
4. Push branch: `git push origin feature-name`
5. Create Pull Request

## 📝 License

MIT License - Free to use, modify, and distribute
