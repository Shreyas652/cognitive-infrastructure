@echo off
title Cognitive Infrastructure - Full Stack Startup

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                                                              ║
echo ║    🧠 COGNITIVE INFRASTRUCTURE - FULL STACK STARTUP 🧠      ║
echo ║                                                              ║
echo ║    Starting both frontend and backend systems...            ║
echo ║                                                              ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.

REM Check prerequisites
echo 🔍 Checking prerequisites...

where node >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed. Please install Node.js 18+ first.
    pause
    exit /b 1
)

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

where npm >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ npm is not installed. Please install npm first.
    pause
    exit /b 1
)

echo ✅ Prerequisites check passed!
echo.

REM Check if Ollama is running
echo 🤖 Checking Ollama...
curl -s http://localhost:11434/api/tags >nul 2>nul
if %errorlevel% equ 0 (
    echo ✅ Ollama is running and accessible
) else (
    echo ⚠️ Ollama is not running or not accessible
    echo 💡 To install and start Ollama:
    echo    1. Visit: https://ollama.com/download
    echo    2. Install Ollama
    echo    3. Run: ollama pull llama3.1:8b
    echo    4. Ollama should start automatically
    echo.
    echo 🔄 Continuing without Ollama ^(limited functionality^)...
)

echo.

REM Install dependencies
echo 📦 Installing dependencies...

REM Backend dependencies
echo 🔧 Installing backend dependencies...
cd backend

if not exist "requirements.txt" (
    echo ❌ requirements.txt not found in backend directory
    pause
    exit /b 1
)

if not exist "venv" (
    echo 🏗️ Creating Python virtual environment...
    python -m venv venv
)

echo 🔋 Activating virtual environment...
call venv\Scripts\activate.bat

echo 📥 Installing Python packages...
pip install -r requirements.txt

cd ..

REM Frontend dependencies
echo 🎨 Installing frontend dependencies...
if not exist "package.json" (
    echo ❌ package.json not found in root directory
    pause
    exit /b 1
)

call npm install

echo ✅ All dependencies installed!
echo.

REM Setup environment
echo ⚙️ Setting up environment...

if not exist "backend\.env" (
    echo 📝 Creating backend .env file...
    copy "backend\.env.example" "backend\.env" >nul 2>nul
    echo 💡 Please edit backend\.env to configure your settings
)

echo.

REM Start the systems
echo 🚀 Starting Cognitive Infrastructure...
echo.

echo 🔧 Starting backend server on port 8000...
cd backend
call venv\Scripts\activate.bat
start "Backend Server" cmd /k "python main.py"
cd ..

echo ⏳ Waiting for backend to initialize...
timeout /t 5 /nobreak >nul

echo 🎨 Starting frontend server on port 1337...
start "Frontend Server" cmd /k "npm run dev"

echo ⏳ Waiting for frontend to initialize...
timeout /t 3 /nobreak >nul

echo.
echo 🎉 Cognitive Infrastructure is now running!
echo.
echo 📱 Frontend: http://localhost:1337
echo 🔧 Backend API: http://localhost:8000
echo 📊 API Documentation: http://localhost:8000/docs
echo 🔌 WebSocket: ws://localhost:8000/ws/agents
echo.
echo 💡 Tips:
echo    - Visit the frontend to create AI agents
echo    - Check API docs for technical details
echo    - Close the terminal windows to stop servers
echo.
echo 🌟 Opening frontend in your default browser...
timeout /t 2 /nobreak >nul
start http://localhost:1337

echo.
echo ✨ Cognitive Infrastructure is ready!
echo 📝 Check the separate terminal windows for server logs
echo.
pause
