"""
FastAPI Main Application

This is the core API server that connects our beautiful frontend 
to the revolutionary AI agent backend system.

Endpoints:
- POST /api/agents/create - Create new AI agents
- GET /api/agents - List all agents
- GET /api/agents/{agent_id} - Get specific agent
- POST /api/agents/{agent_id}/execute - Execute agent task
- GET /api/system/status - System health and metrics
- GET /api/system/models - Available AI models
- WebSocket /ws/agents - Real-time agent monitoring
"""

import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

# Import our core systems
try:
    from core.meta_agent_director import MetaAgentDirector, AgentRequest, TaskComplexity
    from integrations.ollama_client import OllamaClient
except ImportError:
    # Fallback for relative imports
    from ..core.meta_agent_director import MetaAgentDirector, AgentRequest, TaskComplexity
    from ..integrations.ollama_client import OllamaClient


# Pydantic models for API requests/responses
class CreateAgentRequest(BaseModel):
    name: str = Field(..., description="Agent name")
    description: str = Field(..., description="What the agent should do")
    requirements: List[str] = Field(default_factory=list, description="Specific requirements")
    constraints: List[str] = Field(default_factory=list, description="Any constraints")
    priority: int = Field(default=1, description="Priority level (1-10)")
    complexity: str = Field(default="moderate", description="Task complexity")


class AgentResponse(BaseModel):
    id: str
    name: str
    description: str
    status: str
    capabilities: List[str]
    created_at: datetime
    performance_score: float


class ExecuteTaskRequest(BaseModel):
    task: str = Field(..., description="Task to execute")
    context: Dict[str, Any] = Field(default_factory=dict, description="Additional context")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Task parameters")


class SystemStatus(BaseModel):
    status: str
    agents_active: int
    agents_total: int
    system_efficiency: float
    ollama_status: str
    uptime: str


# WebSocket connection manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)
    
    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except:
                # Connection is broken, remove it
                self.active_connections.remove(connection)


# Global instances
meta_agent_director = MetaAgentDirector()
ollama_client = OllamaClient()
manager = ConnectionManager()

# Startup and shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logging.info("🚀 Starting Cognitive Infrastructure API...")
    
    # Check Ollama connection
    health = await ollama_client.check_health()
    if health["status"] != "healthy":
        logging.warning(f"⚠️ Ollama not available: {health}")
    else:
        logging.info(f"✅ Ollama connected: {health['models_available']} models available")
    
    yield
    
    # Shutdown
    logging.info("🛑 Shutting down Cognitive Infrastructure API...")
    if ollama_client.session:
        await ollama_client.session.close()


# Initialize FastAPI app
app = FastAPI(
    title="Cognitive Infrastructure API",
    description="Revolutionary self-evolving AI agent ecosystem",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:1337", "http://localhost:3000"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# API Routes

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "🧠 Cognitive Infrastructure API",
        "version": "1.0.0",
        "description": "Self-evolving AI agent ecosystem",
        "status": "operational",
        "endpoints": {
            "create_agent": "POST /api/agents/create",
            "list_agents": "GET /api/agents",
            "system_status": "GET /api/system/status",
            "websocket": "WS /ws/agents"
        }
    }


@app.post("/api/agents/create", response_model=Dict[str, Any])
async def create_agent(request: CreateAgentRequest, background_tasks: BackgroundTasks):
    """
    Create a new AI agent based on the request.
    
    This is where the magic happens - the Meta-Agent Director
    analyzes the request and creates a custom AI agent!
    """
    try:
        logger.info(f"🏭 Creating agent: {request.name}")
        
        # Convert to internal request format
        agent_request = AgentRequest(
            id=f"req_{datetime.now().timestamp()}",
            user_id="default_user",  # TODO: Add proper user authentication
            description=request.description,
            requirements=request.requirements,
            constraints=request.constraints,
            priority=request.priority,
            deadline=None,
            complexity=TaskComplexity(request.complexity),
            created_at=datetime.now()
        )
        
        # Create the agent using Meta-Agent Director
        result = await meta_agent_director.create_agent(agent_request)
        
        # Broadcast to WebSocket clients
        await manager.broadcast(json.dumps({
            "type": "agent_created",
            "data": result
        }))
        
        if result["success"]:
            return {
                "success": True,
                "message": f"🎉 Agent '{request.name}' created successfully!",
                "agent": result
            }
        else:
            raise HTTPException(status_code=500, detail=result.get("error", "Unknown error"))
            
    except Exception as e:
        logger.error(f"❌ Agent creation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/agents")
async def list_agents():
    """List all created agents."""
    try:
        # Get agents from the Meta-Agent Director
        monitoring_data = await meta_agent_director.monitor_agents()
        
        return {
            "success": True,
            "agents": monitoring_data,
            "total": monitoring_data.get("total_agents", 0)
        }
        
    except Exception as e:
        logger.error(f"❌ Failed to list agents: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/agents/{agent_id}")
