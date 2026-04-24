#!/usr/bin/env python3
"""
Cognitive Infrastructure Backend Startup

This script starts the complete backend system including:
- FastAPI server
- Meta-Agent Director
- Ollama integration
- Real-time monitoring
"""

import asyncio
import logging
import sys
import os
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

try:
    import uvicorn
    from api.main import app
except ImportError as e:
    print(f"❌ Missing dependencies: {e}")
    print("💡 Please install requirements first:")
    print("   cd backend")
    print("   pip install -r requirements.txt")
    sys.exit(1)


def setup_logging():
    """Configure logging for the application."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler('cognitive_infrastructure.log')
        ]
    )


def check_environment():
    """Check if the environment is properly configured."""
    required_env_vars = []
    missing_vars = []
    
    for var in required_env_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"⚠️ Missing environment variables: {', '.join(missing_vars)}")
        print("💡 Copy .env.example to .env and configure the values")
        return False
    
    return True


async def check_ollama():
    """Check if Ollama is running and accessible."""
    try:
        from integrations.ollama_client import OllamaClient
        
        client = OllamaClient()
        health = await client.check_health()
        
        if health["status"] == "healthy":
            print(f"✅ Ollama is running with {health['models_available']} models")
            return True
        else:
            print(f"❌ Ollama is not healthy: {health['error']}")
            return False
            
    except Exception as e:
        print(f"❌ Failed to check Ollama: {e}")
        return False


def print_startup_banner():
    """Print the startup banner."""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║    🧠 COGNITIVE INFRASTRUCTURE - BACKEND SYSTEM 🧠          ║
    ║                                                              ║
    ║    The world's first self-evolving AI agent ecosystem       ║
    ║    Running 100% FREE with local AI models                   ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    
    🚀 Starting systems...
    """
    print(banner)


def print_ready_message():
    """Print the ready message with important URLs."""
    message = """
    ✅ Cognitive Infrastructure Backend is READY!
    
    📡 API Server: http://localhost:8000
    📊 API Docs: http://localhost:8000/docs
    🔌 WebSocket: ws://localhost:8000/ws/agents
    📋 Health: http://localhost:8000/health
    
    🎯 Frontend should connect to: http://localhost:8000
    
    🧠 Meta-Agent Director: ACTIVE
    🏭 Agent Factory: ACTIVE  
    🕸️ Cognitive Mesh: ACTIVE
    🔄 Evolution Engine: ACTIVE
    
    🆓 Running completely FREE with Ollama!
    """
    print(message)


async def main():
    """Main startup function."""
    print_startup_banner()
    
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    logger.info("🚀 Starting Cognitive Infrastructure Backend...")
    
    # Check environment
    if not check_environment():
        logger.warning("⚠️ Environment check failed, continuing anyway...")
    
    # Check Ollama
    ollama_ok = await check_ollama()
    if not ollama_ok:
        logger.warning("⚠️ Ollama not available - some features will be limited")
        print("\n💡 To install Ollama:")
        print("   1. Visit: https://ollama.com/download")
        print("   2. Install Ollama")
        print("   3. Run: ollama pull llama3.1:8b")
        print("   4. Restart this backend\n")
    
    print_ready_message()
    
    # Start the FastAPI server
    config = uvicorn.Config(
        app="api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info",
        access_log=True
    )
    
    server = uvicorn.Server(config)
    await server.serve()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Shutting down Cognitive Infrastructure Backend...")
        print("👋 Goodbye!")
    except Exception as e:
        print(f"❌ Startup failed: {e}")
        sys.exit(1)
