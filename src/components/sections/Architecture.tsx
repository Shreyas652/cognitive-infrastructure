'use client'

import { Brain, Network, Code, Zap, ArrowRight, CheckCircle } from 'lucide-react'

export default function Architecture() {
  const architectureFlow = [
    {
      id: 1,
      title: 'Business Process Analysis',
      description: 'AI analyzes your workflows and identifies optimization opportunities',
      icon: Brain,
      color: 'blue',
      benefits: ['Automated Discovery', 'Process Mapping', 'Optimization Insights']
    },
    {
      id: 2,
      title: 'Agent Design & Creation',
      description: 'System designs and generates custom agents for specific tasks',
      icon: Code,
      color: 'purple', 
      benefits: ['Template Generation', 'Custom Logic', 'Quality Assurance']
    },
    {
      id: 3,
      title: 'Deployment & Integration',
      description: 'Agents are deployed and integrated into your existing systems',
      icon: Network,
      color: 'green',
      benefits: ['Zero Downtime', 'System Integration', 'Monitoring Setup']
    },
    {
      id: 4,
      title: 'Continuous Evolution',
      description: 'Agents learn and improve autonomously, spawning new agents as needed',
      icon: Zap,
      color: 'orange',
      benefits: ['Self-Learning', 'Performance Optimization', 'Autonomous Scaling']
    }
  ]

  const getColorClasses = (color: string) => {
    const colors = {
      blue: 'bg-blue-100 text-blue-600 border-blue-200',
      purple: 'bg-purple-100 text-purple-600 border-purple-200',
      green: 'bg-green-100 text-green-600 border-green-200',
      orange: 'bg-orange-100 text-orange-600 border-orange-200'
    }
    return colors[color as keyof typeof colors] || colors.blue
  }

  return (
    <section className="section-padding bg-gray-50">
      <div className="container-padding">
        <div className="text-center mb-16">
          <h2 className="pro-heading-xl text-gray-900 mb-6">
            How Our <span className="text-blue-600">AI Infrastructure</span> Works
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            From analysis to deployment, our platform automates the entire AI agent lifecycle
            with enterprise-grade reliability and security.
          </p>
        </div>

        {/* Architecture Flow */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-16">
          {architectureFlow.map((step, index) => (
            <div key={step.id} className="relative">
              {/* Connection Arrow - Desktop */}
              {index < architectureFlow.length - 1 && (
                <div className="hidden lg:block absolute top-1/3 -right-4 z-10">
                  <ArrowRight className="w-6 h-6 text-blue-400" />
                </div>
              )}

              {/* Step Card */}
              <div className="pro-card p-6 h-full hover:shadow-lg transition-all duration-300">
                {/* Step Number */}
                <div className="flex items-center mb-4">
                  <div className="w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center text-sm font-bold mr-3">
                    {step.id}
                  </div>
                  <div className={`w-12 h-12 rounded-lg ${getColorClasses(step.color)} flex items-center justify-center`}>
                    <step.icon className="w-6 h-6" />
                  </div>
                </div>

                {/* Content */}
                <h3 className="pro-heading-sm text-gray-900 mb-3">
                  {step.title}
                </h3>
                
                <p className="text-gray-600 mb-4 text-sm leading-relaxed">
                  {step.description}
                </p>

                {/* Benefits */}
                <ul className="space-y-2">
                  {step.benefits.map((benefit) => (
                    <li key={benefit} className="flex items-center text-sm text-gray-600">
                      <CheckCircle className="w-4 h-4 text-green-500 mr-2 flex-shrink-0" />
                      {benefit}
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          ))}
        </div>

        {/* Key Benefits */}
        <div className="bg-white rounded-lg border p-8">
          <h3 className="pro-heading-lg text-gray-900 text-center mb-8">
            Why Choose Our Architecture
          </h3>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="w-16 h-16 bg-blue-100 rounded-lg flex items-center justify-center mx-auto mb-4">
                <Brain className="w-8 h-8 text-blue-600" />
              </div>
              <h4 className="pro-heading-md text-gray-900 mb-2">Self-Healing</h4>
              <p className="text-gray-600">Automatically detects and resolves issues without human intervention</p>
            </div>
            
            <div className="text-center">
              <div className="w-16 h-16 bg-green-100 rounded-lg flex items-center justify-center mx-auto mb-4">
                <Network className="w-8 h-8 text-green-600" />
              </div>
              <h4 className="pro-heading-md text-gray-900 mb-2">Scalable</h4>
              <p className="text-gray-600">Grows with your business from startup to enterprise scale</p>
            </div>
            
            <div className="text-center">
              <div className="w-16 h-16 bg-purple-100 rounded-lg flex items-center justify-center mx-auto mb-4">
                <Zap className="w-8 h-8 text-purple-600" />
              </div>
              <h4 className="pro-heading-md text-gray-900 mb-2">High Performance</h4>
              <p className="text-gray-600">Optimized for speed with sub-50ms response times</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}
