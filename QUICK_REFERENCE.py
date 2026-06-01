#!/usr/bin/env python3
"""
AI Transcriber - Quick Reference Guide
Run this to print a quick reference to console
"""

QUICK_REFERENCE = """
╔════════════════════════════════════════════════════════════════════════════╗
║                    🚀 AI TRANSCRIBER - QUICK REFERENCE                    ║
╚════════════════════════════════════════════════════════════════════════════╝

📋 SETUP & RUN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Windows:  setup.bat && (Terminal 1) cd backend && venv\\Scripts\\activate && uvicorn app.main:app --reload
            (Terminal 2) cd frontend && npm run dev
  macOS:    chmod +x setup.sh && ./setup.sh && [see above for terminal commands]
  Docker:   docker-compose up --build

🌐 ENDPOINTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Frontend:     http://localhost:5173    (dev)  or :3000 (docker)
  Backend:      http://localhost:8000
  API Docs:     http://localhost:8000/docs
  
📁 KEY FILES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Backend Entry:      backend/app/main.py
  Frontend Entry:     frontend/src/main.jsx
  Database Models:    backend/app/models/transcription.py
  ML Services:        backend/app/ml/transcriber.py, summarizer.py
  API Routes:         backend/app/api/*.py
  UI Components:      frontend/src/components/*.jsx
  Config:             backend/.env (create from .env.example)

⚙️ CONFIGURATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  WHISPER_MODEL:    tiny | base | small (default) | medium | large
  USE_CUDA:         auto (default) | true | false
  DEBUG:            False (production) | True (development)
  MAX_UPLOAD_SIZE:  500000000 (500MB default)

🔌 API EXAMPLES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Upload:   curl -X POST -F "file=@audio.mp3" http://localhost:8000/api/uploads/transcribe
  List:     curl http://localhost:8000/api/transcriptions
  Get:      curl http://localhost:8000/api/transcriptions/{id}
  Update:   curl -X PUT -d '{"transcript":"..."}' http://localhost:8000/api/transcriptions/{id}
  Delete:   curl -X DELETE http://localhost:8000/api/transcriptions/{id}

🐳 DOCKER
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Build:    docker-compose build
  Start:    docker-compose up
  Stop:     docker-compose down
  Logs:     docker-compose logs -f backend
  Status:   docker-compose ps

📊 PERFORMANCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  CPU Mode (Small model):   ~10min per 30min audio
  GPU Mode (Small model):   ~2min per 30min audio
  Memory Usage:             400MB idle + 2-4GB during transcription

🚀 DEPLOYMENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  AWS EC2:      See DEPLOYMENT.md → AWS EC2 Deployment
  DigitalOcean: See DEPLOYMENT.md → DigitalOcean App Platform
  Heroku:       git push heroku main
  Docker:       docker-compose up -d

🧪 TESTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Health:   curl http://localhost:8000/health
  Lint FE:  cd frontend && npm run lint
  Format:   cd frontend && npm run format

📚 DOCUMENTATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  README.md           → Overview & setup
  DEVELOPMENT.md      → Architecture & development guide
  DEPLOYMENT.md       → Deployment instructions
  PROJECT_SUMMARY.md  → Complete project overview

🔧 TROUBLESHOOTING
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  Port in use:        Change port in config or kill process
  CUDA not found:     Set USE_CUDA=false in .env
  Out of memory:      Reduce WHISPER_MODEL to 'tiny' or 'base'
  FFmpeg missing:     brew install ffmpeg (macOS) or apt install ffmpeg (Linux)
  Module not found:   Reinstall: pip install -r requirements.txt

╔════════════════════════════════════════════════════════════════════════════╗
║  For more details, see README.md, DEVELOPMENT.md, or DEPLOYMENT.md         ║
║  Questions? Check PROJECT_SUMMARY.md or DEVELOPMENT.md FAQ section        ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

if __name__ == "__main__":
    print(QUICK_REFERENCE)
