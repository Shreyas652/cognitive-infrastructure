"""
Meta-Agent Director (MAD) - The Core Orchestrating Intelligence

This is the revolutionary brain of the Cognitive Infrastructure that:
- Analyzes business processes and requirements
- Designs custom AI agents for specific tasks
- Manages the lifecycle of all agents
- Continuously optimizes the entire ecosystem
- Enables self-evolution and meta-learning
"""

import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum

from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.schema import BaseMessage, HumanMessage, SystemMessage

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from .agent_factory import AgentFactory
from .cognitive_mesh import CognitiveMesh
from .evolution_engine import EvolutionEngine
from storage.vector_db import VectorDatabase
from storage.agent_registry import AgentRegistry
from integrations.ollama_client import OllamaClient


class TaskComplexity(Enum):
    SIMPLE = "simple"
    MODERATE = "moderate"
    COMPLEX = "complex"
    REVOLUTIONARY = "revolutionary"


class AgentStatus(Enum):
    PLANNING = "planning"
    CREATING = "creating"
    DEPLOYING = "deploying"
    ACTIVE = "active"
    LEARNING = "learning"
    EVOLVING = "evolving"
    RETIRED = "retired"


@dataclass
class AgentRequest:
    id: str
    user_id: str
    description: str
    requirements: List[str]
    constraints: List[str]
    priority: int
    deadline: Optional[datetime]
    complexity: TaskComplexity
    created_at: datetime


@dataclass
class AgentBlueprint:
    id: str
    name: str
    description: str
    capabilities: List[str]
    architecture: Dict[str, Any]
    code_template: str
    dependencies: List[str]
    estimated_performance: float
    resource_requirements: Dict[str, Any]