async def get_agent(agent_id: str):
    """Get specific agent details."""
    try:
        # TODO: Implement specific agent retrieval
        return {
            "success": True,
            "agent": {
                "id": agent_id,
                "status": "active",
                "message": "Agent details retrieval not fully implemented yet"
            }
        }
        
    except Exception as e:
        logger.error(f"❌ Failed to get agent {agent_id}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/agents/{agent_id}/execute")
async def execute_agent_task(agent_id: str, request: ExecuteTaskRequest):
    """Execute a task using the specified agent."""
    try:
        logger.info(f"⚡ Executing task for agent {agent_id}: {request.task}")
        
        # TODO: Implement actual task execution
        # For now, simulate task execution
        
        result = {
            "agent_id": agent_id,
            "task": request.task,
            "status": "completed",
            "result": "Task execution simulated - full implementation in progress",
            "execution_time": "2.3s",
            "timestamp": datetime.now().isoformat()
        }
        
        # Broadcast to WebSocket clients
        await manager.broadcast(json.dumps({
            "type": "task_executed",
            "data": result
        }))
        
        return {
            "success": True,
            "result": result
        }
        
    except Exception as e:
        logger.error(f"❌ Task execution failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/system/status", response_model=Dict[str, Any])
async def get_system_status():
    """Get comprehensive system status."""
    try:
        # Check Ollama health
        ollama_health = await ollama_client.check_health()
        
        # Get agent metrics
        agent_metrics = await meta_agent_director.monitor_agents()
        
        # Calculate uptime (simplified)
        uptime = "Running"  # TODO: Implement proper uptime tracking
        
        status = {
            "status": "operational",
            "timestamp": datetime.now().isoformat(),
            "ollama": {
                "status": ollama_health.get("status", "unknown"),
                "models_available": ollama_health.get("models_available", 0),
                "url": ollama_health.get("url", "")
            },
            "agents": {
                "total": agent_metrics.get("total_agents", 0),
                "active": agent_metrics.get("active_agents", 0),
                "learning": agent_metrics.get("learning_agents", 0),
                "evolving": agent_metrics.get("evolving_agents", 0)
            },
            "system": {
                "efficiency": agent_metrics.get("system_efficiency", 0.0),
                "uptime": uptime,
                "mesh_health": agent_metrics.get("cognitive_mesh_health", "unknown")
            }
        }
        
        return status
        
    except Exception as e:
        logger.error(f"❌ Failed to get system status: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/system/models")
async def get_available_models():
    """Get available AI models."""
    try:
        models = await ollama_client.list_models()
        
        return {
            "success": True,
            "models": [
                {
                    "name": model.name,
                    "size": model.size,
                    "modified": model.modified
                }
                for model in models
            ],
            "total": len(models)
        }
        
    except Exception as e:
        logger.error(f"❌ Failed to get models: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/system/evolve")
async def trigger_system_evolution():
    """Trigger system-wide evolution and optimization."""
    try:
        logger.info("🔄 Triggering system evolution...")
        
        evolution_result = await meta_agent_director.evolve_system()
        
        # Broadcast to WebSocket clients
        await manager.broadcast(json.dumps({
            "type": "system_evolved",
            "data": evolution_result
        }))
        
        return {
            "success": True,
            "message": "🚀 System evolution completed!",
            "evolution": evolution_result
        }
        
    except Exception as e:
        logger.error(f"❌ System evolution failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# WebSocket endpoint for real-time updates
@app.websocket("/ws/agents")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time agent monitoring."""
    await manager.connect(websocket)
    
    try:
        # Send initial status
        status = await get_system_status()
        await websocket.send_text(json.dumps({
            "type": "initial_status",
            "data": status
        }))
        
        # Keep connection alive and handle incoming messages
        while True:
            try:
                # Wait for messages (ping/pong, commands, etc.)
                data = await websocket.receive_text()
                message = json.loads(data)
                
                # Handle different message types
                if message.get("type") == "ping":
                    await websocket.send_text(json.dumps({"type": "pong"}))
                elif message.get("type") == "get_status":
                    status = await get_system_status()
                    await websocket.send_text(json.dumps({
                        "type": "status_update",
                        "data": status
                    }))
                
            except WebSocketDisconnect:
                break
            except Exception as e:
                logger.error(f"WebSocket error: {str(e)}")
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": str(e)
                }))
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        logger.info("WebSocket client disconnected")
    except Exception as e:
        logger.error(f"WebSocket connection error: {str(e)}")
        manager.disconnect(websocket)


# Background task for periodic system monitoring
async def periodic_monitoring():
    """Background task that periodically broadcasts system status."""
    while True:
        try:
            await asyncio.sleep(30)  # Every 30 seconds
            
            status = await get_system_status()
            await manager.broadcast(json.dumps({
                "type": "periodic_status",
                "data": status
            }))
            
        except Exception as e:
            logger.error(f"Periodic monitoring error: {str(e)}")


# Health check endpoint
@app.get("/health")
async def health_check():
    """Simple health check endpoint."""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
