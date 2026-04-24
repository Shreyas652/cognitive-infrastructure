# Cognitive Infrastructure Backend

## 🧠 Meta-Agent Director System
The core AI system that manages and creates other AI agents.

## 🚀 Quick Start

### Installation
```bash
cd backend
pip install -r requirements.txt
```

### Environment Setup
```bash
cp .env.example .env
# Configure your environment variables
```

### Running the System
```bash
# Start the Meta-Agent Director
python main.py

# Start the API server
uvicorn api.main:app --reload --port 8000

# Start agent monitoring
python monitor/agent_monitor.py
```

## 📂 Architecture

```
backend/
├── core/
│   ├── meta_agent_director.py    # Core orchestration intelligence
│   ├── agent_factory.py          # Agent creation system
│   ├── cognitive_mesh.py         # Agent-to-agent communication
│   └── evolution_engine.py       # Self-improvement system
├── agents/
│   ├── base_agent.py             # Base agent class
│   ├── templates/                # Pre-built agent templates
│   └── custom/                   # User-created agents
├── api/
│   ├── main.py                   # FastAPI application
│   ├── routes/                   # API endpoints
│   └── middleware/               # Request/response processing
├── storage/
│   ├── vector_db.py              # Chroma vector storage
│   ├── agent_registry.py         # Agent database
│   └── memory_system.py          # Learning and memory
├── monitor/
│   ├── agent_monitor.py          # Real-time monitoring
│   ├── performance_tracker.py    # Metrics collection
│   └── health_checker.py         # System health
└── integrations/
    ├── ollama_client.py          # Local LLM integration
    ├── mcp_server.py             # Model Context Protocol
    └── external_apis.py          # Third-party integrations
```

## 🎯 Features

### ✅ Implemented
- Meta-Agent Director (Basic)
- Agent Factory (Template-based)
- Local LLM Integration (Ollama)
- Vector Storage (Chroma)
- REST API (FastAPI)

### 🔄 In Development  
- Real-time Agent Monitoring
- Self-Evolution Engine
- Multi-agent Communication
- Advanced Learning System

### 📋 Planned
- Enterprise Security
- Cloud Deployment
- Advanced Analytics
- Custom Agent Builder UI

## 🔧 Configuration

The system uses completely FREE services:
- **Ollama**: Local LLM processing
- **Chroma**: Vector database
- **SQLite**: Agent registry
- **FastAPI**: Backend framework
- **WebSocket**: Real-time updates
