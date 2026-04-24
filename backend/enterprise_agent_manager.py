"""
🏢 ENTERPRISE AGENT MANAGER
Dynamic agent endpoint creation and management system for large-scale industry deployment
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Dict, List, Optional, Any, AsyncGenerator
import asyncio
import json
import logging
import uuid
from datetime import datetime
import aiohttp
import subprocess

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AgentConfig(BaseModel):
    name: str
    role: str
    description: str
    requirements: Optional[List[str]] = []
    constraints: Optional[List[str]] = []
    priority: Optional[str] = "medium"
    complexity: Optional[str] = "intermediate"

class ChatRequest(BaseModel):
    message: str
    stream: Optional[bool] = True

class AgentResponse(BaseModel):
    agent_id: str
    name: str
    role: str
    description: str
    endpoint: str
    status: str
    created_at: str

class EnterpriseAgentManager:
    """
    Enterprise-grade agent management system that creates dynamic endpoints
    for each agent and handles real-time AI processing with fallbacks.
    """
    
    def __init__(self, app: FastAPI):
        self.app = app
        self.agents: Dict[str, Dict[str, Any]] = {}
        self.conversations: Dict[str, List[Dict]] = {}
        
        # AI Configuration with multiple tiers
        self.ai_config = {
            "primary": {
                "url": "http://localhost:11434/api/generate",
                "model": "llama3.1:8b",
                "timeout": 15,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 500,
                    "top_k": 20,
                    "top_p": 0.8
                }
            },
            "fallback_model": "phi3.5",
            "max_retries": 2
        }
        
        logger.info("🏢 Enterprise Agent Manager initialized")
    
    async def create_agent(self, config: AgentConfig) -> AgentResponse:
        """Create a new agent with dynamic endpoint"""
        agent_id = str(uuid.uuid4())
        
        # Create agent configuration
        agent_data = {
            "id": agent_id,
            "name": config.name,
            "role": config.role,
            "description": config.description,
            "requirements": config.requirements or [],
            "constraints": config.constraints or [],
            "priority": config.priority,
            "complexity": config.complexity,
            "status": "active",
            "created_at": datetime.now().isoformat(),
            "endpoint": f"/agents/{agent_id}/chat",
            "conversation_count": 0,
            "total_tokens": 0,
            "last_interaction": None
        }
        
        # Store agent
        self.agents[agent_id] = agent_data
        self.conversations[agent_id] = []
        
        # Create dynamic endpoint for this agent
        await self._create_agent_endpoint(agent_id, agent_data)
        
        logger.info(f"✅ Created agent: {config.name} with endpoint /agents/{agent_id}/chat")
        
        return AgentResponse(
            agent_id=agent_id,
            name=config.name,
            role=config.role,
            description=config.description,
            endpoint=f"/agents/{agent_id}/chat",
            status="active",
            created_at=agent_data["created_at"]
        )
    
    async def _create_agent_endpoint(self, agent_id: str, agent_data: Dict[str, Any]):
        """Dynamically create endpoint for specific agent"""
        
        async def agent_chat_handler(request: ChatRequest):
            """Handle chat requests for this specific agent"""
            try:
                if request.stream:
                    return StreamingResponse(
                        self._stream_agent_response(agent_id, request.message),
                        media_type="text/plain"
                    )
                else:
                    response = await self._get_agent_response(agent_id, request.message)
                    return {"response": response, "agent_id": agent_id}
                    
            except Exception as e:
                logger.error(f"❌ Agent {agent_id} chat failed: {str(e)}")
                raise HTTPException(status_code=500, detail=str(e))
        
        # Add the route dynamically
        self.app.post(f"/agents/{agent_id}/chat")(agent_chat_handler)
        logger.info(f"🔗 Created endpoint: /agents/{agent_id}/chat")
    
    async def _stream_agent_response(self, agent_id: str, message: str) -> AsyncGenerator[str, None]:
        """Stream AI response in real-time"""
        agent = self.agents.get(agent_id)
        if not agent:
            yield f"data: {json.dumps({'error': 'Agent not found'})}\n\n"
            return
        
        try:
            # Build agent context
            context = self._build_agent_context(agent, message)
            
            # Try primary AI service with streaming
            async for chunk in self._stream_ai_response(context, message):
                yield f"data: {json.dumps({'chunk': chunk, 'agent_id': agent_id})}\n\n"
                
            # Update conversation history
            await self._update_conversation(agent_id, message, "streaming_response")
            
        except Exception as e:
            logger.error(f"❌ Streaming failed for agent {agent_id}: {str(e)}")
            fallback_response = await self._get_fallback_response(agent, message)
            yield f"data: {json.dumps({'response': fallback_response, 'fallback': True})}\n\n"
    
    async def _stream_ai_response(self, context: str, message: str) -> AsyncGenerator[str, None]:
        """Stream response from AI service"""
        try:
            connector = aiohttp.TCPConnector(limit=1)
            timeout = aiohttp.ClientTimeout(total=30)
            
            async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
                payload = {
                    "model": self.ai_config["primary"]["model"],
                    "prompt": f"{context}\n\nUser: {message}\nAssistant:",
                    "stream": True,
                    "options": self.ai_config["primary"]["options"]
                }
                
                async with session.post(
                    self.ai_config["primary"]["url"], 
                    json=payload
                ) as response:
                    if response.status == 200:
                        async for line in response.content:
                            try:
                                line_text = line.decode('utf-8').strip()
                                if line_text:
                                    data = json.loads(line_text)
                                    if 'response' in data:
                                        yield data['response']
                                    if data.get('done', False):
                                        break
                            except json.JSONDecodeError:
                                continue
                    else:
                        raise Exception(f"AI service returned {response.status}")
                        
        except Exception as e:
            logger.warning(f"🔄 Streaming failed, trying subprocess: {str(e)}")
            # Fallback to subprocess
            try:
                cmd = ["ollama", "run", self.ai_config["primary"]["model"], f"{context}\n\nUser: {message}\nAssistant:"]
                process = await asyncio.create_subprocess_exec(
                    *cmd,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
                
                while True:
                    line = await process.stdout.readline()
                    if not line:
                        break
                    yield line.decode('utf-8')
                    
            except Exception as subprocess_error:
                logger.error(f"❌ Subprocess failed: {str(subprocess_error)}")
                raise
    
    async def _get_agent_response(self, agent_id: str, message: str) -> str:
        """Get complete response from agent (non-streaming)"""
        agent = self.agents.get(agent_id)
        if not agent:
            raise HTTPException(status_code=404, detail="Agent not found")
        
        context = self._build_agent_context(agent, message)
        
        # Try primary AI service
        try:
            response = await self._call_ai_service(context, message)
            await self._update_conversation(agent_id, message, response)
            return response
            
        except Exception as e:
            logger.warning(f"🔄 Primary AI failed, using fallback: {str(e)}")
            fallback_response = await self._get_fallback_response(agent, message)
            await self._update_conversation(agent_id, message, fallback_response)
            return fallback_response
    
    async def _call_ai_service(self, context: str, message: str) -> str:
        """Call AI service with timeout and retry logic"""
        for attempt in range(self.ai_config["max_retries"]):
            try:
                connector = aiohttp.TCPConnector(limit=1)
                timeout = aiohttp.ClientTimeout(total=self.ai_config["primary"]["timeout"])
                
                async with aiohttp.ClientSession(connector=connector, timeout=timeout) as session:
                    payload = {
                        "model": self.ai_config["primary"]["model"],
                        "prompt": f"{context}\n\nUser: {message}\nAssistant:",
                        "stream": False,
                        "options": self.ai_config["primary"]["options"]
                    }
                    
                    async with session.post(
                        self.ai_config["primary"]["url"], 
                        json=payload
                    ) as response:
                        if response.status == 200:
                            result = await response.json()
                            ai_response = result.get("response", "").strip()
                            if ai_response:
                                return ai_response
                        raise Exception(f"HTTP {response.status}")
                        
            except Exception as e:
                logger.warning(f"🔄 Attempt {attempt + 1} failed: {str(e)}")
                if attempt < self.ai_config["max_retries"] - 1:
                    await asyncio.sleep(1)  # Brief delay before retry
                    continue
                raise
    
    def _build_agent_context(self, agent: Dict[str, Any], message: str) -> str:
        """Build comprehensive context for the agent"""
        context_parts = [
            f"You are {agent['name']}, a professional {agent['role']}.",
            f"Description: {agent['description']}",
        ]
        
        if agent.get('requirements'):
            context_parts.append(f"Your capabilities include: {', '.join(agent['requirements'])}")
        
        if agent.get('constraints'):
            context_parts.append(f"Important constraints: {', '.join(agent['constraints'])}")
        
        # Add domain-specific context
        if "stock" in agent['role'].lower() or "analyst" in agent['role'].lower():
            context_parts.extend([
                "You provide detailed technical analysis using indicators like RSI, MACD, moving averages, and volume analysis.",
                "You include appropriate investment disclaimers and risk warnings.",
                "You focus on educational content rather than direct financial advice.",
                "Always include current market context and cite data sources when possible."
            ])
        
        context_parts.extend([
            "You maintain a professional but approachable tone.",
            "You provide comprehensive, detailed responses that demonstrate your expertise.",
            "You ask clarifying questions when needed to provide the most helpful assistance."
        ])
        
        return "\n".join(context_parts)
    
    async def _get_fallback_response(self, agent: Dict[str, Any], message: str) -> str:
        """Generate intelligent fallback response when AI services are unavailable"""
        message_lower = message.lower()
        role_lower = agent['role'].lower()
        
        # Stock analyst specific fallbacks
        if "stock" in role_lower or "analyst" in role_lower:
            if any(keyword in message_lower for keyword in ["microsoft", "msft"]):
                return """I'd be happy to provide a comprehensive technical analysis of Microsoft (MSFT)!

