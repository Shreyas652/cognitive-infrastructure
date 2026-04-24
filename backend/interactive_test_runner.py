"""
🎯 INTERACTIVE TEST RUNNER
=========================
Execute test scenarios directly against your Cognitive Infrastructure
"""

import requests
import json
import time
import asyncio
import websocket
from datetime import datetime
from typing import Dict, List, Any
import threading

class CognitiveInfrastructureTestRunner:
    """Interactive test runner for the Cognitive Infrastructure system"""
    
    def __init__(self, 
                 backend_url="http://localhost:8000",
                 frontend_url="http://localhost:1337", 
                 websocket_url="ws://localhost:8000/ws"):
        self.backend_url = backend_url
        self.frontend_url = frontend_url  
        self.websocket_url = websocket_url
        self.test_results = []
        self.session_id = f"test_session_{int(time.time())}"
        
    def check_system_health(self) -> Dict[str, Any]:
        """Verify all system components are running"""
        health_check = {
            "timestamp": datetime.now().isoformat(),
            "backend_status": "unknown",
            "ollama_status": "unknown", 
            "frontend_status": "unknown",
            "overall_health": "unknown"
        }
        
        try:
            # Check backend health
            response = requests.get(f"{self.backend_url}/api/health", timeout=5)
            if response.status_code == 200:
                health_data = response.json()
                health_check["backend_status"] = "healthy"
                health_check["ollama_status"] = "healthy" if health_data.get("ollama_connected") else "disconnected"
            else:
                health_check["backend_status"] = f"error_{response.status_code}"
        except Exception as e:
            health_check["backend_status"] = f"connection_error: {str(e)}"
            
        try:
            # Check frontend (basic connectivity)
            response = requests.get(self.frontend_url, timeout=5)
            health_check["frontend_status"] = "healthy" if response.status_code == 200 else f"error_{response.status_code}"
        except Exception as e:
            health_check["frontend_status"] = f"connection_error: {str(e)}"
            
        # Determine overall health
        if (health_check["backend_status"] == "healthy" and 
            health_check["ollama_status"] == "healthy" and
            health_check["frontend_status"] == "healthy"):
            health_check["overall_health"] = "🟢 FULLY OPERATIONAL"
        elif health_check["backend_status"] == "healthy":
            health_check["overall_health"] = "🟡 PARTIALLY OPERATIONAL" 
        else:
            health_check["overall_health"] = "🔴 SYSTEM DOWN"
            
        return health_check
    
    def create_test_agent(self, agent_config: Dict[str, Any]) -> Dict[str, Any]:
        """Create an agent using the API"""
        test_result = {
            "test_name": f"create_agent_{agent_config.get('agent_name', 'unknown')}",
            "timestamp": datetime.now().isoformat(),
            "status": "unknown",
            "execution_time": 0,
            "details": {}
        }
        
        start_time = time.time()
        
        try:
            response = requests.post(
                f"{self.backend_url}/api/agents",
                json=agent_config,
                timeout=30
            )
            
            execution_time = time.time() - start_time
            test_result["execution_time"] = round(execution_time, 2)
            
            if response.status_code == 200:
                agent_data = response.json()
                test_result["status"] = "✅ SUCCESS"
                test_result["details"] = {
                    "agent_id": agent_data.get("id"),
                    "agent_name": agent_data.get("name"),
                    "capabilities": agent_data.get("capabilities", []),
                    "response_time": f"{execution_time:.2f}s"
                }
            else:
                test_result["status"] = "❌ FAILED"
                test_result["details"] = {
                    "status_code": response.status_code,
                    "error_message": response.text
                }
                
        except Exception as e:
            test_result["status"] = "❌ ERROR"
            test_result["execution_time"] = time.time() - start_time
            test_result["details"] = {"error": str(e)}
            
        self.test_results.append(test_result)
        return test_result
    
    def test_agent_conversation(self, agent_id: str, message: str) -> Dict[str, Any]:
        """Test conversation with a created agent"""
        test_result = {
            "test_name": f"conversation_agent_{agent_id}",
            "timestamp": datetime.now().isoformat(),
            "status": "unknown",
            "execution_time": 0,
            "details": {}
        }
        
        start_time = time.time()
        
        try:
            response = requests.post(
                f"{self.backend_url}/api/agents/{agent_id}/chat",
                json={"message": message},
                timeout=60
            )
            
            execution_time = time.time() - start_time
            test_result["execution_time"] = round(execution_time, 2)
            
            if response.status_code == 200:
                chat_data = response.json()
                test_result["status"] = "✅ SUCCESS"
                test_result["details"] = {
                    "response_received": True,
                    "response_length": len(chat_data.get("response", "")),
                    "response_time": f"{execution_time:.2f}s",
                    "message_sent": message,
                    "agent_response": chat_data.get("response", "")[:200] + "..." if len(chat_data.get("response", "")) > 200 else chat_data.get("response", "")
                }
            else:
                test_result["status"] = "❌ FAILED"
                test_result["details"] = {
                    "status_code": response.status_code,
                    "error_message": response.text
                }
                
        except Exception as e:
            test_result["status"] = "❌ ERROR"
            test_result["execution_time"] = time.time() - start_time
            test_result["details"] = {"error": str(e)}
            
        self.test_results.append(test_result)
        return test_result
    
    def run_basic_functionality_tests(self) -> List[Dict[str, Any]]:
        """Run the essential functionality tests"""
        print("🚀 Running Basic Functionality Tests...")
        results = []
        
        # Test 1: System Health Check
        print("   📊 Checking system health...")
        health = self.check_system_health()
        results.append(health)
        print(f"   Status: {health['overall_health']}")
        
        if health['overall_health'] == "🔴 SYSTEM DOWN":
            print("   ⚠️  System not ready for testing. Please check your setup.")
            return results
            
        # Test 2: Simple Agent Creation
        print("   🤖 Creating test agent...")
        blog_agent = {
            "agent_name": "TestBlogWriter", 
            "agent_description": "Creates engaging blog posts about technology trends",
            "capabilities": ["content_writing", "research", "seo_optimization"],
            "personality": "Professional yet accessible"
        }
        
        creation_result = self.create_test_agent(blog_agent)
        results.append(creation_result)
        print(f"   Status: {creation_result['status']} (⏱️ {creation_result['execution_time']}s)")
        
        # Test 3: Agent Conversation
        if creation_result['status'] == "✅ SUCCESS":
            agent_id = creation_result['details'].get('agent_id')
            if agent_id:
                print("   💬 Testing agent conversation...")
                conversation_result = self.test_agent_conversation(
                    agent_id, 
                    "Write a brief intro about AI in healthcare"
                )
                results.append(conversation_result)
                print(f"   Status: {conversation_result['status']} (⏱️ {conversation_result['execution_time']}s)")
                
                if conversation_result['status'] == "✅ SUCCESS":
                    print(f"   📝 Agent Response Preview: {conversation_result['details']['agent_response'][:100]}...")
        
        return results
    
    def run_business_scenario_test(self, scenario_name: str) -> List[Dict[str, Any]]:
        """Run a specific business scenario test"""
        scenarios = {
            "customer_support": {
                "agent_name": "SupportBot-Elite",
                "agent_description": "Handles customer inquiries with empathy and accuracy", 
                "capabilities": ["natural_language_processing", "knowledge_base_search", "escalation_management"],
                "test_queries": [
                    "My subscription isn't working after payment",
                    "How do I cancel my account?",
                    "I need help with billing issues"
                ]
            },
            "data_analyst": {
                "agent_name": "DataAnalyst-Pro",
                "agent_description": "Analyzes business data and generates insights",
                "capabilities": ["data_analysis", "visualization", "reporting"],
                "test_queries": [
                    "Analyze this sales data: Q1: $100k, Q2: $150k, Q3: $120k, Q4: $180k",
                    "What trends do you see in customer acquisition over the past year?",
                    "Create a summary report of key performance indicators"
                ]
            },
            "content_creator": {
                "agent_name": "ContentMaster",
                "agent_description": "Creates marketing content across platforms",
                "capabilities": ["copywriting", "seo_optimization", "social_media"],
                "test_queries": [
                    "Write a LinkedIn post about remote work benefits",
                    "Create email subject lines for a product launch", 
                    "Generate hashtags for a tech conference"
                ]
            }
        }
        
        if scenario_name not in scenarios:
            print(f"❌ Scenario '{scenario_name}' not found")
            return []
            
        scenario = scenarios[scenario_name]
        results = []
        
        print(f"🏢 Running Business Scenario: {scenario_name.title()}")
        
        # Create the agent
        print("   🤖 Creating specialized agent...")
        creation_result = self.create_test_agent(scenario)
        results.append(creation_result)
        print(f"   Status: {creation_result['status']} (⏱️ {creation_result['execution_time']}s)")
        
        # Test multiple conversations
        if creation_result['status'] == "✅ SUCCESS":
            agent_id = creation_result['details'].get('agent_id')
            if agent_id:
                for i, query in enumerate(scenario['test_queries'], 1):
                    print(f"   💬 Testing query {i}/3...")
                    conversation_result = self.test_agent_conversation(agent_id, query)
                    results.append(conversation_result)
                    print(f"   Status: {conversation_result['status']} (⏱️ {conversation_result['execution_time']}s)")
                    
                    if conversation_result['status'] == "✅ SUCCESS":
                        print(f"   📝 Response Preview: {conversation_result['details']['agent_response'][:80]}...")
                    
                    time.sleep(1)  # Brief pause between requests
        
        return results
    
    def run_performance_test(self, concurrent_agents: int = 3) -> List[Dict[str, Any]]:
        """Run basic performance test with multiple agents"""
        print(f"⚡ Running Performance Test ({concurrent_agents} concurrent agents)...")
        results = []
        
        # Create multiple agents simultaneously
        agents_to_create = []
        for i in range(concurrent_agents):
            agents_to_create.append({
                "agent_name": f"PerfTest-Agent-{i+1}",
                "agent_description": f"Performance testing agent #{i+1}",
                "capabilities": ["testing", "performance_validation"],
                "test_id": i+1
            })
        
        start_time = time.time()
        created_agents = []
        
        for agent_config in agents_to_create:
            print(f"   🤖 Creating agent {agent_config['test_id']}/{concurrent_agents}...")
            result = self.create_test_agent(agent_config)
            created_agents.append(result)
            results.append(result)
            
        total_creation_time = time.time() - start_time
        successful_agents = [r for r in created_agents if r['status'] == "✅ SUCCESS"]
        
        print(f"   📊 Creation Summary: {len(successful_agents)}/{concurrent_agents} successful")
        print(f"   ⏱️  Total Time: {total_creation_time:.2f}s")
        print(f"   📈 Average Time per Agent: {total_creation_time/concurrent_agents:.2f}s")
        
        # Test concurrent conversations
        if successful_agents:
            print("   💬 Testing concurrent conversations...")
            conversation_start = time.time()
            
            for result in successful_agents:
                agent_id = result['details'].get('agent_id')
                if agent_id:
                    conv_result = self.test_agent_conversation(
                        agent_id, 
                        f"Perform a performance test response. Current time: {datetime.now()}"
                    )
                    results.append(conv_result)
            
            conversation_time = time.time() - conversation_start
            print(f"   ⏱️  Conversation Time: {conversation_time:.2f}s")
        
        return results
    
    def generate_test_report(self) -> str:
        """Generate a comprehensive test report"""
        if not self.test_results:
            return "No test results available."
            
        successful_tests = [r for r in self.test_results if r.get('status') == "✅ SUCCESS"]
        failed_tests = [r for r in self.test_results if r.get('status') in ["❌ FAILED", "❌ ERROR"]]
        
        avg_execution_time = sum(r.get('execution_time', 0) for r in self.test_results) / len(self.test_results)
        
        report = f"""
🧪 COGNITIVE INFRASTRUCTURE TEST REPORT
========================================
Session ID: {self.session_id}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📊 SUMMARY STATISTICS
- Total Tests Run: {len(self.test_results)}
- Successful: {len(successful_tests)} (✅ {len(successful_tests)/len(self.test_results)*100:.1f}%)
- Failed: {len(failed_tests)} (❌ {len(failed_tests)/len(self.test_results)*100:.1f}%)
- Average Execution Time: {avg_execution_time:.2f}s

🎯 PERFORMANCE METRICS
- Fastest Test: {min(r.get('execution_time', 0) for r in self.test_results):.2f}s
- Slowest Test: {max(r.get('execution_time', 0) for r in self.test_results):.2f}s
- Tests Under 10s: {len([r for r in self.test_results if r.get('execution_time', 0) < 10])}
- Tests Over 30s: {len([r for r in self.test_results if r.get('execution_time', 0) > 30])}

📋 DETAILED RESULTS
-------------------
"""
        
        for result in self.test_results:
            report += f"\n{result.get('status', '❓')} {result.get('test_name', 'Unknown Test')}\n"
            report += f"   ⏱️  Execution Time: {result.get('execution_time', 0):.2f}s\n"
            report += f"   📅 Timestamp: {result.get('timestamp', 'Unknown')}\n"
            
            if result.get('details'):
                for key, value in result['details'].items():
                    if key not in ['agent_response']:  # Skip long responses in summary
                        report += f"   📝 {key}: {value}\n"
            report += "\n"
        
        report += """
🚀 RECOMMENDATIONS
- ✅ Tests completing in < 10s indicate good performance
- ⚠️  Tests taking > 30s may need optimization
- 🎯 Success rate > 90% indicates stable system
- 📈 Monitor memory usage during concurrent tests

🔧 NEXT STEPS
1. Address any failed tests
2. Optimize slow-performing operations  
3. Scale test scenarios for production load
4. Implement automated test scheduling
"""
        
        return report

