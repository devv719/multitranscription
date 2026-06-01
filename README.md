# AI Lecture Notes Generator

A full-stack AI-powered Multimedia Transcription & Summarization web application. Upload audio or video lectures and get instant transcripts, concise summaries, key points, action items, and exam revision notes — all powered by local AI models.

![License](https://img.shields.io/badge/license-MIT-purple)
![Python](https://img.shields.io/badge/python-3.11+-blue)
![React](https://img.shields.io/badge/react-19-blue)
![FastAPI](https://img.shields.io/badge/fastapi-0.115+-green)

---

## Features

- ** Audio & Video Upload** — Drag-and-drop support for MP3, WAV, M4A, MP4, MOV, WebM, OGG, FLAC
- ** AI Transcription** — Powered by OpenAI Whisper (via faster-whisper) with timestamp support
- ** AI Summarization** — Generate 5 types of summaries using Phi-3 Mini LLM:
  - Concise Summary
  - Detailed Lecture Notes
  - Key Points
  - Action Items
  - Exam Revision Notes
- ** Transcript Editor** — Edit, search, and navigate within transcripts
- ** Audio Player** — Built-in player with playback speed controls
- ** Export** — Download transcripts as TXT, summaries as PDF, or copy to clipboard
- ** Responsive Design** — Works on desktop, tablet, and mobile
- ** Upload History** — SQLite-backed persistent history
- ** Multi-language** — Automatic language detection for transcription
- ** Docker Ready** — Containerized deployment with docker-compose

---

##  Tech Stack

| Layer      | Technology                                     |
| ---------- | ---------------------------------------------- |
| Frontend   | React 19, Vite 6, Tailwind CSS v4, Motion      |
| Backend    | FastAPI, SQLAlchemy, SQLite                     |
| AI Models  | faster-whisper (Whisper Small), Phi-3 Mini 4K   |
| API Client | Axios                                          |
| Export     | jsPDF, html2canvas                             |

---


## Project Structure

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

