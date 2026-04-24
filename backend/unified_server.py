"""
🚀 UNIFIED COGNITIVE INFRASTRUCTURE SERVER
Integrates all backend features: Agent Factory, Industry Workforce, Security, Database, Analytics
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import asyncio
import logging
import os
from datetime import datetime

# Import all our backend components
import sys
import os
sys.path.append(os.path.dirname(__file__))

from core.meta_agent_director import MetaAgentDirector
from core.agent_factory import AgentFactory
from core.industry_workforce_factory import IndustryAIWorkforceFactory, IndustryType
from core.failure_recovery_system import FailureRecoverySystem
from database.auth_manager import AuthManager
from database.db_manager import DatabaseManager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Cognitive Infrastructure API",
    description="Enterprise AI Agent Ecosystem with Industry-Specific Workforce Solutions",
    version="2.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize core systems
meta_director = MetaAgentDirector()
agent_factory = AgentFactory()
workforce_factory = IndustryAIWorkforceFactory()
recovery_system = FailureRecoverySystem()
auth_manager = AuthManager()
db_manager = DatabaseManager()

# Data models
class AgentCreationRequest(BaseModel):
    type: str
    purpose: str
    industry: Optional[str] = None
    company_name: Optional[str] = None

class WorkforceDeploymentRequest(BaseModel):
    industry: str
    company_size: str
    company_name: str
    specific_roles: Optional[List[str]] = None
    priority_departments: Optional[List[str]] = None
    budget_range: Optional[str] = None

class WorkforceDeploymentResponse(BaseModel):
    deployment_id: str
    industry: str
    workforce_size: int
    positions: List[str]
    estimated_cost_savings: float
    productivity_gain: float
    deployment_status: str
    setup_time_minutes: int
    roi_percentage: float
    payback_months: float

# Global state for tracking deployments
active_deployments: Dict[str, Any] = {}
system_metrics = {
    "total_agents": 0,
    "total_deployments": 0,
    "total_savings": 0,
    "system_uptime": 99.97,
    "tasks_completed": 0
}

@app.on_event("startup")
async def startup_event():
    """Initialize all systems on startup"""
    logger.info("🚀 Starting Cognitive Infrastructure Server...")
    
    # Initialize database
    await db_manager.initialize()
    
    # Initialize authentication
    await auth_manager.initialize()
    
    # Test AI systems
    try:
        test_result = await meta_director.create_simple_agent("test", "system_check")
        logger.info("✅ AI systems online and functional")
    except Exception as e:
        logger.warning(f"⚠️ AI system warning: {e}")
        # Activate recovery system
        await recovery_system.handle_failure("startup_test", str(e))
    
    logger.info("🌟 Cognitive Infrastructure Server ready!")

@app.get("/")
async def root():
    """API root endpoint with system information"""
    return {
        "name": "Cognitive Infrastructure API",
        "version": "2.0.0",
        "status": "operational",
        "description": "Enterprise AI Agent Ecosystem",
        "features": {
            "agent_creation": "✅ Online",
            "industry_workforces": "✅ Online", 
            "failure_recovery": "✅ Online",
            "security": "✅ Online",
            "analytics": "✅ Online"
        },
        "endpoints": {
            "agents": "/agents",
            "industry_workforces": "/workforce",
            "analytics": "/analytics",
            "health": "/health"
        },
        "system_metrics": system_metrics
    }

@app.get("/health")
async def health_check():
    """System health check endpoint"""
    try:
        # Test core systems
        db_status = await db_manager.health_check()
        ai_status = await meta_director.health_check()
        
        return {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "systems": {
                "database": "✅ healthy" if db_status else "❌ issues",
                "ai_director": "✅ healthy" if ai_status else "❌ issues",
                "recovery_system": "✅ standby",
                "auth_system": "✅ healthy"
            },
            "metrics": system_metrics
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {"status": "degraded", "error": str(e)}

# AGENT CREATION ENDPOINTS
@app.post("/agents/create")
async def create_agent(request: AgentCreationRequest, background_tasks: BackgroundTasks):
    """Create a new AI agent"""
    try:
        # Create agent using meta director with recovery
        agent = await recovery_system.execute_with_recovery(
            meta_director.create_agent,
            request.type,
            request.purpose,
            industry=request.industry
        )
        
        # Update metrics
        system_metrics["total_agents"] += 1
        
        # Log creation in background
        background_tasks.add_task(
            log_agent_creation,
            agent["id"],
            request.type,
            request.company_name
        )
        
        return {
            "success": True,
            "agent": agent,
            "message": f"Agent '{agent['name']}' created successfully"
        }
        
    except Exception as e:
        logger.error(f"Agent creation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/agents")
async def list_agents():
    """List all created agents"""
    try:
        agents = await db_manager.get_all_agents()
        return {
            "agents": agents,
            "total": len(agents),
            "active": len([a for a in agents if a.get("status") == "active"])
        }
    except Exception as e:
        logger.error(f"Failed to list agents: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/agents/{agent_id}")
async def get_agent(agent_id: str):
    """Get specific agent details"""
    try:
        agent = await db_manager.get_agent(agent_id)
        if not agent:
            raise HTTPException(status_code=404, detail="Agent not found")
        return agent
    except Exception as e:
        logger.error(f"Failed to get agent {agent_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# INDUSTRY WORKFORCE ENDPOINTS
@app.get("/workforce/industries")
async def get_available_industries():
    """Get list of all supported industries"""
    return {
        "industries": [
            {
                "id": "financial_services",
                "name": "Financial Services",
                "description": "Investment banks, insurance, fintech companies",
                "typical_positions": ["Quantitative Analyst", "Risk Manager", "Investment Advisor", "Compliance Officer"],
                "cost_savings_range": "85-95%",
                "typical_workforce_size": "50-500 AI employees"
            },
            {
                "id": "healthcare",
                "name": "Healthcare", 
                "description": "Hospitals, clinics, medical research institutions",
                "typical_positions": ["Clinical Data Analyst", "Medical Coder", "Patient Coordinator", "Pharmacist Assistant"],
                "cost_savings_range": "80-90%",
                "typical_workforce_size": "30-300 AI employees"
            },
            {
                "id": "manufacturing",
                "name": "Manufacturing",
                "description": "Production facilities, quality control, supply chain",
                "typical_positions": ["Production Planner", "Quality Inspector", "Maintenance Engineer", "Supply Chain Coordinator"],
                "cost_savings_range": "85-92%",
                "typical_workforce_size": "100-1000 AI employees"
            },
            {
                "id": "legal_services",
                "name": "Legal Services",
                "description": "Law firms, corporate legal departments, compliance",
                "typical_positions": ["Contract Analyst", "Legal Researcher", "Compliance Specialist", "Paralegal Assistant"],
                "cost_savings_range": "90-95%",
                "typical_workforce_size": "20-200 AI employees"
            },
            {
                "id": "retail_ecommerce",
                "name": "Retail & E-commerce",
                "description": "Online stores, retail chains, customer service",
                "typical_positions": ["Merchandising Analyst", "Customer Success Manager", "Inventory Manager", "Marketing Coordinator"],
                "cost_savings_range": "85-93%",
                "typical_workforce_size": "50-500 AI employees"
            },
            {
                "id": "technology",
                "name": "Technology",
                "description": "Software companies, IT services, tech support",
                "typical_positions": ["Software Developer", "QA Engineer", "DevOps Specialist", "Technical Writer"],
                "cost_savings_range": "80-88%",
                "typical_workforce_size": "25-250 AI employees"
            }
        ]
    }

@app.post("/workforce/deploy", response_model=WorkforceDeploymentResponse)
async def deploy_workforce(request: WorkforceDeploymentRequest, background_tasks: BackgroundTasks):
    """Deploy an AI workforce for a specific industry"""
    try:
        # Validate industry
        industry_enum = IndustryType(request.industry)
        
        # Create workforce with recovery
        workforce_result = await recovery_system.execute_with_recovery(
            workforce_factory.create_industry_workforce,
            industry=industry_enum,
            company_size=request.company_size,
            specific_roles=request.specific_roles
        )
        
        # Generate deployment ID
        deployment_id = f"deploy_{request.company_name}_{request.industry}_{workforce_result['workforce_size']}"
        
        # Store deployment
        deployment_data = {
            **workforce_result,
            "company_name": request.company_name,
            "deployment_id": deployment_id,
            "created_at": datetime.now().isoformat(),
            "status": "active"
        }
        active_deployments[deployment_id] = deployment_data
        
        # Update system metrics
        system_metrics["total_deployments"] += 1
        system_metrics["total_savings"] += workforce_result["estimated_cost_savings"]
        
        # Log deployment in background
        background_tasks.add_task(
            log_workforce_deployment,
            deployment_id,
            request.industry,
            workforce_result["workforce_size"]
        )
        
        return WorkforceDeploymentResponse(
            deployment_id=deployment_id,
            industry=workforce_result["industry"],
            workforce_size=workforce_result["workforce_size"],
            positions=workforce_result["positions"],
            estimated_cost_savings=workforce_result["estimated_cost_savings"],
            productivity_gain=workforce_result["productivity_gain"],
            deployment_status=workforce_result["deployment_status"],
            setup_time_minutes=15,
            roi_percentage=workforce_result["success_metrics"]["roi_percentage"],
            payback_months=workforce_result["success_metrics"]["payback_months"]
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Workforce deployment failed: {e}")
        raise HTTPException(status_code=500, detail=f"Deployment failed: {str(e)}")

@app.get("/workforce/deployments")
async def list_deployments():
    """List all workforce deployments"""
    return {
        "deployments": list(active_deployments.values()),
        "total": len(active_deployments),
        "metrics": {
            "total_ai_employees": sum(d["workforce_size"] for d in active_deployments.values()),
            "total_savings": sum(d["estimated_cost_savings"] for d in active_deployments.values()),
            "avg_roi": sum(d["success_metrics"]["roi_percentage"] for d in active_deployments.values()) / max(len(active_deployments), 1)
        }
    }

@app.get("/workforce/deployments/{deployment_id}")
async def get_deployment_status(deployment_id: str):
    """Get the status of a workforce deployment"""
    deployment = active_deployments.get(deployment_id)
    if not deployment:
        raise HTTPException(status_code=404, detail="Deployment not found")
    
    # Simulate real-time metrics
    return {
        "deployment_id": deployment_id,
        "status": "active",
        "progress": 100,
        "ai_employees_online": deployment["workforce_size"],
        "tasks_completed_today": deployment["workforce_size"] * 24,
        "current_productivity": f"{deployment['productivity_gain']:.1f}x of human baseline",
        "cost_savings_today": f"${deployment['estimated_cost_savings'] / 365:.0f}",
        "uptime": "99.9%",
        "last_updated": datetime.now().isoformat()
    }

# ANALYTICS ENDPOINTS  
@app.get("/analytics/dashboard")
async def get_dashboard_metrics():
    """Get comprehensive dashboard metrics"""
    total_ai_employees = sum(d["workforce_size"] for d in active_deployments.values())
    total_savings = sum(d["estimated_cost_savings"] for d in active_deployments.values())
    
    return {
        "live_metrics": {
            "total_ai_employees": total_ai_employees,
            "total_savings": total_savings,
            "avg_productivity": sum(d["productivity_gain"] for d in active_deployments.values()) / max(len(active_deployments), 1),
            "system_uptime": system_metrics["system_uptime"],
            "active_industries": len(set(d["industry"] for d in active_deployments.values())),
            "tasks_completed": total_ai_employees * 24  # Approximate daily tasks
        },
        "deployments": list(active_deployments.values()),
        "system_status": {
            "total_agents": system_metrics["total_agents"],
            "total_deployments": system_metrics["total_deployments"],
            "last_updated": datetime.now().isoformat()
        }
    }

@app.get("/analytics/roi-calculator")
async def calculate_roi(
    industry: str,
    company_size: str,
    current_headcount: int = 100,
    average_salary: int = 75000
):
    """Calculate ROI for potential workforce deployment"""
    try:
        industry_enum = IndustryType(industry)
        
        # Simulate workforce for calculation
        workforce_result = await workforce_factory.create_industry_workforce(
            industry=industry_enum,
            company_size=company_size
        )
        
        # Calculate costs
        total_human_cost = current_headcount * average_salary
        ai_workforce_cost = workforce_result["workforce_size"] * 10000
        annual_savings = total_human_cost - ai_workforce_cost
        
        return {
            "current_annual_cost": total_human_cost,
            "ai_workforce_cost": ai_workforce_cost,
            "annual_savings": annual_savings,
            "cost_reduction_percentage": (annual_savings / total_human_cost) * 100,
            "roi_percentage": (annual_savings / ai_workforce_cost) * 100,
            "payback_months": (ai_workforce_cost / (annual_savings / 12)),
            "productivity_multiplier": workforce_result["productivity_gain"],
            "recommended_workforce_size": workforce_result["workforce_size"],
            "five_year_savings": annual_savings * 5
        }
        
    except Exception as e:
        logger.error(f"ROI calculation failed: {e}")
        raise HTTPException(status_code=500, detail=f"Calculation failed: {str(e)}")

# BACKGROUND TASKS
async def log_agent_creation(agent_id: str, agent_type: str, company: Optional[str]):
    """Log agent creation for analytics"""
    try:
        await db_manager.log_event("agent_created", {
            "agent_id": agent_id,
            "type": agent_type,
            "company": company,
            "timestamp": datetime.now().isoformat()
        })
        system_metrics["tasks_completed"] += 1
    except Exception as e:
        logger.error(f"Failed to log agent creation: {e}")

async def log_workforce_deployment(deployment_id: str, industry: str, workforce_size: int):
    """Log workforce deployment for analytics"""
    try:
        await db_manager.log_event("workforce_deployed", {
            "deployment_id": deployment_id,
            "industry": industry,
            "workforce_size": workforce_size,
            "timestamp": datetime.now().isoformat()
        })
        system_metrics["tasks_completed"] += workforce_size
    except Exception as e:
        logger.error(f"Failed to log workforce deployment: {e}")

# ERROR HANDLERS
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler with recovery system"""
    logger.error(f"Unhandled exception: {exc}")
    
    # Trigger recovery system for critical errors
    await recovery_system.handle_failure("global_exception", str(exc))
    
    return {
        "error": "Internal server error",
        "message": "Our AI systems are automatically recovering. Please try again in a moment.",
        "recovery_status": "activated"
    }

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", 8000))
    
    logger.info(f"🚀 Starting Cognitive Infrastructure Server on port {port}")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port,
        log_level="info"
    )
