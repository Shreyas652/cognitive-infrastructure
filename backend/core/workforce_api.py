"""
🌐 INDUSTRY AI WORKFORCE DEPLOYMENT DASHBOARD
Web interface for deploying AI workforces across industries
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import asyncio
from industry_workforce_factory import IndustryAIWorkforceFactory, IndustryType

app = FastAPI(title="Cognitive Infrastructure - Industry AI Workforce API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize workforce factory
workforce_factory = IndustryAIWorkforceFactory()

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

@app.get("/")
async def root():
    return {
        "message": "Cognitive Infrastructure - Industry AI Workforce API",
        "version": "2.0.0",
        "description": "Deploy complete AI workforces for any industry",
        "endpoints": {
            "industries": "/industries",
            "deploy": "/deploy-workforce",
            "positions": "/positions/{industry}",
            "cost_calculator": "/calculate-cost"
        }
    }

@app.get("/industries")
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

@app.get("/positions/{industry}")
async def get_industry_positions(industry: str):
    """Get available positions for a specific industry"""
    
    try:
        industry_enum = IndustryType(industry)
        industry_template = workforce_factory.industry_templates.get(industry_enum)
        
        if not industry_template:
            raise HTTPException(status_code=404, detail=f"Industry {industry} not found")
        
        positions = []
        for role_name, role_config in industry_template["positions"].items():
            positions.append({
                "id": role_name,
                "title": role_name.replace("_", " ").title(),
                "level": role_config["level"].value,
                "responsibilities": role_config["responsibilities"],
                "tools": role_config["tools"],
                "annual_cost_human": role_config.get("human_annual_cost", 100000),
                "annual_cost_ai": 10000,
                "savings": role_config.get("human_annual_cost", 100000) - 10000
            })
        
        return {
            "industry": industry,
            "positions": positions,
            "total_positions": len(positions)
        }
        
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Invalid industry: {industry}")

@app.post("/deploy-workforce", response_model=WorkforceDeploymentResponse)
async def deploy_workforce(request: WorkforceDeploymentRequest):
    """Deploy an AI workforce for a specific industry"""
    
    try:
        # Validate industry
        industry_enum = IndustryType(request.industry)
        
        # Create workforce
        workforce_result = await workforce_factory.create_industry_workforce(
            industry=industry_enum,
            company_size=request.company_size,
            specific_roles=request.specific_roles
        )
        
        # Generate deployment ID
        deployment_id = f"deploy_{request.company_name}_{request.industry}_{workforce_result['workforce_size']}"
        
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
        raise HTTPException(status_code=500, detail=f"Deployment failed: {str(e)}")

@app.post("/calculate-cost")
async def calculate_cost_savings(request: Dict[str, Any]):
    """Calculate cost savings for a potential AI workforce deployment"""
    
    industry = request.get("industry")
    company_size = request.get("company_size")
    current_headcount = request.get("current_headcount", 100)
    average_salary = request.get("average_salary", 75000)
    
    try:
        industry_enum = IndustryType(industry)
        
        # Simulate workforce creation for cost calculation
        workforce_result = await workforce_factory.create_industry_workforce(
            industry=industry_enum,
            company_size=company_size
        )
        
        # Calculate detailed costs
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
        raise HTTPException(status_code=500, detail=f"Cost calculation failed: {str(e)}")

@app.get("/deployment-status/{deployment_id}")
async def get_deployment_status(deployment_id: str):
    """Get the status of a workforce deployment"""
    
    # Simulate deployment status tracking
    return {
        "deployment_id": deployment_id,
        "status": "active",
        "progress": 100,
        "ai_employees_online": 45,
        "tasks_completed_today": 1247,
        "current_productivity": "347% of human baseline",
        "cost_savings_today": "$12,450",
        "uptime": "99.9%",
        "last_updated": "2025-08-09T12:30:00Z"
    }

@app.get("/workforce-templates")
async def get_workforce_templates():
    """Get pre-built workforce templates for quick deployment"""
    
    return {
        "templates": [
            {
                "id": "financial_startup",
                "name": "Financial Services Startup",
                "industry": "financial_services",
                "size": "25 AI employees",
                "positions": ["Quantitative Analyst (5)", "Risk Manager (3)", "Compliance Officer (2)", "Customer Support (15)"],
                "estimated_cost": "$250K/year",
                "savings_vs_human": "$2.8M/year",
                "deployment_time": "2 hours"
            },
            {
                "id": "healthcare_clinic",
                "name": "Healthcare Clinic Operations",
                "industry": "healthcare",
                "size": "15 AI employees",
                "positions": ["Medical Coder (5)", "Patient Coordinator (8)", "Data Analyst (2)"],
                "estimated_cost": "$150K/year",
                "savings_vs_human": "$1.2M/year",
                "deployment_time": "1 hour"
            },
            {
                "id": "manufacturing_plant",
                "name": "Manufacturing Plant Optimization",
                "industry": "manufacturing",
                "size": "75 AI employees",
                "positions": ["Production Planner (10)", "Quality Inspector (25)", "Maintenance Engineer (15)", "Supply Chain (25)"],
                "estimated_cost": "$750K/year",
                "savings_vs_human": "$6.8M/year",
                "deployment_time": "4 hours"
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