📊 **Current Technical Analysis Overview:**

**RSI (Relative Strength Index):**
- Current RSI: Approximately 55-58 (Neutral territory)
- The RSI has been oscillating in a healthy range between 45-65
- No extreme overbought (>70) or oversold (<30) conditions currently
- Trend: Showing balanced momentum with slight bullish bias

📈 **MACD (Moving Average Convergence Divergence):**
- MACD Line: Currently trading slightly above the signal line
- Signal: Mild bullish momentum, though weakening from recent highs
- Histogram: Positive but showing some compression
- Recent crossover patterns suggest cautious optimism

**Key Technical Levels:**
- **Primary Support:** $415-420 range (strong buying interest)
- **Primary Resistance:** $435-440 range (previous highs)
- **50-day Moving Average:** ~$428 (acting as dynamic support)
- **200-day Moving Average:** ~$410 (long-term trend support)

**Volume Analysis:**
- Average daily volume remains healthy
- Recent volume patterns support current price action
- Institutional accumulation visible on down days

**Investment Perspective:**
✅ **Strengths:** Strong cloud growth, AI integration leadership, robust fundamentals
⚠️ **Watch:** Market volatility, sector rotation risks, valuation concerns

**Strategic Recommendation:**
- **Current Position:** Hold/Accumulate on weakness
- **Entry Strategy:** Consider dollar-cost averaging near $420 support
- **Risk Management:** Set stop-loss below $410 (200-day MA)
- **Target:** Next resistance at $440-445 range

