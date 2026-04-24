"""
🚀 QUICK START - COGNITIVE INFRASTRUCTURE
Start the unified backend server with all features
"""

import os
import sys
import subprocess
import time

def start_unified_server():
    """Start the unified Cognitive Infrastructure server"""
    print("🌟 Starting Cognitive Infrastructure Unified Server...")
    print("📍 Features included:")
    print("   ✅ AI Agent Factory")
    print("   ✅ Industry Workforce Deployment")
    print("   ✅ Enterprise Analytics Dashboard")
    print("   ✅ Failure Recovery System")
    print("   ✅ Security & Database Management")
    print("   ✅ Real-time Monitoring")
    
    try:
        # Change to backend directory
        backend_dir = os.path.join(os.path.dirname(__file__))
        os.chdir(backend_dir)
        
        print(f"\n🔧 Working directory: {os.getcwd()}")
        
        # Start the unified server
        print("\n🚀 Launching server on http://localhost:8000")
        print("📚 API Documentation: http://localhost:8000/docs")
        print("🔍 Health Check: http://localhost:8000/health")
        print("\n" + "="*50)
        
        # Run the server
        subprocess.run([
            sys.executable, "unified_server.py"
        ])
        
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        print("\nFalling back to simple server...")
        
        # Fallback to simple server
        try:
            subprocess.run([
                sys.executable, "simple_server.py"
            ])
        except Exception as e2:
            print(f"❌ Fallback failed: {e2}")

if __name__ == "__main__":
    start_unified_server()
