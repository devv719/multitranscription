@echo off
REM AI Transcriber Setup Script for Windows

echo 🚀 AI Transcriber Setup
echo =======================
echo.

REM Check Python
echo ✓ Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.11+
    exit /b 1
)

REM Check Node
echo ✓ Checking Node.js...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found. Please install Node.js 18+
    exit /b 1
)

REM Check FFmpeg
echo ✓ Checking FFmpeg...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  FFmpeg not found. Please install FFmpeg
    echo    Download from: https://ffmpeg.org/download.html
)

REM Backend setup
echo.
echo 📦 Setting up backend...
cd backend

if not exist "venv" (
    python -m venv venv
)

call venv\Scripts\activate.bat

pip install -q -r requirements.txt

if not exist ".env" (
    copy .env.example .env
    echo ✓ Created .env file (configure as needed)
)

cd ..

REM Frontend setup
echo 📦 Setting up frontend...
cd frontend

call npm install --quiet

cd ..

echo.
echo ✅ Setup complete!
echo.
echo 🎯 To start development:
echo.
echo   Terminal 1 (Backend):
echo     cd backend
echo     venv\Scripts\activate
echo     uvicorn app.main:app --reload
echo.
echo   Terminal 2 (Frontend):
echo     cd frontend
echo     npm run dev
echo.
echo   Then open: http://localhost:5173
echo.
echo 🐳 Or use Docker:
echo     docker-compose up --build
echo     http://localhost:3000
echo.
