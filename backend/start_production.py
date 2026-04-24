#!/usr/bin/env python3
"""
🚀 COGNITIVE INFRASTRUCTURE - PRODUCTION STARTUP SCRIPT
=======================================================

Enterprise-grade startup script for production deployment with:
- Automatic dependency validation
- Environment configuration
- Health checks and monitoring
- Graceful error handling
- Production-ready logging

Usage:
    python start_production.py
    python start_production.py --env=staging
    python start_production.py --port=8080 --workers=4
"""

import sys
import os
import argparse
import subprocess
import logging
from pathlib import Path
from datetime import datetime

# Configure startup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("ProductionStartup")

# Add backend to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

class ProductionStartup:
    """Enterprise production startup manager"""
    
    def __init__(self, args):
        self.args = args
        self.backend_dir = backend_dir
        self.env = args.env
        self.port = args.port
        self.workers = args.workers
        self.host = args.host
        
    def validate_environment(self):
        """Validate production environment"""
        logger.info("🔍 Validating production environment...")
        
        # Check Python version
        if sys.version_info < (3, 8):
            logger.error("❌ Python 3.8+ required for production")
            sys.exit(1)
        
        logger.info(f"✅ Python {sys.version}")
        
        # Check critical directories
        required_dirs = ['storage', 'logs']
        for dir_name in required_dirs:
            dir_path = self.backend_dir / dir_name
            dir_path.mkdir(exist_ok=True)
            logger.info(f"✅ Directory: {dir_name}")
        
        # Validate environment file
        env_file = self.backend_dir / f".env.{self.env}"
        if not env_file.exists():
            logger.warning(f"⚠️ Environment file {env_file} not found, using defaults")
        else:
            logger.info(f"✅ Environment: {self.env}")
        
        return True
    
    def check_dependencies(self):
        """Check and install required dependencies"""
        logger.info("📦 Checking dependencies...")
        
        try:
            # Check if production_server can import
            from production_server import app
            logger.info("✅ Core application imports successful")
            
            # Check critical dependencies
            critical_deps = [
                'fastapi', 'uvicorn', 'aiohttp', 'pydantic'
            ]
            
            for dep in critical_deps:
                try:
                    __import__(dep)
                    logger.info(f"✅ {dep}")
                except ImportError:
                    logger.error(f"❌ Missing critical dependency: {dep}")
                    self.install_dependencies()
                    break
            
            return True
            
        except ImportError as e:
            logger.error(f"❌ Application import failed: {e}")
            logger.info("🔧 Attempting to install dependencies...")
            return self.install_dependencies()
    
    def install_dependencies(self):
        """Install production dependencies"""
        try:
            requirements_file = self.backend_dir / "requirements_enterprise.txt"
            if requirements_file.exists():
                logger.info("📦 Installing enterprise dependencies...")
                subprocess.run([
                    sys.executable, "-m", "pip", "install", 
                    "-r", str(requirements_file)
                ], check=True)
            else:
                logger.info("📦 Installing basic dependencies...")
                subprocess.run([
                    sys.executable, "-m", "pip", "install",
                    "fastapi", "uvicorn[standard]", "aiohttp", "pydantic", "python-dotenv"
                ], check=True)
            
            logger.info("✅ Dependencies installed successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            logger.error(f"❌ Failed to install dependencies: {e}")
            return False
    
    def check_external_services(self):
        """Check external service availability"""
        logger.info("🔍 Checking external services...")
        
        services = {
            "Ollama": "http://localhost:11434/api/tags",
            # Add other services as needed
        }
        
        for service_name, url in services.items():
            try:
                import aiohttp
                import asyncio
                
                async def check_service():
                    async with aiohttp.ClientSession() as session:
                        async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
                            return resp.status == 200
                
                is_available = asyncio.run(check_service())
                
                if is_available:
                    logger.info(f"✅ {service_name} service available")
                else:
                    logger.warning(f"⚠️ {service_name} service unavailable (will use fallback)")
                    
            except Exception as e:
                logger.warning(f"⚠️ {service_name} check failed: {e} (will use fallback)")
        
        return True
    
    def start_production_server(self):
        """Start the production server with enterprise configuration"""
        logger.info("🚀 Starting Cognitive Infrastructure Production Server...")
        
        # Production configuration
        config = {
            "app": "production_server:app",
            "host": self.host,
            "port": self.port,
            "workers": self.workers if self.workers > 1 else None,
            "log_level": "info",
            "access_log": True,
            "reload": False,  # Never reload in production
            "loop": "uvloop" if os.name != 'nt' else "asyncio",  # uvloop for Linux/Mac
        }
        
        # Remove None values
        config = {k: v for k, v in config.items() if v is not None}
        
        logger.info(f"📡 Server will be available at: http://{self.host}:{self.port}")
        logger.info(f"📊 API Documentation: http://{self.host}:{self.port}/docs")
        logger.info(f"🔍 Health Check: http://{self.host}:{self.port}/health")
        logger.info(f"📈 System Metrics: http://{self.host}:{self.port}/api/system/metrics")
        logger.info(f"⚙️ Configuration: {config}")
        print()
        
        try:
            import uvicorn
            uvicorn.run(**config)
            
        except KeyboardInterrupt:
            logger.info("🛑 Graceful shutdown initiated by user")
        except Exception as e:
            logger.error(f"❌ Server startup failed: {e}")
            sys.exit(1)
    
    def run(self):
        """Run the complete production startup sequence"""
        logger.info("🧠 COGNITIVE INFRASTRUCTURE - PRODUCTION STARTUP")
        logger.info("=" * 60)
        logger.info(f"🕐 Startup Time: {datetime.now().isoformat()}")
        logger.info(f"📁 Backend Directory: {self.backend_dir}")
        logger.info(f"🌍 Environment: {self.env}")
        logger.info(f"🔧 Configuration: Host={self.host}, Port={self.port}, Workers={self.workers}")
        print()
        
        # Run startup sequence
        startup_steps = [
            ("Environment Validation", self.validate_environment),
            ("Dependency Check", self.check_dependencies),
            ("External Services", self.check_external_services),
        ]
        
        for step_name, step_function in startup_steps:
            logger.info(f"🔄 {step_name}...")
            success = step_function()
            if not success:
                logger.error(f"❌ {step_name} failed")
                sys.exit(1)
            logger.info(f"✅ {step_name} completed")
            print()
        
        # Start server
        logger.info("✅ All startup checks passed!")
        logger.info("🚀 Launching production server...")
        print()
        
        self.start_production_server()

def main():
    """Main entry point with argument parsing"""
    parser = argparse.ArgumentParser(
        description="Cognitive Infrastructure Production Server",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    parser.add_argument(
        "--env", 
        default="production", 
        choices=["development", "staging", "production"],
        help="Environment configuration"
    )
    
    parser.add_argument(
        "--host", 
        default="0.0.0.0",
        help="Host to bind the server"
    )
    
    parser.add_argument(
        "--port", 
        type=int, 
        default=8000,
        help="Port to bind the server"
    )
    
    parser.add_argument(
        "--workers", 
        type=int, 
        default=1,
        help="Number of worker processes (use 1 for development)"
    )
    
    parser.add_argument(
        "--log-level", 
        default="info",
        choices=["debug", "info", "warning", "error"],
        help="Logging level"
    )
    
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Only run startup checks without starting server"
    )
    
    args = parser.parse_args()
    
    # Set logging level
    logging.getLogger().setLevel(getattr(logging, args.log_level.upper()))
    
    startup = ProductionStartup(args)
    
    if args.check_only:
        logger.info("🔍 Running startup checks only...")
        startup.validate_environment()
        startup.check_dependencies()
        startup.check_external_services()
        logger.info("✅ All checks passed!")
        return
    
    startup.run()

if __name__ == "__main__":
    main()
