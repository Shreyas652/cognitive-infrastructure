"""
Agent Registry

This module manages the database of all created agents.
"""

import logging
from typing import Dict, List, Any


class AgentRegistry:
    """
    Registry for tracking all created agents and their metadata.
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.agents = {}
        self.logger.info("📋 Agent registry initialized")
    
    async def store_agent(self, agent, request, analysis):
        """Store agent information in the registry."""
        self.agents[agent.id] = {
            "agent": agent,
            "request": request,
            "analysis": analysis,
            "status": "active"
        }
        self.logger.info(f"💾 Agent {agent.id} stored in registry")
    
    async def get_active_agents(self) -> List:
        """Get all active agents."""
        return [data["agent"] for data in self.agents.values() if data["status"] == "active"]
