#!/bin/bash

# Cognitive Infrastructure Startup Script
# This script starts both the frontend and backend systems

echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                                                              ║"
echo "║    🧠 COGNITIVE INFRASTRUCTURE - FULL STACK STARTUP 🧠      ║"
echo "║                                                              ║"
echo "║    Starting both frontend and backend systems...            ║"
echo "║                                                              ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check required tools
echo "🔍 Checking prerequisites..."

if ! command_exists node; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

if ! command_exists python3; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

if ! command_exists npm; then
    echo "❌ npm is not installed. Please install npm first."
    exit 1
fi

echo "✅ Prerequisites check passed!"
echo ""

# Check if Ollama is running
echo "🤖 Checking Ollama..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "✅ Ollama is running and accessible"
else
    echo "⚠️ Ollama is not running or not accessible"
    echo "💡 To install and start Ollama:"
    echo "   1. Visit: https://ollama.com/download"
    echo "   2. Install Ollama"
    echo "   3. Run: ollama pull llama3.1:8b"
    echo "   4. Ollama should start automatically"
    echo ""
    echo "🔄 Continuing without Ollama (limited functionality)..."
fi

echo ""

# Install dependencies
echo "📦 Installing dependencies..."

# Backend dependencies
echo "🔧 Installing backend dependencies..."
cd backend
if [ ! -f "requirements.txt" ]; then
    echo "❌ requirements.txt not found in backend directory"
    exit 1
fi

if [ ! -d "venv" ]; then
    echo "🏗️ Creating Python virtual environment..."
    python3 -m venv venv
fi

echo "🔋 Activating virtual environment..."
source venv/bin/activate

echo "📥 Installing Python packages..."
pip install -r requirements.txt

cd ..

# Frontend dependencies
echo "🎨 Installing frontend dependencies..."
if [ ! -f "package.json" ]; then
    echo "❌ package.json not found in root directory"
    exit 1
fi

npm install

echo "✅ All dependencies installed!"
echo ""

# Create environment files if they don't exist
echo "⚙️ Setting up environment..."

if [ ! -f "backend/.env" ]; then
    echo "📝 Creating backend .env file..."
    cp backend/.env.example backend/.env
    echo "💡 Please edit backend/.env to configure your settings"
fi

echo ""

# Start the systems
echo "🚀 Starting Cognitive Infrastructure..."
echo ""

# Function to start backend
start_backend() {
    echo "🔧 Starting backend server on port 8000..."
    cd backend
    source venv/bin/activate
    python main.py &
    BACKEND_PID=$!
    echo "Backend PID: $BACKEND_PID"
    cd ..
}

# Function to start frontend
start_frontend() {
    echo "🎨 Starting frontend server on port 1337..."
    npm run dev &
    FRONTEND_PID=$!
    echo "Frontend PID: $FRONTEND_PID"
}

# Start backend
start_backend

# Wait a moment for backend to start
echo "⏳ Waiting for backend to initialize..."
sleep 5

# Start frontend
start_frontend

# Wait a moment for frontend to start
sleep 3

echo ""
echo "🎉 Cognitive Infrastructure is now running!"
echo ""
echo "📱 Frontend: http://localhost:1337"
echo "🔧 Backend API: http://localhost:8000"
echo "📊 API Documentation: http://localhost:8000/docs"
echo "🔌 WebSocket: ws://localhost:8000/ws/agents"
echo ""
echo "💡 Tips:"
echo "   - Visit the frontend to create AI agents"
echo "   - Check API docs for technical details"
echo "   - Monitor the logs below for system status"
echo ""
echo "🛑 Press Ctrl+C to stop both servers"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down Cognitive Infrastructure..."
    
    if [ ! -z "$BACKEND_PID" ]; then
        echo "🔧 Stopping backend server..."
        kill $BACKEND_PID 2>/dev/null
    fi
    
    if [ ! -z "$FRONTEND_PID" ]; then
        echo "🎨 Stopping frontend server..."
        kill $FRONTEND_PID 2>/dev/null
    fi
    
    echo "👋 Goodbye!"
    exit 0
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Wait for processes
wait
