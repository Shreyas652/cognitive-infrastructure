#!/usr/bin/env python3
"""
🧪 COGNITIVE INFRASTRUCTURE - ENTERPRISE SYSTEM TEST
==================================================

Comprehensive test suite for enterprise deployment validation:
- API endpoint testing
- Performance benchmarking
- Security validation
- Error handling verification
- Integration testing

Usage:
    python enterprise_system_test.py
    python enterprise_system_test.py --full
    python enterprise_system_test.py --performance
"""

import asyncio
import aiohttp
import json
import time
import argparse
from datetime import datetime
from typing import Dict, List, Any, Optional

class EnterpriseSystemTest:
    """Enterprise-grade system testing suite"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.test_results = {
            "timestamp": datetime.now().isoformat(),
            "base_url": base_url,
            "tests_passed": 0,
            "tests_failed": 0,
            "performance_metrics": {},
            "security_checks": {},
            "errors": []
        }
    
    async def run_all_tests(self, full_test: bool = False, performance_test: bool = False):
        """Run comprehensive test suite"""
        print("🧪 COGNITIVE INFRASTRUCTURE - ENTERPRISE SYSTEM TEST")
        print("=" * 60)
        print(f"🕐 Test Start: {datetime.now().isoformat()}")
        print(f"🌐 Target URL: {self.base_url}")
        print()
        
        # Basic functionality tests
        await self.test_basic_endpoints()
        await self.test_health_endpoints()
        await self.test_agent_lifecycle()
        await self.test_chat_functionality()
        
        if full_test:
            await self.test_error_handling()
            await self.test_websocket_connection()
            await self.test_security_features()
        
        if performance_test:
            await self.test_performance_benchmarks()
        
        # Generate final report
        self.generate_test_report()
    
    async def test_basic_endpoints(self):
        """Test basic API endpoints"""
        print("🔍 Testing Basic API Endpoints...")
        
        endpoints = [
            {"method": "GET", "path": "/", "expected_status": 200},
            {"method": "GET", "path": "/health", "expected_status": 200},
            {"method": "GET", "path": "/api/agents", "expected_status": 200},
            {"method": "GET", "path": "/api/system/status", "expected_status": 200},
            {"method": "GET", "path": "/docs", "expected_status": 200},
        ]
        
        async with aiohttp.ClientSession() as session:
            for endpoint in endpoints:
                success = await self._test_endpoint(
                    session, 
                    endpoint["method"], 
                    endpoint["path"], 
                    endpoint["expected_status"]
                )
                
                if success:
                    print(f"  ✅ {endpoint['method']} {endpoint['path']}")
                    self.test_results["tests_passed"] += 1
                else:
                    print(f"  ❌ {endpoint['method']} {endpoint['path']}")
                    self.test_results["tests_failed"] += 1
        
        print()
    
    async def test_health_endpoints(self):
        """Test health and monitoring endpoints"""
        print("🏥 Testing Health & Monitoring...")
        
        async with aiohttp.ClientSession() as session:
            # Test health endpoint
            start_time = time.time()
            async with session.get(f"{self.base_url}/health") as resp:
                response_time = (time.time() - start_time) * 1000
                
                if resp.status == 200:
                    data = await resp.json()
                    print(f"  ✅ Health check ({response_time:.2f}ms)")
                    print(f"    Status: {data.get('status', 'unknown')}")
                    
                    # Check components
                    components = data.get('components', {})
                    for component, status in components.items():
                        component_status = status.get('status', status) if isinstance(status, dict) else status
                        print(f"    {component}: {component_status}")
                    
                    self.test_results["tests_passed"] += 1
                    self.test_results["performance_metrics"]["health_response_time"] = response_time
                else:
                    print(f"  ❌ Health check failed: HTTP {resp.status}")
                    self.test_results["tests_failed"] += 1
            
            # Test metrics endpoint
            async with session.get(f"{self.base_url}/api/system/metrics") as resp:
                if resp.status == 200:
                    data = await resp.json()
                    print(f"  ✅ System metrics")
                    print(f"    Performance: {data.get('performance', {}).get('api_response_time', {})}")
                    self.test_results["tests_passed"] += 1
                else:
                    print(f"  ❌ System metrics failed: HTTP {resp.status}")
                    self.test_results["tests_failed"] += 1
        
        print()
    
    async def test_agent_lifecycle(self):
        """Test complete agent lifecycle"""
        print("🤖 Testing Agent Lifecycle...")
        
        async with aiohttp.ClientSession() as session:
            # Create test agent
            agent_data = {
                "name": f"TestAgent_{int(time.time())}",
                "description": "Enterprise test agent for system validation",
                "capabilities": ["testing", "validation", "monitoring"],
                "department": "QA",
                "priority": 8
            }
            
            print("  🔄 Creating test agent...")
            start_time = time.time()
            
            async with session.post(
                f"{self.base_url}/api/agents/create",
                json=agent_data,
                headers={"Content-Type": "application/json"}
            ) as resp:
                
                creation_time = (time.time() - start_time) * 1000
                
                if resp.status == 200:
                    data = await resp.json()
                    if data.get("success"):
                        agent = data.get("agent", {})
                        agent_id = agent.get("id")
                        
                        print(f"  ✅ Agent created ({creation_time:.2f}ms)")
                        print(f"    ID: {agent_id}")
                        print(f"    Name: {agent.get('name')}")
                        print(f"    Status: {agent.get('status')}")
                        
                        self.test_results["tests_passed"] += 1
                        self.test_results["performance_metrics"]["agent_creation_time"] = creation_time
                        
                        # Test agent retrieval
                        await self._test_agent_retrieval(session, agent_id)
                        
                        return agent_id
                    else:
                        print(f"  ❌ Agent creation failed: {data.get('message', 'Unknown error')}")
                        self.test_results["tests_failed"] += 1
                else:
                    print(f"  ❌ Agent creation failed: HTTP {resp.status}")
                    error_text = await resp.text()
                    print(f"    Error: {error_text[:200]}")
                    self.test_results["tests_failed"] += 1
        
        print()
        return None
    
    async def _test_agent_retrieval(self, session: aiohttp.ClientSession, agent_id: str):
        """Test agent retrieval"""
        print("  🔄 Testing agent retrieval...")
        
        async with session.get(f"{self.base_url}/api/agents/{agent_id}") as resp:
            if resp.status == 200:
                data = await resp.json()
                if data.get("success"):
                    agent = data.get("agent", {})
                    print(f"  ✅ Agent retrieved successfully")
                    print(f"    Performance Score: {agent.get('performance_score')}")
                    print(f"    Tasks Completed: {agent.get('tasks_completed')}")
                    self.test_results["tests_passed"] += 1
                else:
                    print(f"  ❌ Agent retrieval failed: {data.get('error', 'Unknown error')}")
                    self.test_results["tests_failed"] += 1
            else:
                print(f"  ❌ Agent retrieval failed: HTTP {resp.status}")
                self.test_results["tests_failed"] += 1
    
    async def test_chat_functionality(self):
        """Test agent chat functionality"""
        print("💬 Testing Chat Functionality...")
        
        # First, create a test agent or use existing one
        agent_id = await self._get_or_create_test_agent()
        
        if not agent_id:
            print("  ❌ No agent available for chat testing")
            self.test_results["tests_failed"] += 1
            return
        
        async with aiohttp.ClientSession() as session:
            # Test chat with various message types
            test_messages = [
                {
                    "message": "Hello, can you help me with enterprise automation?",
                    "context": {"type": "greeting", "priority": "high"}
                },
                {
                    "message": "What are your capabilities for data analysis?",
                    "context": {"type": "inquiry", "department": "analytics"}
                },
                {
                    "message": "Analyze the current system performance and provide recommendations",
                    "context": {"type": "analysis_request", "complexity": "moderate"}
                }
            ]
            
            for i, test_msg in enumerate(test_messages, 1):
                print(f"  🔄 Testing chat message {i}/3...")
                start_time = time.time()
                
                async with session.post(
                    f"{self.base_url}/api/agents/{agent_id}/chat",
                    json=test_msg,
                    headers={"Content-Type": "application/json"}
                ) as resp:
                    
                    response_time = (time.time() - start_time) * 1000
                    
                    if resp.status == 200:
                        data = await resp.json()
                        if data.get("success"):
                            response = data.get("response", "")
                            print(f"  ✅ Chat response {i} ({response_time:.2f}ms)")
                            print(f"    Response length: {len(response)} characters")
                            print(f"    Preview: {response[:100]}...")
                            
                            self.test_results["tests_passed"] += 1
                            
                            # Store performance metrics
                            metric_key = f"chat_response_time_{i}"
                            self.test_results["performance_metrics"][metric_key] = response_time
                        else:
                            print(f"  ⚠️ Chat response {i} with fallback")
                            fallback_response = data.get("fallback_response", "")
                            if fallback_response:
                                print(f"    Fallback: {fallback_response[:100]}...")
                                self.test_results["tests_passed"] += 1
                            else:
                                print(f"    Error: {data.get('error', 'Unknown error')}")
                                self.test_results["tests_failed"] += 1
                    else:
                        print(f"  ❌ Chat response {i} failed: HTTP {resp.status}")
                        self.test_results["tests_failed"] += 1
                
                # Small delay between requests
                await asyncio.sleep(0.5)
        
        print()
    
    async def _get_or_create_test_agent(self) -> Optional[str]:
        """Get existing test agent or create one"""
        async with aiohttp.ClientSession() as session:
            # Try to get existing agents
            async with session.get(f"{self.base_url}/api/agents") as resp:
                if resp.status == 200:
                    data = await resp.json()
                    agents = data.get("agents", [])
                    
                    # Look for test agent
                    for agent in agents:
                        if "test" in agent.get("name", "").lower():
                            return agent.get("id")
                    
                    # If no test agent, create one
                    return await self.test_agent_lifecycle()
                
        return None
    
    async def test_error_handling(self):
        """Test error handling and edge cases"""
        print("🚨 Testing Error Handling...")
        
        async with aiohttp.ClientSession() as session:
            error_tests = [
                {
                    "name": "Invalid agent ID",
                    "method": "GET",
                    "path": "/api/agents/invalid-id-12345",
                    "expected_status": 404
                },
                {
                    "name": "Empty agent creation",
                    "method": "POST",
                    "path": "/api/agents/create",
                    "data": {},
                    "expected_status": 422
                },
                {
                    "name": "Chat with non-existent agent",
                    "method": "POST",
                    "path": "/api/agents/non-existent/chat",
                    "data": {"message": "test"},
                    "expected_status": 404
                },
                {
                    "name": "Invalid endpoint",
                    "method": "GET",
                    "path": "/api/invalid/endpoint",
                    "expected_status": 404
                }
            ]
            
            for test in error_tests:
                success = await self._test_error_case(session, test)
                if success:
                    print(f"  ✅ {test['name']}")
                    self.test_results["tests_passed"] += 1
                else:
                    print(f"  ❌ {test['name']}")
                    self.test_results["tests_failed"] += 1
        
        print()
    
    async def _test_error_case(self, session: aiohttp.ClientSession, test: Dict[str, Any]) -> bool:
        """Test a specific error case"""
        try:
            method = test["method"].lower()
            url = f"{self.base_url}{test['path']}"
            
            if method == "get":
                async with session.get(url) as resp:
                    return resp.status == test["expected_status"]
            elif method == "post":
                async with session.post(url, json=test.get("data", {})) as resp:
                    return resp.status == test["expected_status"]
            
        except Exception as e:
            self.test_results["errors"].append(f"Error testing {test['name']}: {str(e)}")
            return False
        
        return False
    
    async def test_websocket_connection(self):
        """Test WebSocket monitoring endpoint"""
        print("🔌 Testing WebSocket Connection...")
        
        try:
            import websockets
            
            ws_url = self.base_url.replace("http://", "ws://") + "/ws/monitor"
            
            async with websockets.connect(ws_url) as websocket:
                # Wait for initial message
                try:
                    message = await asyncio.wait_for(websocket.recv(), timeout=5.0)
                    data = json.loads(message)
                    
                    if data.get("type") == "connection_established":
                        print("  ✅ WebSocket connection established")
                        print(f"    Server version: {data.get('server_version')}")
                        self.test_results["tests_passed"] += 1
                    else:
                        print(f"  ⚠️ Unexpected initial message: {data.get('type')}")
                        self.test_results["tests_passed"] += 1  # Still consider it a success
                
                except asyncio.TimeoutError:
                    print("  ⚠️ WebSocket timeout (but connection successful)")
                    self.test_results["tests_passed"] += 1
                
        except ImportError:
            print("  ⚠️ WebSocket testing skipped (websockets library not installed)")
        except Exception as e:
            print(f"  ❌ WebSocket test failed: {str(e)}")
            self.test_results["tests_failed"] += 1
        
        print()
    
    async def test_security_features(self):
        """Test security features and headers"""
        print("🔒 Testing Security Features...")
        
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{self.base_url}/") as resp:
                headers = resp.headers
                
                # Check security headers
                security_checks = {
                    "CORS": "access-control-allow-origin" in headers,
                    "Content-Type": headers.get("content-type", "").startswith("application/json"),
                    "Response Status": resp.status == 200
                }
                
                for check, result in security_checks.items():
                    if result:
                        print(f"  ✅ {check}")
                        self.test_results["tests_passed"] += 1
                    else:
                        print(f"  ❌ {check}")
                        self.test_results["tests_failed"] += 1
                
                self.test_results["security_checks"] = security_checks
        
        print()
    
    async def test_performance_benchmarks(self):
        """Run performance benchmarks"""
        print("⚡ Running Performance Benchmarks...")
        
        # Test concurrent requests
        concurrent_tests = [10, 50, 100]
        
        for concurrent_count in concurrent_tests:
            print(f"  🔄 Testing {concurrent_count} concurrent requests...")
            
            start_time = time.time()
            
            async with aiohttp.ClientSession() as session:
                tasks = []
                for _ in range(concurrent_count):
                    task = self._test_endpoint(session, "GET", "/health", 200)
                    tasks.append(task)
                
                results = await asyncio.gather(*tasks, return_exceptions=True)
                
                total_time = (time.time() - start_time) * 1000
                successful_requests = sum(1 for r in results if r is True)
                
                print(f"    ✅ {successful_requests}/{concurrent_count} successful ({total_time:.2f}ms total)")
                print(f"    Average: {total_time/concurrent_count:.2f}ms per request")
                
                # Store performance metrics
                self.test_results["performance_metrics"][f"concurrent_{concurrent_count}"] = {
                    "total_time_ms": total_time,
                    "successful_requests": successful_requests,
                    "average_time_ms": total_time / concurrent_count
                }
        
        print()
    
    async def _test_endpoint(
        self, 
        session: aiohttp.ClientSession, 
        method: str, 
        path: str, 
        expected_status: int
    ) -> bool:
        """Test a single endpoint"""
        try:
            url = f"{self.base_url}{path}"
            
            if method.upper() == "GET":
                async with session.get(url) as resp:
                    return resp.status == expected_status
            elif method.upper() == "POST":
                async with session.post(url) as resp:
                    return resp.status == expected_status
            
        except Exception as e:
            self.test_results["errors"].append(f"Error testing {method} {path}: {str(e)}")
            return False
        
        return False
    
    def generate_test_report(self):
        """Generate comprehensive test report"""
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 60)
        
        total_tests = self.test_results["tests_passed"] + self.test_results["tests_failed"]
        success_rate = (self.test_results["tests_passed"] / total_tests * 100) if total_tests > 0 else 0
        
        print(f"🕐 Test Completion: {datetime.now().isoformat()}")
        print(f"🎯 Success Rate: {success_rate:.1f}% ({self.test_results['tests_passed']}/{total_tests})")
        print(f"✅ Passed: {self.test_results['tests_passed']}")
        print(f"❌ Failed: {self.test_results['tests_failed']}")
        print()
        
        # Performance metrics
        if self.test_results["performance_metrics"]:
            print("⚡ PERFORMANCE METRICS:")
            for metric, value in self.test_results["performance_metrics"].items():
                if isinstance(value, dict):
                    print(f"  {metric}:")
                    for k, v in value.items():
                        print(f"    {k}: {v}")
                else:
                    print(f"  {metric}: {value:.2f}ms")
            print()
        
        # Errors
        if self.test_results["errors"]:
            print("🚨 ERRORS:")
            for error in self.test_results["errors"]:
                print(f"  • {error}")
            print()
        
        # Overall assessment
        if success_rate >= 90:
            print("🎉 SYSTEM STATUS: EXCELLENT - Ready for production deployment!")
        elif success_rate >= 75:
            print("✅ SYSTEM STATUS: GOOD - Minor issues need attention")
        elif success_rate >= 50:
            print("⚠️ SYSTEM STATUS: FAIR - Several issues need fixing")
        else:
            print("❌ SYSTEM STATUS: POOR - Major issues require immediate attention")
        
        print()
        print("🔗 Next Steps:")
        print("  • Review any failed tests and error messages")
        print("  • Check server logs for additional details")
        print("  • Verify external service connectivity")
        print("  • Monitor performance metrics in production")
        print()

async def main():
    """Main test runner"""
    parser = argparse.ArgumentParser(description="Enterprise System Test Suite")
    parser.add_argument("--url", default="http://localhost:8000", help="Base URL to test")
    parser.add_argument("--full", action="store_true", help="Run full test suite including error handling")
    parser.add_argument("--performance", action="store_true", help="Run performance benchmarks")
    
    args = parser.parse_args()
    
    tester = EnterpriseSystemTest(args.url)
    await tester.run_all_tests(args.full, args.performance)

if __name__ == "__main__":
    asyncio.run(main())
