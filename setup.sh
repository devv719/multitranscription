#!/bin/bash

# AI Transcriber Setup Script

echo "🚀 AI Transcriber Setup"
echo "======================="
echo ""

# Check Python
echo "✓ Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.11+"
    exit 1
fi

# Check Node
echo "✓ Checking Node.js..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found. Please install Node.js 18+"
    exit 1
fi

# Check FFmpeg
echo "✓ Checking FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠️  FFmpeg not found. Installing..."
    if [[ "$OSTYPE" == "darwin"* ]]; then
        brew install ffmpeg
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        sudo apt-get install ffmpeg
    else
        echo "⚠️  Please install FFmpeg manually for your OS"
    fi
fi

# Backend setup
echo ""
echo "📦 Setting up backend..."
cd backend

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate 2>/dev/null || . venv/Scripts/activate

pip install -q -r requirements.txt

if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✓ Created .env file (configure as needed)"
fi

cd ..

# Frontend setup
echo "📦 Setting up frontend..."
cd frontend

npm install -q

cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "🎯 To start development:"
echo ""
echo "  Terminal 1 (Backend):"
echo "    cd backend"
echo "    source venv/bin/activate  # or: venv\\Scripts\\activate (Windows)"
echo "    uvicorn app.main:app --reload"
echo ""
echo "  Terminal 2 (Frontend):"
echo "    cd frontend"
echo "    npm run dev"
echo ""
echo "  Then open: http://localhost:5173"
echo ""
echo "🐳 Or use Docker:"
echo "    docker-compose up --build"
echo "    http://localhost:3000"
