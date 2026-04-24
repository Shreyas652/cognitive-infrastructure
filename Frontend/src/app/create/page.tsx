'use client'

import { useState } from 'react'
import AgentCreatorModal from '@/components/modals/AgentCreatorModal'
import Navigation from '@/components/layout/Navigation'
import Footer from '@/components/sections/Footer'
import { Bot, Zap, Shield, Users, ArrowRight, Plus } from 'lucide-react'

export default function CreateAgentPage() {
  const [isModalOpen, setIsModalOpen] = useState(false)

  return (
    <main className="min-h-screen bg-white">
      <Navigation />
      <div className="pt-16">
        <section className="section-padding">
          <div className="container-padding">
            {/* Header */}
            <div className="text-center mb-16">
              <h1 className="pro-heading-xl text-gray-900 mb-6">
                Create Your
                <span className="block text-blue-600">AI Agent</span>
              </h1>
              <p className="text-xl pro-text max-w-3xl mx-auto mb-8">
                Build custom AI agents tailored to your specific needs. Choose from our templates or create from scratch.
              </p>
              <button
                onClick={() => setIsModalOpen(true)}
                className="pro-button pro-button-primary text-lg px-8 py-4 inline-flex items-center space-x-2"
              >
                <Plus className="w-5 h-5" />
                <span>Create New Agent</span>
              </button>
            </div>

            {/* Agent Templates */}
            <div className="mb-16">
              <h2 className="pro-heading-lg text-gray-900 mb-8 text-center">Popular Agent Templates</h2>
              <div className="responsive-grid">
                {[
                  {
                    name: "Content Creator",
                    description: "Generates viral blog posts, social media content, and SEO-optimized articles",
                    icon: Bot,
                    color: "blue",
                    features: ["SEO Optimization", "Content Planning", "Viral Analysis", "Multi-platform"]
                  },
                  {
                    name: "Data Analyst",
                    description: "Analyzes datasets, creates reports, and provides actionable business insights",
                    icon: Zap,
                    color: "green",
                    features: ["Data Mining", "Report Generation", "Trend Analysis", "Predictions"]
                  },
                  {
                    name: "Customer Support",
                    description: "Handles customer inquiries, resolves issues, and escalates complex problems",
                    icon: Users,
                    color: "purple",
                    features: ["24/7 Availability", "Multi-language", "Issue Resolution", "Knowledge Base"]
                  },
                  {
                    name: "Security Monitor",
                    description: "Monitors systems for threats, analyzes security logs, and responds to incidents",
                    icon: Shield,
                    color: "red",
                    features: ["Threat Detection", "Log Analysis", "Incident Response", "Compliance"]
                  }
                ].map((template) => (
                  <div key={template.name} className="pro-card p-6 hover:shadow-lg transition-all duration-300">
                    <div className={`w-12 h-12 rounded-lg flex items-center justify-center mb-4 ${
                      template.color === 'blue' ? 'bg-blue-100' :
                      template.color === 'green' ? 'bg-green-100' :
                      template.color === 'purple' ? 'bg-purple-100' : 'bg-red-100'
                    }`}>
                      <template.icon className={`w-6 h-6 ${
                        template.color === 'blue' ? 'text-blue-600' :
                        template.color === 'green' ? 'text-green-600' :
                        template.color === 'purple' ? 'text-purple-600' : 'text-red-600'
                      }`} />
                    </div>
                    
                    <h3 className="pro-heading-md text-gray-900 mb-3">{template.name}</h3>
                    <p className="pro-text mb-4">{template.description}</p>
                    
                    <div className="mb-6">
                      <h4 className="text-sm font-medium text-gray-700 mb-2">Key Features:</h4>
                      <ul className="space-y-1">
                        {template.features.map((feature) => (
                          <li key={feature} className="text-sm text-gray-600 flex items-center">
                            <span className="w-1 h-1 bg-gray-400 rounded-full mr-2"></span>
                            {feature}
                          </li>
                        ))}
                      </ul>
                    </div>
                    
                    <button
                      onClick={() => setIsModalOpen(true)}
                      className="w-full pro-button pro-button-secondary flex items-center justify-center space-x-2"
                    >
                      <span>Use Template</span>
                      <ArrowRight className="w-4 h-4" />
                    </button>
                  </div>
                ))}
              </div>
            </div>

            {/* Benefits */}
            <div className="bg-gray-50 rounded-lg p-8">
              <h2 className="pro-heading-lg text-gray-900 mb-8 text-center">Why Create Custom Agents?</h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                {[
                  {
                    title: "Tailored Solutions",
                    description: "Agents designed specifically for your business processes and requirements"
                  },
                  {
                    title: "Scalable Performance",
                    description: "Start small and scale up as your business grows with intelligent automation"
                  },
                  {
                    title: "Continuous Learning",
                    description: "Agents that improve over time and adapt to changing business needs"
                  }
                ].map((benefit) => (
                  <div key={benefit.title} className="text-center">
                    <h3 className="pro-heading-sm text-gray-900 mb-3">{benefit.title}</h3>
                    <p className="pro-text">{benefit.description}</p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </section>
      </div>
      <Footer />
      
      <AgentCreatorModal 
        isOpen={isModalOpen} 
        onClose={() => setIsModalOpen(false)} 
      />
    </main>
  )
}
