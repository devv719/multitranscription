# 🎓 AI Lecture Notes Generator

A full-stack AI-powered Multimedia Transcription & Summarization web application. Upload audio or video lectures and get instant transcripts, concise summaries, key points, action items, and exam revision notes — all powered by local AI models.

![License](https://img.shields.io/badge/license-MIT-purple)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![React](https://img.shields.io/badge/react-19-blue)
![FastAPI](https://img.shields.io/badge/fastapi-0.115+-green)

---

## ✨ Features

- **🎤 Audio & Video Upload** — Drag-and-drop support for MP3, WAV, M4A, MP4, MOV, WebM, OGG, FLAC
- **📝 AI Transcription** — Powered by OpenAI Whisper (via faster-whisper) with timestamp support
- **🤖 AI Summarization** — Generate 5 types of summaries using Phi-3 Mini LLM:
  - Concise Summary
  - Detailed Lecture Notes
  - Key Points
  - Action Items
  - Exam Revision Notes
- **✏️ Transcript Editor** — Edit, search, and navigate within transcripts
- **🔊 Audio Player** — Built-in player with playback speed controls
- **📥 Export** — Download transcripts as TXT, summaries as PDF, or copy to clipboard
- **📱 Responsive Design** — Works on desktop, tablet, and mobile
- **🗃️ Upload History** — SQLite-backed persistent history
- **🌐 Multi-language** — Automatic language detection for transcription
- **🐳 Docker Ready** — Containerized deployment with docker-compose

---

## 🛠️ Tech Stack

| Layer      | Technology                                     |
| ---------- | ---------------------------------------------- |
| Frontend   | React 19, Vite 6, Tailwind CSS v4, Motion      |
| Backend    | FastAPI, SQLAlchemy, SQLite                     |
| AI Models  | faster-whisper (Whisper Small), Phi-3 Mini 4K   |
| API Client | Axios                                          |
| Export     | jsPDF, html2canvas                             |

---

## 📋 Prerequisites

- **Python** 3.11 or higher
- **Node.js** 20 or higher (with npm)
- **FFmpeg** — Required for audio processing

### Install FFmpeg

**Windows** (choose one):
```bash
choco install ffmpeg
# or
scoop install ffmpeg
# or
winget install FFmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update && sudo apt install ffmpeg
```

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd ai-transcriber
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment (edit as needed)
cp .env.example .env

# Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`. Visit `http://localhost:8000/docs` for the interactive Swagger documentation.

> **Note:** On first transcription/summarization, the AI models will be downloaded automatically:
> - Whisper Small: ~461 MB
> - Phi-3 Mini: ~2.3 GB (4-bit quantized)

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start the dev server
npm run dev
```

The frontend will be available at `http://localhost:5173`.

---

## 🐳 Docker Deployment

### Using Docker Compose

```bash
docker-compose up --build
```

This starts both the backend (port 8000) and frontend (port 3000).

### Individual Containers

```bash
# Backend
cd backend
docker build -t ai-transcriber-api .
docker run -p 8000:8000 -v ./uploads:/app/uploads ai-transcriber-api

# Frontend
cd frontend
docker build -t ai-transcriber-ui .
docker run -p 3000:80 ai-transcriber-ui
```

---

## 📁 Project Structure

```
ai-transcriber/
├── frontend/                      # React + Vite application
│   ├── src/
│   │   ├── components/
│   │   │   ├── layout/            # Header, Dashboard, Footer
│   │   │   ├── upload/            # DropZone, AudioPlayer, FileInfo
│   │   │   ├── transcript/        # TranscriptPanel, Editor, Search
│   │   │   ├── summary/           # SummaryPanel, SummaryTabs
│   │   │   ├── export/            # ExportButtons
│   │   │   ├── history/           # RecentUploads
│   │   │   └── ui/                # GlassCard, Button, ProgressBar, etc.
│   │   ├── hooks/                 # useUpload, useTranscription, etc.
│   │   ├── services/              # API client (Axios)
│   │   └── utils/                 # Validation, formatters, constants
│   ├── package.json
│   └── vite.config.js
├── backend/                       # FastAPI application
│   ├── app/
│   │   ├── main.py                # App entry point
│   │   ├── config.py              # Settings from .env
│   │   ├── database.py            # SQLAlchemy setup
│   │   ├── models/                # DB models & Pydantic schemas
│   │   ├── routers/               # API route handlers
│   │   ├── services/              # Transcription & summarization logic
│   │   └── utils/                 # Audio processing utilities
│   ├── uploads/                   # Uploaded files storage
│   └── requirements.txt
├── docker-compose.yml
└── README.md
```

---

## 🔌 API Endpoints

| Method | Endpoint                  | Description                     |
| ------ | ------------------------- | ------------------------------- |
| POST   | `/upload`                 | Upload audio/video file         |
| POST   | `/transcribe`             | Transcribe an uploaded file     |
| POST   | `/summarize`              | Generate AI summary             |
| GET    | `/health`                 | API health check                |
| GET    | `/uploads/history`        | Get recent upload history       |
| GET    | `/uploads/{file_id}/audio`| Stream uploaded audio           |
| DELETE | `/uploads/{file_id}`      | Delete an upload                |

---

## ⚙️ Configuration

### Backend Environment Variables (`backend/.env`)

| Variable         | Default                                 | Description                    |
| ---------------- | --------------------------------------- | ------------------------------ |
| `WHISPER_MODEL`  | `small`                                 | Whisper model size             |
| `LLM_MODEL`      | `microsoft/Phi-3-mini-4k-instruct`     | Summarization model            |
| `UPLOAD_DIR`     | `./uploads`                             | File storage directory         |
| `DATABASE_URL`   | `sqlite:///./app.db`                    | SQLite database path           |
| `MAX_FILE_SIZE_MB` | `500`                                 | Maximum upload size (MB)       |
| `CORS_ORIGINS`   | `http://localhost:5173`                 | Allowed CORS origins           |

### Whisper Model Sizes

| Model   | Size   | VRAM  | Speed  | Quality |
| ------- | ------ | ----- | ------ | ------- |
| `tiny`  | 39M    | ~1 GB | Fastest| Basic   |
| `base`  | 74M    | ~1 GB | Fast   | Good    |
| `small` | 244M   | ~2 GB | Medium | Better  |
| `medium`| 769M   | ~5 GB | Slow   | Great   |
| `large-v3`| 1550M| ~10 GB| Slowest| Best    |

> **Tip:** Start with `small` on CPU. Switch to `large-v3` if you have a CUDA GPU with ≥10 GB VRAM.

---

## 🧪 Development

### Backend Development

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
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
```

---

## 📝 License

MIT License — feel free to use this project for your portfolio, learning, or production.

---

## 🙏 Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) — Speech recognition model
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) — CTranslate2 Whisper implementation
- [Microsoft Phi-3](https://huggingface.co/microsoft/Phi-3-mini-4k-instruct) — Small language model
- [FastAPI](https://fastapi.tiangolo.com/) — Modern Python web framework
- [Tailwind CSS](https://tailwindcss.com/) — Utility-first CSS framework
- [Motion](https://motion.dev/) — Animation library for React