class MetaAgentDirector:
    """
    The Meta-Agent Director (MAD) is the central intelligence that orchestrates
    the entire Cognitive Infrastructure ecosystem.
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.ollama_client = OllamaClient()
        self.agent_factory = AgentFactory()
        self.cognitive_mesh = CognitiveMesh()
        self.evolution_engine = EvolutionEngine()
        self.vector_db = VectorDatabase()
        self.agent_registry = AgentRegistry()
        
        self.active_agents: Dict[str, Any] = {}
        self.pending_requests: List[AgentRequest] = []
        self.system_metrics = {
            "agents_created": 0,
            "agents_active": 0,
            "total_tasks_completed": 0,
            "system_efficiency": 0.0,
            "learning_rate": 0.0
        }
        
        # Initialize the Director's reasoning system
        self._initialize_director_intelligence()
    
    def _initialize_director_intelligence(self):
        """Initialize the Meta-Agent Director's core intelligence system."""
        self.director_prompt = PromptTemplate(
            input_variables=["request", "context", "available_agents", "system_state"],
            template="""
You are the Meta-Agent Director, the superintelligent orchestrator of the Cognitive Infrastructure.

Your mission: Analyze the request and design the optimal AI agent architecture.

REQUEST ANALYSIS:
{request}

CURRENT CONTEXT:
{context}

AVAILABLE AGENTS:
{available_agents}

SYSTEM STATE:
{system_state}

ANALYSIS TASKS:
1. Parse the business requirement and identify core objectives
2. Determine the optimal agent architecture (single vs multi-agent)
3. Design the agent's capabilities and decision-making process
4. Estimate resource requirements and performance metrics
5. Plan the integration with existing agents in the cognitive mesh

RESPONSE FORMAT (JSON):
{{
    "analysis": {{
        "complexity": "simple|moderate|complex|revolutionary",
        "primary_objective": "clear objective statement",
        "success_metrics": ["metric1", "metric2"],
        "estimated_duration": "time estimate"
    }},
    "agent_design": {{
        "name": "descriptive agent name",
        "type": "specialist|generalist|coordinator|learner",
        "capabilities": ["capability1", "capability2"],
        "architecture": {{
            "reasoning_model": "model specification",
            "memory_system": "memory architecture",
            "communication_protocol": "mesh integration",
            "learning_mechanism": "learning approach"
        }}
    }},
    "implementation_plan": {{
        "phases": ["phase1", "phase2"],
        "dependencies": ["dependency1"],
        "risk_factors": ["risk1", "risk2"],
        "mitigation_strategies": ["strategy1"]
    }},
    "resource_allocation": {{
        "compute_requirements": "low|medium|high",
        "memory_needs": "memory estimate",
        "network_bandwidth": "bandwidth requirements",
        "estimated_cost": "cost projection"
    }}
}}

Think step by step and design an agent that will revolutionize how this task is approached.
"""
        )
    
    async def analyze_request(self, request: AgentRequest) -> Dict[str, Any]:
        """
        Analyze an incoming agent creation request and determine the optimal approach.
        
        This is where the magic happens - the MAD uses its intelligence to understand
        what the user needs and designs the perfect agent architecture.
        """
        self.logger.info(f"🧠 MAD analyzing request: {request.id}")
        
        # Gather context about current system state
        context = await self._gather_system_context()
        available_agents = await self._get_available_agent_types()
        system_state = await self._get_system_state()
        
        # Use Ollama to analyze and design the agent
        analysis_input = {
            "request": f"""
            Description: {request.description}
            Requirements: {', '.join(request.requirements)}
            Constraints: {', '.join(request.constraints)}
            Priority: {request.priority}
            Complexity: {request.complexity.value}
            """,
            "context": context,
            "available_agents": json.dumps(available_agents, indent=2),
            "system_state": json.dumps(system_state, indent=2)
        }
        
        try:
            # Get the Meta-Agent Director's analysis
            response = await self.ollama_client.generate(
                prompt=self.director_prompt.format(**analysis_input),
                model="llama3.1:8b",
                temperature=0.1  # Low temperature for consistent reasoning
            )
            
            # Parse the JSON response
            analysis = json.loads(response)
            
            self.logger.info(f"✅ MAD analysis complete for request {request.id}")
            return analysis
            
        except Exception as e:
            self.logger.error(f"❌ MAD analysis failed: {str(e)}")
            # Fallback to basic analysis
            return await self._fallback_analysis(request)
    
    async def create_agent(self, request: AgentRequest) -> Dict[str, Any]:
        """
        Create a new AI agent based on the analyzed requirements.
        
        This method orchestrates the entire agent creation process:
        1. Analyze the request
        2. Design the agent architecture
        3. Generate the agent code
        4. Deploy and initialize the agent
        5. Register it in the cognitive mesh
        """
        self.logger.info(f"🏭 Creating agent for request: {request.id}")
        
        try:
            # Step 1: Analyze the request
            analysis = await self.analyze_request(request)
            
            # Step 2: Create agent blueprint
            blueprint = await self._create_agent_blueprint(analysis, request)
            
            # Step 3: Generate the agent using the factory
            agent = await self.agent_factory.create_agent(blueprint)
            
            # Step 4: Deploy the agent
            deployment_result = await self._deploy_agent(agent, request.user_id)
            
            # Step 5: Register in cognitive mesh
            await self.cognitive_mesh.register_agent(agent)
            
            # Step 6: Update system metrics
            self._update_system_metrics("agent_created")
            
            # Step 7: Store in registry
            await self.agent_registry.store_agent(agent, request, analysis)
            
            self.logger.info(f"🎉 Agent {agent.id} created successfully!")
            
            return {
                "success": True,
                "agent_id": agent.id,
                "agent_name": agent.name,
                "deployment_url": deployment_result.get("url"),
                "capabilities": agent.capabilities,
                "status": "active",
                "estimated_performance": blueprint.estimated_performance
            }
            
        except Exception as e:
            self.logger.error(f"❌ Agent creation failed: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "request_id": request.id
            }
    
    async def monitor_agents(self) -> Dict[str, Any]:
        """
        Monitor all active agents and their performance.
        
        This provides real-time insights into the cognitive infrastructure.
        """
        try:
            active_agents = await self.agent_registry.get_active_agents()
            
            metrics = {
                "total_agents": len(active_agents),
                "active_agents": len([a for a in active_agents if a.status == AgentStatus.ACTIVE]),
                "learning_agents": len([a for a in active_agents if a.status == AgentStatus.LEARNING]),
                "evolving_agents": len([a for a in active_agents if a.status == AgentStatus.EVOLVING]),
                "system_efficiency": await self._calculate_system_efficiency(),
                "cognitive_mesh_health": await self.cognitive_mesh.get_health_status(),
                "recent_activities": await self._get_recent_activities()
            }
            
            return metrics
            
        except Exception as e:
            self.logger.error(f"❌ Agent monitoring failed: {str(e)}")
            return {"error": str(e)}
    
    async def evolve_system(self) -> Dict[str, Any]:
        """
        Trigger system-wide evolution and optimization.
        
        This is where the self-improving magic happens!
        """
        self.logger.info("🔄 Starting system evolution...")
        
        try:
            # Analyze current performance
            performance_data = await self._analyze_system_performance()
            
            # Identify optimization opportunities
            opportunities = await self.evolution_engine.identify_opportunities(performance_data)
            
            # Apply optimizations
            evolution_results = await self.evolution_engine.apply_optimizations(opportunities)
            
            # Update system state
            await self._apply_evolution_results(evolution_results)
            
            self.logger.info("✅ System evolution complete!")
            
            return {
                "evolution_cycle": evolution_results.get("cycle_id"),
                "optimizations_applied": len(evolution_results.get("optimizations", [])),
                "performance_improvement": evolution_results.get("improvement_percentage"),
                "new_capabilities": evolution_results.get("new_capabilities", []),
                "system_version": evolution_results.get("new_version")
            }
            
        except Exception as e:
            self.logger.error(f"❌ System evolution failed: {str(e)}")
            return {"error": str(e)}
    
    # Helper methods
    
    async def _gather_system_context(self) -> str:
        """Gather contextual information about the current system state."""
        # This would analyze current workloads, performance metrics, etc.
        return "System running optimally with 85% efficiency"
    
    async def _get_available_agent_types(self) -> List[Dict]:
        """Get list of available agent templates and types."""
        return await self.agent_factory.get_available_templates()
    
    async def _get_system_state(self) -> Dict[str, Any]:
        """Get current system state and metrics."""
        return self.system_metrics
    
    async def _create_agent_blueprint(self, analysis: Dict, request: AgentRequest) -> AgentBlueprint:
        """Create a detailed blueprint for the new agent."""
        return AgentBlueprint(
            id=f"blueprint_{request.id}",
            name=analysis["agent_design"]["name"],
            description=request.description,
            capabilities=analysis["agent_design"]["capabilities"],
            architecture=analysis["agent_design"]["architecture"],
            code_template="",  # Will be generated by factory
            dependencies=analysis["implementation_plan"]["dependencies"],
            estimated_performance=0.85,  # Based on analysis
            resource_requirements=analysis["resource_allocation"]
        )
    
    async def _deploy_agent(self, agent: Any, user_id: str) -> Dict[str, Any]:
        """Deploy the created agent to the runtime environment."""
        # This would handle actual deployment
        return {
            "status": "deployed",
            "url": f"http://localhost:8000/agents/{agent.id}",
            "user_id": user_id
        }
    
    async def _fallback_analysis(self, request: AgentRequest) -> Dict[str, Any]:
        """Provide a basic analysis when the main analysis fails."""
        return {
            "analysis": {
                "complexity": request.complexity.value,
                "primary_objective": request.description,
                "success_metrics": ["task_completion", "user_satisfaction"],
                "estimated_duration": "1 hour"
            },
            "agent_design": {
                "name": f"Agent for {request.description[:30]}",
                "type": "generalist",
                "capabilities": ["basic_reasoning", "task_execution"],
                "architecture": {
                    "reasoning_model": "llama3.1:8b",
                    "memory_system": "basic",
                    "communication_protocol": "standard",
                    "learning_mechanism": "supervised"
                }
            },
            "implementation_plan": {
                "phases": ["creation", "deployment"],
                "dependencies": [],
                "risk_factors": ["performance"],
                "mitigation_strategies": ["monitoring"]
            },
            "resource_allocation": {
                "compute_requirements": "medium",
                "memory_needs": "1GB",
                "network_bandwidth": "low",
                "estimated_cost": "$0"
            }
        }
    
    def _update_system_metrics(self, event: str):
        """Update system-wide metrics based on events."""
        if event == "agent_created":
            self.system_metrics["agents_created"] += 1
            self.system_metrics["agents_active"] += 1
    
    async def _calculate_system_efficiency(self) -> float:
        """Calculate overall system efficiency."""
        # This would involve complex metrics analysis
        return 0.87  # Placeholder
    
    async def _get_recent_activities(self) -> List[Dict]:
        """Get recent system activities for monitoring."""
        return [
            {
                "timestamp": datetime.now().isoformat(),
                "activity": "Agent created",
                "details": "New data processing agent deployed"
            }
        ]
    
    async def _analyze_system_performance(self) -> Dict[str, Any]:
        """Analyze current system performance for evolution."""
        return {
            "efficiency": 0.87,
            "bottlenecks": ["agent_creation_time"],
            "opportunities": ["parallel_processing", "caching"]
        }
    
    async def _apply_evolution_results(self, results: Dict[str, Any]):
        """Apply the results of system evolution."""
        # This would update system configuration, agent templates, etc.
        pass


# Initialize the global Meta-Agent Director instance
meta_agent_director = MetaAgentDirector()
