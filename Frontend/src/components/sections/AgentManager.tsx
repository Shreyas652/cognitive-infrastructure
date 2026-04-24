'use client'

import { useState, useEffect } from 'react'
import { Bot, MessageCircle, Play, Trash2, Edit, Activity, Clock, Star, X } from 'lucide-react'
import { cognitiveAPI } from '@/lib/api'

interface Agent {
  id: string
  name: string
  description: string
  status: string
  capabilities: string[]
  created_at: string
  performance_score: number
  tasks_completed: number
  last_active: string
}

interface ChatMessage {
  role: 'user' | 'agent'
  content: string
  timestamp: string
}

export default function AgentManager() {
  const [agents, setAgents] = useState<Agent[]>([])
  const [selectedAgent, setSelectedAgent] = useState<Agent | null>(null)
  const [chatMessages, setChatMessages] = useState<ChatMessage[]>([])
  const [newMessage, setNewMessage] = useState('')
  const [isLoading, setIsLoading] = useState(true)
  const [isChatting, setIsChatting] = useState(false)
  const [showChat, setShowChat] = useState(false)

  // Load agents on component mount
  useEffect(() => {
    loadAgents()
  }, [])

  const loadAgents = async () => {
    console.log('🔄 Loading agents...')
    setIsLoading(true)
    try {
      const response = await cognitiveAPI.getAgents()
      console.log('📡 Agent Manager Response:', response)
      if (response.success && response.agents) {
        console.log('✅ Setting agents:', response.agents)
        setAgents(response.agents)
      } else {
        console.log('❌ No agents found or error:', response)
      }
    } catch (error) {
      console.error('💥 Failed to load agents:', error)
    } finally {
      setIsLoading(false)
    }
  }

  const handleChatWithAgent = async (agent: Agent) => {
    console.log('🗨️ Opening chat with agent:', agent.name)
    setSelectedAgent(agent)
    setShowChat(true)
    setNewMessage('') // Clear any previous message
    setChatMessages([
      {
        role: 'agent',
        content: `Hello! I'm ${agent.name}. ${agent.description} How can I help you today?`,
        timestamp: new Date().toISOString()
      }
    ])
  }

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    console.log('📝 Input value changing to:', e.target.value)
    setNewMessage(e.target.value)
  }

  const handleInputFocus = () => {
    console.log('🎯 Input focused')
  }

  const handleInputBlur = () => {
    console.log('😴 Input blurred')
  }

  const sendMessage = async () => {
    if (!newMessage.trim() || !selectedAgent || isChatting) return

    const userMessage: ChatMessage = {
      role: 'user',
      content: newMessage,
      timestamp: new Date().toISOString()
    }

    setChatMessages(prev => [...prev, userMessage])
    setNewMessage('')
    setIsChatting(true)

    try {
      const response = await fetch(`http://localhost:8000/api/agents/${selectedAgent.id}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: newMessage
        }),
      })

      const data = await response.json()

      if (data.success) {
        const agentMessage: ChatMessage = {
          role: 'agent',
          content: data.response,
          timestamp: new Date().toISOString()
        }
        setChatMessages(prev => [...prev, agentMessage])
      } else {
        const errorMessage: ChatMessage = {
          role: 'agent',
          content: `Sorry, I encountered an error: ${data.error || 'Unknown error'}`,
          timestamp: new Date().toISOString()
        }
        setChatMessages(prev => [...prev, errorMessage])
      }
    } catch (error) {
      const errorMessage: ChatMessage = {
        role: 'agent',
        content: `Sorry, I'm having trouble connecting. Please make sure the backend is running.`,
        timestamp: new Date().toISOString()
      }
      setChatMessages(prev => [...prev, errorMessage])
    } finally {
      setIsChatting(false)
    }
  }

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  }

  if (isLoading) {
    return (
      <section className="section-padding bg-gray-50">
        <div className="container-padding">
          <div className="text-center">
            <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600 mx-auto"></div>
            <p className="mt-4 text-lg text-gray-600">Loading your AI agents...</p>
          </div>
        </div>
      </section>
    )
  }

  return (
    <section className="section-padding bg-gray-50">
      <div className="container-padding">
        <div className="text-center mb-16">
          <h2 className="pro-heading-xl text-gray-900 mb-6">
            Agent
            <span className="block text-blue-600">Management</span>
          </h2>
          <p className="text-xl pro-text max-w-3xl mx-auto">
            Interact with your created AI agents and monitor their performance
          </p>
        </div>

        {agents.length === 0 ? (
          <div className="text-center pro-card p-12 max-w-2xl mx-auto">
            <Bot className="w-24 h-24 text-gray-400 mx-auto mb-6" />
            <h3 className="pro-heading-md text-gray-900 mb-4">No Agents Created Yet</h3>
            <p className="pro-text mb-6">
              Create your first AI agent to get started with the Cognitive Infrastructure.
            </p>
            <div className="flex justify-center space-x-4">
              <button 
                onClick={loadAgents}
                className="pro-button pro-button-secondary"
              >
                🔄 Refresh Agents
              </button>
              <button className="pro-button pro-button-primary">
                Create Your First Agent
              </button>
            </div>
          </div>
        ) : (
          <div className="responsive-grid">
            {agents.map((agent) => (
              <div
                key={agent.id}
                className="pro-card p-6 hover:shadow-lg transition-all duration-300"
              >
                <div className="flex items-center justify-between mb-4">
                  <div className="flex items-center space-x-3">
                    <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                      <Bot className="w-6 h-6 text-blue-600" />
                    </div>
                    <div>
                      <h3 className="pro-heading-sm text-gray-900 truncate">
                        {agent.name.replace(/"/g, '')}
                      </h3>
                      <span className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium ${
                        agent.status === 'active' 
                          ? 'bg-green-100 text-green-700' 
                          : 'bg-yellow-100 text-yellow-700'
                      }`}>
                        <Activity className="w-3 h-3 mr-1" />
                        {agent.status}
                      </span>
                    </div>
                  </div>
                </div>

                <p className="pro-text text-sm mb-4 line-clamp-3">
                  {agent.description.replace(/"/g, '')}
                </p>

                <div className="grid grid-cols-2 gap-4 mb-4">
                  <div className="text-center">
                    <div className="flex items-center justify-center space-x-1">
                      <Star className="w-4 h-4 text-yellow-500" />
                      <span className="text-gray-900 font-semibold">
                        {agent.performance_score.toFixed(2)}
                      </span>
                    </div>
                    <p className="text-xs text-gray-500">Performance</p>
                  </div>
                  <div className="text-center">
                    <div className="flex items-center justify-center space-x-1">
                      <Play className="w-4 h-4 text-blue-500" />
                      <span className="text-gray-900 font-semibold">
                        {agent.tasks_completed}
                      </span>
                    </div>
                    <p className="text-xs text-gray-500">Tasks Done</p>
                  </div>
                </div>

                <div className="flex items-center justify-center space-x-1 mb-4">
                  <Clock className="w-4 h-4 text-gray-400" />
                  <span className="text-xs text-gray-500">
                    Created {formatDate(agent.created_at)}
                  </span>
                </div>

                <div className="flex space-x-2">
                  <button
                    onClick={() => handleChatWithAgent(agent)}
                    className="flex-1 pro-button pro-button-primary text-sm flex items-center justify-center space-x-2"
                  >
                    <MessageCircle className="w-4 h-4" />
                    <span>Chat</span>
                  </button>
                  <button className="pro-button pro-button-secondary text-sm flex items-center justify-center p-2">
                    <Edit className="w-4 h-4" />
                  </button>
                  <button className="bg-red-50 hover:bg-red-100 text-red-600 px-3 py-2 rounded-lg border border-red-200 text-sm flex items-center justify-center transition-colors">
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}

        {/* Chat Modal */}
        {showChat && selectedAgent && (
          <div className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
            <div className="bg-white rounded-lg border border-gray-200 w-full max-w-2xl max-h-[80vh] flex flex-col shadow-xl">
              {/* Chat Header */}
              <div className="p-6 border-b border-gray-200 flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <div className="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
                    <Bot className="w-5 h-5 text-blue-600" />
                  </div>
                  <div>
                    <h3 className="pro-heading-sm text-gray-900">
                      {selectedAgent.name.replace(/"/g, '')}
                    </h3>
                    <p className="text-sm text-gray-500">AI Assistant</p>
                  </div>
                </div>
                <button
                  onClick={() => setShowChat(false)}
                  className="text-gray-400 hover:text-gray-600 transition-colors p-2"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>

              {/* Chat Messages */}
              <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-gray-50">
                {chatMessages.map((message, index) => (
                  <div
                    key={index}
                    className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
                  >
                    <div
                      className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                        message.role === 'user'
                          ? 'bg-blue-600 text-white'
                          : 'bg-white text-gray-900 border border-gray-200'
                      }`}
                    >
                      <p className="text-sm">{message.content}</p>
                      <p className="text-xs opacity-70 mt-1">
                        {formatDate(message.timestamp)}
                      </p>
                    </div>
                  </div>
                ))}
                {isChatting && (
                  <div className="flex justify-start">
                    <div className="bg-white text-gray-900 border border-gray-200 px-4 py-2 rounded-lg">
                      <div className="flex space-x-1">
                        <div className="w-2 h-2 bg-blue-600 rounded-full animate-bounce"></div>
                        <div className="w-2 h-2 bg-blue-600 rounded-full animate-bounce" style={{animationDelay: '0.1s'}}></div>
                        <div className="w-2 h-2 bg-blue-600 rounded-full animate-bounce" style={{animationDelay: '0.2s'}}></div>
                      </div>
                    </div>
                  </div>
                )}
              </div>

              {/* Chat Input */}
              <div className="p-6 border-t border-gray-200 bg-white">
                <div className="flex space-x-3">
                  <input
                    type="text"
                    value={newMessage}
                    onChange={handleInputChange}
                    onFocus={handleInputFocus}
                    onBlur={handleInputBlur}
                    onKeyDown={(e) => {
                      console.log('⌨️ Key pressed:', e.key)
                      if (e.key === 'Enter' && !e.shiftKey) {
                        e.preventDefault()
                        console.log('📤 Sending message via Enter key')
                        sendMessage()
                      }
                    }}
                    placeholder="Type your message..."
                    className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all"
                    disabled={isChatting}
                    autoComplete="off"
                    autoFocus
                  />
                  <button
                    onClick={sendMessage}
                    disabled={!newMessage.trim() || isChatting}
                    className="pro-button pro-button-primary px-6 py-2 disabled:opacity-50 disabled:cursor-not-allowed flex items-center space-x-2"
                  >
                    {isChatting ? (
                      <>
                        <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"></div>
                        <span>Sending...</span>
                      </>
                    ) : (
                      <span>Send</span>
                    )}
                  </button>
                </div>
                <div className="mt-2 text-xs text-gray-500">
                  Press Enter to send • Shift+Enter for new line
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  )
}