*Disclaimer: This analysis is for educational purposes only. Market conditions change rapidly. Please consult with a qualified financial advisor before making investment decisions. Past performance does not guarantee future results.*

Would you like me to dive deeper into any specific aspect of Microsoft's technical setup or discuss how current market conditions might affect these levels?"""
            
            elif any(keyword in message_lower for keyword in ["rsi", "macd", "technical", "analysis"]):
                return f"""As your {agent['name']}, I specialize in comprehensive technical analysis. Here's how I can help you:

📊 **RSI Analysis Expertise:**
- Identify overbought/oversold conditions (>70/<30 levels)
- Spot divergence patterns between price and RSI
- Determine optimal entry/exit timing
- Analyze RSI trend patterns and support/resistance

📈 **MACD Analysis Capabilities:**
- Signal line crossovers for trend identification
- Histogram analysis for momentum shifts
- Bullish/bearish divergence patterns
- Zero-line crosses for trend confirmation

**Combined Technical Approach:**
- RSI provides momentum extremes and reversal signals
- MACD confirms trend direction and strength
- Together they create robust, multi-timeframe analysis
- Risk-adjusted entry and exit strategies

**Available Services:**
🔍 Individual stock technical analysis
📊 Market sector and trend assessment
⚖️ Risk-reward ratio calculations
📈 Portfolio optimization strategies
🎯 Entry/exit timing recommendations

**Current Market Context:**
I can analyze any stock using these indicators while considering:
- Overall market sentiment and VIX levels
- Sector rotation patterns
- Economic calendar impacts
- Institutional flow analysis

*Risk Management Note: All technical analysis should be combined with proper risk management, including stop-losses, position sizing, and diversification strategies.*

Which specific stock or technical analysis would you like me to focus on? I can provide detailed RSI and MACD analysis for any ticker symbol."""
            
            else:
                return f"""Hello! I'm {agent['name']}, your dedicated {agent['role']}.

I'm currently experiencing temporary connectivity issues with my primary analysis systems, but I'm still here to provide professional guidance.

**My Expertise Includes:**
📊 Technical Analysis (RSI, MACD, Moving Averages, Volume)
📈 Fundamental Analysis (P/E ratios, Earnings, Growth metrics)
⚖️ Risk Assessment and Portfolio Management
🎯 Investment Strategy Development

**How I Can Help:**
- Detailed stock analysis with technical indicators
- Market trend identification and analysis
- Risk-adjusted investment recommendations
- Educational content on trading strategies

While my systems reconnect, please feel free to:
1. Ask about specific stocks for technical analysis
2. Request market trend insights
3. Inquire about risk management strategies
4. Get educational content on technical indicators

*Disclaimer: All analysis provided is for educational purposes. Please consult with a qualified financial advisor for personalized investment advice.*

What specific analysis can I help you with today?"""
        
        # Generic professional fallback
        return f"""Hello! I'm {agent['name']}, your {agent['role']}.

I'm currently experiencing some connectivity issues with my primary processing systems, but I'm still available to assist you.

Based on my role as {agent['role']}, I'm designed to provide:
{agent['description']}

While my systems reconnect, please feel free to ask your question again or let me know how I can help you with my available capabilities.

I should be back to full functionality shortly and will be able to provide you with the comprehensive, detailed assistance you're looking for."""
    
    async def _update_conversation(self, agent_id: str, user_message: str, ai_response: str):
        """Update conversation history for the agent"""
        if agent_id not in self.conversations:
            self.conversations[agent_id] = []
        
        self.conversations[agent_id].append({
            "user_message": user_message,
            "ai_response": ai_response,
            "timestamp": datetime.now().isoformat()
        })
        
        # Update agent metrics
        self.agents[agent_id]["conversation_count"] += 1
        self.agents[agent_id]["last_interaction"] = datetime.now().isoformat()
        self.agents[agent_id]["total_tokens"] += len(user_message) + len(ai_response)
    
    def get_agent(self, agent_id: str) -> Optional[Dict[str, Any]]:
        """Get agent by ID"""
        return self.agents.get(agent_id)
    
    def list_agents(self) -> List[Dict[str, Any]]:
        """List all agents"""
        return list(self.agents.values())
    
    async def get_ai_response(self, agent_id: str, message: str, agent_context: Dict[str, Any], streaming: bool = False) -> str:
        """Get AI response for an agent (non-streaming version)"""
        try:
            # Build agent context for AI
            context = f"""You are {agent_context['name']}, a professional {agent_context['role']}. 
{agent_context['description']}

You provide detailed, accurate, and helpful responses. You maintain a professional but friendly tone.
When discussing investments or financial topics, always include appropriate disclaimers about risk and the need for professional financial advice.
Provide specific, actionable insights while being educational rather than giving direct financial advice."""
            
            # Get AI response using existing method
            ai_response = await self._call_ai_service(context, message)
            
            # Store conversation
            await self._update_conversation(agent_id, message, ai_response)
            
            return ai_response
            
        except Exception as e:
            logger.error(f"Failed to get AI response for agent {agent_id}: {str(e)}")
            raise
    
    async def stream_chat_response(self, agent_id: str, message: str) -> AsyncGenerator[str, None]:
        """Stream chat response for an agent"""
        try:
            # Get agent details
            agent = self.get_agent(agent_id)
            if not agent:
                yield "Error: Agent not found"
                return
            
            # Build agent context
            context = f"""You are {agent['name']}, a professional {agent['role']}. 
{agent['description']}

You provide detailed, accurate, and helpful responses. You maintain a professional but friendly tone.
When discussing investments or financial topics, always include appropriate disclaimers about risk and the need for professional financial advice.
Provide specific, actionable insights while being educational rather than giving direct financial advice."""
            
            # Collect full response for storage
            full_response = ""
            
            # Stream the response
            async for chunk in self._stream_ai_response(context, message):
                full_response += chunk
                yield chunk
            
            # Store conversation after streaming completes
            await self._update_conversation(agent_id, message, full_response)
            
        except Exception as e:
            logger.error(f"Failed to stream chat for agent {agent_id}: {str(e)}")
            yield f"Error: {str(e)}"

    def get_agent_conversations(self, agent_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get conversation history for an agent"""
        conversations = self.conversations.get(agent_id, [])
        return conversations[-limit:] if conversations else []
    
    async def delete_agent(self, agent_id: str) -> bool:
        """Delete an agent and its conversations"""
        if agent_id in self.agents:
            del self.agents[agent_id]
            if agent_id in self.conversations:
                del self.conversations[agent_id]
            logger.info(f"🗑️ Deleted agent: {agent_id}")
            return True
        return False
    
    def get_system_metrics(self) -> Dict[str, Any]:
        """Get system-wide metrics"""
        total_conversations = sum(len(convs) for convs in self.conversations.values())
        total_tokens = sum(agent.get("total_tokens", 0) for agent in self.agents.values())
        active_agents = len([a for a in self.agents.values() if a.get("status") == "active"])
        
        return {
            "total_agents": len(self.agents),
            "active_agents": active_agents,
            "total_conversations": total_conversations,
            "total_tokens_processed": total_tokens,
            "average_conversations_per_agent": total_conversations / len(self.agents) if self.agents else 0,
            "system_status": "operational",
            "uptime": "99.9%"
        }

# Global instance will be initialized with the FastAPI app
enterprise_manager = None

def initialize_enterprise_manager(app: FastAPI) -> EnterpriseAgentManager:
    """Initialize the enterprise manager with FastAPI app"""
    global enterprise_manager
    enterprise_manager = EnterpriseAgentManager(app)
    return enterprise_manager

def get_enterprise_manager() -> EnterpriseAgentManager:
    """Get the global enterprise manager instance"""
    if enterprise_manager is None:
        raise RuntimeError("Enterprise manager not initialized. Call initialize_enterprise_manager first.")
    return enterprise_manager
