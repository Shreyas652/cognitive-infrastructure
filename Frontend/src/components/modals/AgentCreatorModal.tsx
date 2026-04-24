'use client'

import { useState } from 'react'
import { X, Brain, Loader2, CheckCircle, AlertCircle } from 'lucide-react'
import { cognitiveAPI, CreateAgentRequest } from '@/lib/api'

interface AgentCreatorModalProps {
  isOpen: boolean
  onClose: () => void
}

export default function AgentCreatorModal({ isOpen, onClose }: AgentCreatorModalProps) {
  const [formData, setFormData] = useState<CreateAgentRequest>({
    name: '',
    description: '',
    requirements: [],
    constraints: [],
    priority: 5,
    complexity: 'moderate'
  })
  
  const [currentRequirement, setCurrentRequirement] = useState('')
  const [currentConstraint, setCurrentConstraint] = useState('')
  const [isCreating, setIsCreating] = useState(false)
  const [result, setResult] = useState<{ success: boolean; message: string; agent?: any } | null>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!formData.name || !formData.description) {
      setResult({
        success: false,
        message: 'Please fill in agent name and description'
      })
      return
    }

    setIsCreating(true)
    setResult(null)

    try {
      console.log('🚀 Attempting to create agent:', formData)
      const response = await cognitiveAPI.createAgent(formData)
      console.log('📡 API Response:', response)
      
      if (response.success) {
        console.log('✅ Agent created successfully:', response.agent)
        setResult({
          success: true,
          message: `🎉 Agent "${formData.name}" created successfully!`,
          agent: response.agent
        })
        
        // Reset form after successful creation
        setTimeout(() => {
          setFormData({
            name: '',
            description: '',
            requirements: [],
            constraints: [],
            priority: 5,
            complexity: 'moderate'
          })
          setResult(null)
        }, 3000)
      } else {
        console.error('❌ Agent creation failed:', response.error)
        setResult({
          success: false,
          message: response.error || 'Failed to create agent'
        })
      }
    } catch (error) {
      console.error('🔥 Network error during agent creation:', error)
      setResult({
        success: false,
        message: 'Network error - please check if backend is running'
      })
    } finally {
      setIsCreating(false)
    }
  }

  const addRequirement = () => {
    if (currentRequirement.trim()) {
      setFormData(prev => ({
        ...prev,
        requirements: [...prev.requirements!, currentRequirement.trim()]
      }))
      setCurrentRequirement('')
    }
  }

  const removeRequirement = (index: number) => {
    setFormData(prev => ({
      ...prev,
      requirements: prev.requirements!.filter((_, i) => i !== index)
    }))
  }

  const addConstraint = () => {
    if (currentConstraint.trim()) {
      setFormData(prev => ({
        ...prev,
        constraints: [...prev.constraints!, currentConstraint.trim()]
      }))
      setCurrentConstraint('')
    }
  }

  const removeConstraint = (index: number) => {
    setFormData(prev => ({
      ...prev,
      constraints: prev.constraints!.filter((_, i) => i !== index)
    }))
  }

  if (!isOpen) return null

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center">
      {/* Backdrop */}
      <div
        className="absolute inset-0 bg-black/50 backdrop-blur-sm"
        onClick={onClose}
      />
      
      {/* Modal */}
      <div className="relative w-full max-w-2xl mx-4 max-h-[90vh] overflow-y-auto bg-white rounded-lg shadow-xl border border-gray-200">
        <div className="p-6">
          {/* Header */}
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center space-x-3">
              <div className="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center">
                <Brain className="w-5 h-5 text-blue-600" />
              </div>
              <h2 className="pro-heading-md text-gray-900">Create AI Agent</h2>
            </div>
            <button
              onClick={onClose}
              className="p-2 rounded-lg text-gray-400 hover:text-gray-600 hover:bg-gray-100 transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
          </div>

          {/* Result Message */}
          {result && (
            <div
              className={`mb-6 p-4 rounded-lg border ${
                result.success 
                  ? 'bg-green-50 border-green-200 text-green-800' 
                  : 'bg-red-50 border-red-200 text-red-800'
              }`}
            >
              <div className="flex items-center space-x-2">
                {result.success ? (
                  <CheckCircle className="w-5 h-5" />
                ) : (
                  <AlertCircle className="w-5 h-5" />
                )}
                <span>{result.message}</span>
              </div>
              {result.success && result.agent && (
                <div className="mt-2 text-sm opacity-80">
                  Agent ID: {result.agent.agent_id}
                </div>
              )}
            </div>
          )}

          {/* Form */}
          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Agent Name */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Agent Name *
              </label>
              <input
                type="text"
                value={formData.name}
                onChange={(e) => setFormData(prev => ({ ...prev, name: e.target.value }))}
                placeholder="e.g., Data Analyst Assistant"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg text-gray-900 placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                disabled={isCreating}
              />
            </div>

            {/* Description */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Description *
              </label>
              <textarea
                value={formData.description}
                onChange={(e) => setFormData(prev => ({ ...prev, description: e.target.value }))}
                placeholder="Describe what this agent should do..."
                rows={4}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg text-gray-900 placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors resize-none"
                disabled={isCreating}
              />
            </div>

            {/* Requirements */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Requirements
              </label>
              <div className="flex space-x-2 mb-2">
                <input
                  type="text"
                  value={currentRequirement}
                  onChange={(e) => setCurrentRequirement(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && (e.preventDefault(), addRequirement())}
                  placeholder="Add a requirement..."
                  className="flex-1 px-4 py-2 border border-gray-300 rounded-lg text-gray-900 placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  disabled={isCreating}
                />
                <button
                  type="button"
                  onClick={addRequirement}
                  className="px-4 py-2 bg-blue-100 text-blue-700 rounded-lg hover:bg-blue-200 transition-colors"
                  disabled={isCreating}
                >
                  Add
                </button>
              </div>
              <div className="flex flex-wrap gap-2">
                {formData.requirements?.map((req, index) => (
                  <span
                    key={index}
                    className="px-3 py-1 bg-blue-100 text-blue-700 rounded-full text-sm flex items-center space-x-1"
                  >
                    <span>{req}</span>
                    <button
                      type="button"
                      onClick={() => removeRequirement(index)}
                      className="hover:text-blue-600"
                      disabled={isCreating}
                    >
                      <X className="w-3 h-3" />
                    </button>
                  </span>
                ))}
              </div>
            </div>

            {/* Constraints */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Constraints
              </label>
              <div className="flex space-x-2 mb-2">
                <input
                  type="text"
                  value={currentConstraint}
                  onChange={(e) => setCurrentConstraint(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && (e.preventDefault(), addConstraint())}
                  placeholder="Add a constraint..."
                  className="flex-1 px-4 py-2 border border-gray-300 rounded-lg text-gray-900 placeholder-gray-500 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  disabled={isCreating}
                />
                <button
                  type="button"
                  onClick={addConstraint}
                  className="px-4 py-2 bg-orange-100 text-orange-700 rounded-lg hover:bg-orange-200 transition-colors"
                  disabled={isCreating}
                >
                  Add
                </button>
              </div>
              <div className="flex flex-wrap gap-2">
                {formData.constraints?.map((constraint, index) => (
                  <span
                    key={index}
                    className="px-3 py-1 bg-orange-100 text-orange-700 rounded-full text-sm flex items-center space-x-1"
                  >
                    <span>{constraint}</span>
                    <button
                      type="button"
                      onClick={() => removeConstraint(index)}
                      className="hover:text-orange-600"
                      disabled={isCreating}
                    >
                      <X className="w-3 h-3" />
                    </button>
                  </span>
                ))}
              </div>
            </div>

            {/* Priority and Complexity */}
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Priority (1-10)
                </label>
                <input
                  type="number"
                  min="1"
                  max="10"
                  value={formData.priority || 5}
                  onChange={(e) => setFormData(prev => ({ ...prev, priority: parseInt(e.target.value) || 5 }))}
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  disabled={isCreating}
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Complexity
                </label>
                <select
                  value={formData.complexity}
                  onChange={(e) => setFormData(prev => ({ ...prev, complexity: e.target.value as any }))}
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
                  disabled={isCreating}
                >
                  <option value="simple">Simple</option>
                  <option value="moderate">Moderate</option>
                  <option value="complex">Complex</option>
                  <option value="revolutionary">Revolutionary</option>
                </select>
              </div>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={isCreating || !formData.name || !formData.description}
              className="w-full pro-button pro-button-primary py-4 text-lg flex items-center justify-center space-x-2 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {isCreating ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  <span>Creating Agent...</span>
                </>
              ) : (
                <>
                  <Brain className="w-5 h-5" />
                  <span>Create Agent</span>
                </>
              )}
            </button>
          </form>
        </div>
      </div>
    </div>
  )
}
