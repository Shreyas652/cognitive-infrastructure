"""
Ollama Client Integration

This module provides a clean interface to interact with local Ollama models.
It's the core of our FREE AI stack - no API costs, complete privacy!
"""

import asyncio
import json
import logging
import aiohttp
from typing import Dict, List, Optional, Any
from dataclasses import dataclass


@dataclass
class OllamaModel:
    name: str
    size: str
    modified: str
    digest: str


class OllamaClient:
    """
    Client for interacting with local Ollama models.
    
    This is our secret weapon for completely FREE AI processing!
    No OpenAI costs, no API limits, just pure local AI power.
    """
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.logger = logging.getLogger(__name__)
        self.session = None
        
        # Default model configurations
        self.default_config = {
            "temperature": 0.1,
            "top_p": 0.9,
            "top_k": 40,
            "repeat_penalty": 1.1,
            "num_ctx": 4096,
            "num_predict": 1024
        }
    
    async def __aenter__(self):
        """Async context manager entry."""
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        if self.session:
            await self.session.close()
    
    async def _get_session(self):
        """Get or create aiohttp session."""
        if not self.session:
            self.session = aiohttp.ClientSession()
        return self.session
    
    async def generate(
        self, 
        prompt: str, 
        model: str = "llama3.1:8b",
        temperature: float = 0.1,
        max_tokens: int = 1024,
        stream: bool = False
    ) -> str:
        """
        Generate text using the specified Ollama model.
        
        Args:
            prompt: The input prompt
            model: Model name (e.g., "llama3.1:8b", "codellama:13b")
            temperature: Randomness control (0.0-1.0)
            max_tokens: Maximum tokens to generate
            stream: Whether to stream the response
            
        Returns:
            Generated text response
        """
        try:
            session = await self._get_session()
            
            payload = {
                "model": model,
                "prompt": prompt,
                "stream": stream,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens,
                    **self.default_config
                }
            }
            
            self.logger.info(f"🤖 Generating with {model}: {prompt[:100]}...")
            
            async with session.post(f"{self.base_url}/api/generate", json=payload) as response:
                if response.status == 200:
                    if stream:
                        return await self._handle_stream_response(response)
                    else:
                        result = await response.json()
                        generated_text = result.get("response", "")
                        self.logger.info(f"✅ Generated {len(generated_text)} characters")
                        return generated_text
                else:
                    error_text = await response.text()
                    self.logger.error(f"❌ Ollama API error: {response.status} - {error_text}")
                    raise Exception(f"Ollama API error: {response.status}")
                    
        except Exception as e:
            self.logger.error(f"❌ Generation failed: {str(e)}")
            raise
    
    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: str = "llama3.1:8b",
        temperature: float = 0.1
    ) -> str:
        """
        Chat completion using the Ollama chat endpoint.
        
        Args:
            messages: List of chat messages [{"role": "user", "content": "..."}]
            model: Model name
            temperature: Randomness control
            
        Returns:
            Assistant's response
        """
        try:
            session = await self._get_session()
            
            payload = {
                "model": model,
                "messages": messages,
                "stream": False,
                "options": {
                    "temperature": temperature,
                    **self.default_config
                }
            }
            
            self.logger.info(f"💬 Chat with {model}: {len(messages)} messages")
            
            async with session.post(f"{self.base_url}/api/chat", json=payload) as response:
                if response.status == 200:
                    result = await response.json()
                    assistant_message = result.get("message", {}).get("content", "")
                    self.logger.info(f"✅ Chat response: {len(assistant_message)} characters")
                    return assistant_message
                else:
                    error_text = await response.text()
                    self.logger.error(f"❌ Chat API error: {response.status} - {error_text}")
                    raise Exception(f"Chat API error: {response.status}")
                    
        except Exception as e:
            self.logger.error(f"❌ Chat failed: {str(e)}")
            raise
    
    async def embed(
        self,
        text: str,
        model: str = "nomic-embed-text"
    ) -> List[float]:
        """
        Generate embeddings for text using Ollama.
        
        Args:
            text: Text to embed
            model: Embedding model name
            
        Returns:
            List of embedding values
        """
        try:
            session = await self._get_session()
            
            payload = {
                "model": model,
                "prompt": text
            }
            
            self.logger.info(f"🔍 Embedding text with {model}: {text[:50]}...")
            
            async with session.post(f"{self.base_url}/api/embeddings", json=payload) as response:
                if response.status == 200:
                    result = await response.json()
                    embeddings = result.get("embedding", [])
                    self.logger.info(f"✅ Generated {len(embeddings)}-dimensional embedding")
                    return embeddings
                else:
                    error_text = await response.text()
                    self.logger.error(f"❌ Embedding API error: {response.status} - {error_text}")
                    raise Exception(f"Embedding API error: {response.status}")
                    
        except Exception as e:
            self.logger.error(f"❌ Embedding failed: {str(e)}")
            raise
    
    async def list_models(self) -> List[OllamaModel]:
        """
        List all available Ollama models.
        
        Returns:
            List of available models
        """
        try:
            session = await self._get_session()
            
            async with session.get(f"{self.base_url}/api/tags") as response:
                if response.status == 200:
                    result = await response.json()
                    models = []
                    for model_data in result.get("models", []):
                        models.append(OllamaModel(
                            name=model_data.get("name", ""),
                            size=model_data.get("size", ""),
                            modified=model_data.get("modified_at", ""),
                            digest=model_data.get("digest", "")
                        ))
                    
                    self.logger.info(f"📋 Found {len(models)} available models")
                    return models
                else:
                    error_text = await response.text()
                    self.logger.error(f"❌ List models error: {response.status} - {error_text}")
                    raise Exception(f"List models error: {response.status}")
                    
        except Exception as e:
            self.logger.error(f"❌ Failed to list models: {str(e)}")
            raise
    
    async def pull_model(self, model: str) -> bool:
        """
        Pull a model from the Ollama registry.
        
        Args:
            model: Model name to pull (e.g., "llama3.1:8b")
            
        Returns:
            True if successful
        """
        try:
            session = await self._get_session()
            
            payload = {"name": model}
            
            self.logger.info(f"📥 Pulling model: {model}")
            
            async with session.post(f"{self.base_url}/api/pull", json=payload) as response:
                if response.status == 200:
                    # Handle streaming pull response
                    async for chunk in response.content.iter_chunked(1024):
                        # Parse progress if needed
                        pass
                    
                    self.logger.info(f"✅ Successfully pulled model: {model}")
                    return True
                else:
                    error_text = await response.text()
                    self.logger.error(f"❌ Pull model error: {response.status} - {error_text}")
                    return False
                    
        except Exception as e:
            self.logger.error(f"❌ Failed to pull model: {str(e)}")
            return False
    
    async def check_health(self) -> Dict[str, Any]:
        """
        Check if Ollama is running and responsive.
        
        Returns:
            Health status information
        """
        try:
            session = await self._get_session()
            
            # Try to connect to Ollama
            async with session.get(f"{self.base_url}/api/tags", timeout=5) as response:
                if response.status == 200:
                    models = await self.list_models()
                    return {
                        "status": "healthy",
                        "url": self.base_url,
                        "models_available": len(models),
                        "models": [m.name for m in models[:5]]  # First 5 models
                    }
                else:
                    return {
                        "status": "unhealthy",
                        "url": self.base_url,
                        "error": f"HTTP {response.status}"
                    }
                    
        except asyncio.TimeoutError:
            return {
                "status": "timeout",
                "url": self.base_url,
                "error": "Connection timeout"
            }
        except Exception as e:
            return {
                "status": "error",
                "url": self.base_url,
                "error": str(e)
            }
    
    async def _handle_stream_response(self, response) -> str:
        """Handle streaming response from Ollama."""
        full_response = ""
        
        async for chunk in response.content.iter_chunked(1024):
            try:
                # Parse each chunk as JSON
                chunk_text = chunk.decode('utf-8')
                for line in chunk_text.strip().split('\n'):
                    if line:
                        chunk_data = json.loads(line)
                        if 'response' in chunk_data:
                            full_response += chunk_data['response']
                        
                        # Check if done
                        if chunk_data.get('done', False):
                            break
            except json.JSONDecodeError:
                continue
        
        return full_response
    
    async def get_model_info(self, model: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific model.
        
        Args:
            model: Model name
            
        Returns:
            Model information
        """
        try:
            session = await self._get_session()
            
            payload = {"name": model}
            
            async with session.post(f"{self.base_url}/api/show", json=payload) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    error_text = await response.text()
                    self.logger.error(f"❌ Model info error: {response.status} - {error_text}")
                    return {}
                    
        except Exception as e:
            self.logger.error(f"❌ Failed to get model info: {str(e)}")
            return {}


# Global instance for easy access
ollama_client = OllamaClient()
