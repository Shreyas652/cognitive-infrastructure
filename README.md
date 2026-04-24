# 🧠 Cognitive Infrastructure

A revolutionary self-evolving AI agent ecosystem built with 100% free services.

## 🚀 Quick Start

### Prerequisites
- **Node.js 18+** - [Download here](https://nodejs.org/)
- **Python 3.8+** - [Download here](https://python.org/)
- **Ollama** - [Download here](https://ollama.com/download)

### 🎯 One-Click Setup

**Windows:**
```bash
# Simply run the startup script
./start.bat
```

**Mac/Linux:**
```bash
# Make executable and run
chmod +x start.sh
./start.sh
```

### 🛠️ Manual Setup

1. **Install Ollama and pull a model:**
   ```bash
   # Download and install Ollama from https://ollama.com/download
   ollama pull llama3.1:8b
   ```

2. **Backend Setup:**
   ```bash
   cd backend
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
   
   pip install -r requirements.txt
   python main.py
   ```

3. **Frontend Setup:**
   ```bash
   npm install
   npm run dev
   ```

## 🌟 System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Next.js UI   │────│   FastAPI Core   │────│  Ollama LLM     │
│   Port: 1337   │    │   Port: 8000     │    │  Port: 11434    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         │              ┌────────▼────────┐             │
         │              │ Meta-Agent      │             │
         │              │ Director        │             │
         │              └─────────────────┘             │
         │                       │                       │
         └───────────────────────▼───────────────────────┘
                     Cognitive Mesh Network
```

## 🎯 Features

### 🔮 Meta-Agent Director
- **Intelligent Task Analysis** - Understands user requests and creates specialized agents
- **Dynamic Agent Creation** - Generates agents with specific capabilities and tools
- **Resource Optimization** - Manages computational resources efficiently
- **Evolution Tracking** - Monitors and improves agent performance over time

### 🏭 Agent Factory
- **Template-Based Creation** - Pre-built agent archetypes for common tasks
- **Custom Configurations** - Tailored agents for specific requirements
- **Capability Injection** - Dynamic tool and skill assignment
- **Performance Tuning** - Automatic optimization based on task requirements

### 🕸️ Cognitive Mesh
- **Inter-Agent Communication** - Seamless collaboration between agents
- **Knowledge Sharing** - Distributed learning and experience sharing
- **Load Balancing** - Intelligent task distribution
- **Fault Tolerance** - Automatic failover and recovery

### 🧬 Evolution Engine
- **Performance Analytics** - Real-time monitoring and assessment
- **Adaptive Learning** - Continuous improvement through feedback
- **Strategy Optimization** - Dynamic adjustment of agent behaviors
- **Success Metrics** - Comprehensive performance tracking

## 🎨 User Interface

### 🎪 Hero Section
- **Animated Background** - Stunning glassmorphism with floating particles
- **Interactive Elements** - Responsive design with smooth transitions
- **Call-to-Action** - Direct access to agent creation

### 🛠️ Agent Creation Modal
- **Intuitive Form** - Simple agent configuration interface
- **Real-time Preview** - Live feedback on agent capabilities
- **Template Selection** - Choose from pre-built agent types
- **Custom Configuration** - Advanced settings for power users

### 📊 Dashboard
- **Agent Monitoring** - Real-time status and performance metrics
- **System Health** - Backend connectivity and resource usage
- **Activity Logs** - Detailed operation history
- **Analytics** - Performance insights and optimization suggestions

## 🔌 API Endpoints

### Core Agent Operations
```
POST   /api/agents              - Create new agent
GET    /api/agents              - List all agents
GET    /api/agents/{id}         - Get agent details
PUT    /api/agents/{id}         - Update agent
DELETE /api/agents/{id}         - Delete agent
POST   /api/agents/{id}/execute - Execute agent task
```

### System Monitoring
```
GET    /api/system/health       - System health check
GET    /api/system/metrics      - Performance metrics
GET    /api/system/agents       - Active agents status
WS     /ws/agents              - Real-time updates
```

### Meta-Agent Director
```
POST   /api/director/analyze    - Analyze task requirements
POST   /api/director/create     - Create specialized agent
GET    /api/director/templates  - Available agent templates
POST   /api/director/optimize   - Optimize existing agent
```

## 🔄 Real-time Features

### WebSocket Communication
- **Live Updates** - Real-time agent status and progress
- **Instant Notifications** - Immediate feedback on operations
- **Dynamic UI** - Responsive interface updates
- **Error Handling** - Graceful connection management

### Event System
- **Agent Creation** - New agent initialization events
- **Task Execution** - Progress and completion notifications
- **System Events** - Health checks and status updates
- **Error Events** - Detailed error reporting and recovery

## 💾 Storage & Persistence

### SQLite Database
- **Agent Registry** - Complete agent metadata and configurations
- **Execution History** - Detailed logs of all operations
- **Performance Metrics** - Historical performance data
- **System State** - Persistent system configuration

### Vector Storage
- **Knowledge Base** - Embeddings for semantic search
- **Memory Systems** - Agent learning and experience storage
- **Context Management** - Conversation and task context
- **Similarity Search** - Efficient knowledge retrieval

## 🔧 Configuration

### Environment Variables
```bash
# Backend Configuration
DATABASE_URL=sqlite:///./agents.db
CORS_ORIGINS=["http://localhost:1337"]
LOG_LEVEL=INFO
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_MODEL=llama3.1:8b
```

### Frontend Configuration
```javascript
// lib/config.ts
export const config = {
  apiUrl: 'http://localhost:8000',
  wsUrl: 'ws://localhost:8000/ws/agents',
  defaultModel: 'llama3.1:8b'
}
```

## 🎯 Agent Templates

### 📝 Content Creator
- **Blog Writing** - SEO-optimized article generation
- **Social Media** - Platform-specific content creation
- **Copy Writing** - Marketing and advertising copy
- **Documentation** - Technical documentation generation

### 💼 Business Analyst
- **Data Analysis** - Statistical analysis and insights
- **Report Generation** - Comprehensive business reports
- **Market Research** - Competitive analysis and trends
- **Financial Modeling** - Predictive financial analysis

### 🎨 Creative Assistant
- **Ideation** - Creative brainstorming and concept generation
- **Design Feedback** - Design critique and suggestions
- **Story Writing** - Narrative and creative writing
- **Artistic Direction** - Creative project guidance

### 🔧 Technical Expert
- **Code Review** - Code analysis and optimization
- **Architecture Design** - System design and planning
- **Debugging** - Problem solving and troubleshooting
- **Documentation** - Technical documentation creation

### 🎓 Research Assistant
- **Information Gathering** - Comprehensive research compilation
- **Fact Checking** - Accuracy verification and validation
- **Synthesis** - Information analysis and summarization
- **Citation** - Academic reference management

## 🚀 Development

### Project Structure
```
cognitive-infrastructure/
├── components/           # React components
├── lib/                 # Utilities and configuration
├── backend/             # FastAPI backend
│   ├── core/           # Core agent systems
│   ├── api/            # API routes
│   ├── storage/        # Data persistence
│   └── integrations/   # External service integrations
├── public/             # Static assets
└── docs/               # Documentation
```

### Development Commands
```bash
# Start development servers
npm run dev              # Frontend development server
python backend/main.py   # Backend development server

# Build for production
npm run build           # Build frontend
npm run start           # Start production server

# Testing
npm run test            # Run frontend tests
pytest backend/         # Run backend tests

# Linting
npm run lint            # Frontend linting
black backend/          # Backend code formatting
```

## 🎪 Demo Features

### Interactive Agent Creation
1. **Click "Start Building Free"** - Opens the agent creation modal
2. **Fill Agent Details** - Name, description, and capabilities
3. **Select Template** - Choose from pre-built agent types
4. **Configure Tools** - Select available tools and integrations
5. **Create Agent** - Backend generates and initializes the agent
6. **Monitor Progress** - Real-time feedback via WebSocket

### Live System Monitoring
- **Real-time Metrics** - CPU, memory, and agent performance
- **Active Agents** - Live status of all running agents
- **System Health** - Backend connectivity and service status
- **Event Logs** - Detailed system activity and operations

## 🌟 Key Benefits

### 💰 100% Free
- **No API Costs** - Uses local Ollama models
- **Free Hosting** - Vercel for frontend, self-hosted backend
- **Open Source** - Complete control over your infrastructure
- **Unlimited Usage** - No rate limits or usage restrictions

### 🚀 High Performance
- **Local Processing** - No network latency for AI operations
- **Efficient Architecture** - Optimized for resource utilization
- **Scalable Design** - Modular components for easy scaling
- **Real-time Operations** - WebSocket for instant updates

### 🔒 Privacy & Security
- **Local Data** - All processing happens on your machine
- **No External Dependencies** - Minimal third-party services
- **Full Control** - Complete ownership of your data
- **Secure Communication** - Encrypted WebSocket connections

## 🔮 Future Enhancements

### Advanced Features
- **Multi-Model Support** - Integration with multiple LLM providers
- **Plugin System** - Extensible architecture for custom tools
- **Cloud Deployment** - Optional cloud hosting capabilities
- **Mobile App** - React Native mobile interface

### Enterprise Features
- **Team Collaboration** - Multi-user agent management
- **Enterprise Security** - Advanced authentication and authorization
- **Analytics Dashboard** - Comprehensive business intelligence
- **API Management** - Advanced API gateway and management

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation** - Complete guides and tutorials
- **Community** - Discord server for discussions
- **Issues** - GitHub issues for bug reports
- **Email** - Direct support for critical issues

---

Built with ❤️ using 100% free and open-source technologies.