def main():
    """Interactive test runner main function"""
    runner = CognitiveInfrastructureTestRunner()
    
    print("🧪 COGNITIVE INFRASTRUCTURE TEST RUNNER")
    print("=" * 50)
    print()
    
    while True:
        print("Available Test Options:")
        print("1. 🏥 System Health Check")
        print("2. 🚀 Basic Functionality Tests")
        print("3. 🏢 Business Scenario Test")
        print("4. ⚡ Performance Test")
        print("5. 📊 Generate Test Report")
        print("6. 🔄 Run All Tests")
        print("7. 🚪 Exit")
        print()
        
        choice = input("Select test option (1-7): ").strip()
        
        if choice == "1":
            health = runner.check_system_health()
            print(f"\n🏥 System Health: {health['overall_health']}")
            print(f"   Backend: {health['backend_status']}")
            print(f"   Ollama: {health['ollama_status']}")
            print(f"   Frontend: {health['frontend_status']}")
            
        elif choice == "2":
            runner.run_basic_functionality_tests()
            
        elif choice == "3":
            print("\nAvailable Business Scenarios:")
            print("- customer_support")
            print("- data_analyst") 
            print("- content_creator")
            scenario = input("Enter scenario name: ").strip()
            runner.run_business_scenario_test(scenario)
            
        elif choice == "4":
            concurrent = input("Number of concurrent agents (default 3): ").strip()
            concurrent = int(concurrent) if concurrent.isdigit() else 3
            runner.run_performance_test(concurrent)
            
        elif choice == "5":
            report = runner.generate_test_report()
            print(report)
            
            save = input("\nSave report to file? (y/n): ").strip().lower()
            if save == 'y':
                filename = f"test_report_{runner.session_id}.txt"
                with open(filename, 'w') as f:
                    f.write(report)
                print(f"📝 Report saved as {filename}")
                
        elif choice == "6":
            print("\n🔄 Running Complete Test Suite...")
            runner.run_basic_functionality_tests()
            print()
            runner.run_business_scenario_test("customer_support")
            print()
            runner.run_performance_test(3)
            print()
            print("✅ All tests completed!")
            
        elif choice == "7":
            print("👋 Exiting test runner. Happy testing!")
            break
            
        else:
            print("❌ Invalid option. Please select 1-7.")
        
        print("\n" + "=" * 50 + "\n")

if __name__ == "__main__":
    main()
