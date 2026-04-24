'use client'

import { Brain, Cpu, Network, Zap, Code, Activity, Shield, Layers, GitBranch, Database } from 'lucide-react'

export default function Features() {
  const features = [
    {
      icon: Brain,
      title: 'Meta-Agent Director',
      description: 'AI that designs and manages other AI agents autonomously',
      color: 'blue',
      details: ['Process Discovery', 'Agent Architecture Design', 'Performance Optimization', 'Evolution Control']
    },
    {
      icon: Network,
      title: 'MCP Ecosystem Hub',
      description: 'Seamless communication backbone for thousands of agents',
      color: 'purple',
      details: ['Dynamic Protocol Generation', 'Service Discovery', 'Inter-Agent Communication', 'Security Layer']
    },
    {
      icon: Code,
      title: 'Agent Factory',
      description: 'Automated manufacturing facility for custom AI agents',
      color: 'green',
      details: ['Template Library (10,000+)', 'Custom Code Generation', 'Testing & Validation', 'Deployment Pipeline']
    },
    {
      icon: Zap,
      title: 'Cognitive Mesh',
      description: 'Collective intelligence enabling emergent behavior',
      color: 'orange',
      details: ['Agent-to-Agent Learning', 'Pattern Recognition', 'Predictive Analytics', 'Emergent Solutions']
    },
    {
      icon: Shield,
      title: 'Zero Trust Security',
      description: 'Enterprise-grade security with compliance automation',
      color: 'red',
      details: ['End-to-End Encryption', 'Multi-Factor Authentication', 'Audit Logging', 'Threat Detection']
    },
    {
      icon: Activity,
      title: 'Real-Time Analytics',
      description: 'Comprehensive monitoring and performance insights',
      color: 'cyan',
      details: ['Live Agent Monitoring', 'Performance Metrics', 'System Health', 'Usage Analytics']
    }
  ]

  const getColorClasses = (color: string) => {
    const colors = {
      blue: 'bg-blue-50 border-blue-200',
      purple: 'bg-purple-50 border-purple-200',
      green: 'bg-green-50 border-green-200',
      orange: 'bg-orange-50 border-orange-200',
      red: 'bg-red-50 border-red-200',
      cyan: 'bg-cyan-50 border-cyan-200'
    }
    return colors[color as keyof typeof colors] || colors.blue
  }

  const getIconColor = (color: string) => {
    const colors = {
      blue: 'text-blue-600',
      purple: 'text-purple-600',
      green: 'text-green-600',
      orange: 'text-orange-600',
      red: 'text-red-600',
      cyan: 'text-cyan-600'
    }
    return colors[color as keyof typeof colors] || colors.blue
  }

  const getIconBg = (color: string) => {
    const colors = {
      blue: 'bg-blue-100',
      purple: 'bg-purple-100',
      green: 'bg-green-100',
      orange: 'bg-orange-100',
      red: 'bg-red-100',
      cyan: 'bg-cyan-100'
    }
    return colors[color as keyof typeof colors] || colors.blue
  }

  return (
    <section id="features" className="section-padding bg-gray-50">
      <div className="container-padding">
        <div className="text-center mb-16">
          <h2 className="pro-heading-xl text-gray-900 mb-6">
            Enterprise-Grade
            <span className="block text-blue-600">AI Infrastructure</span>
          </h2>
          <p className="text-xl pro-text max-w-3xl mx-auto">
            Experience the future of enterprise AI with self-evolving agents that build and manage other agents
          </p>
        </div>

        <div className="responsive-grid mb-16">
          {features.map((feature) => (
            <div
              key={feature.title}
              className={`pro-card p-8 hover:shadow-lg transition-all duration-300 ${getColorClasses(feature.color)}`}
            >
              {/* Icon */}
              <div className="mb-6">
                <div className={`w-16 h-16 rounded-lg ${getIconBg(feature.color)} flex items-center justify-center`}>
                  <feature.icon className={`w-8 h-8 ${getIconColor(feature.color)}`} />
                </div>
              </div>

              {/* Content */}
              <h3 className="pro-heading-md text-gray-900 mb-4">
                {feature.title}
              </h3>
              
              <p className="pro-text mb-6 leading-relaxed">
                {feature.description}
              </p>

              {/* Feature Details */}
              <ul className="space-y-2">
                {feature.details.map((detail) => (
                  <li
                    key={detail}
                    className="flex items-center text-sm text-gray-600"
                  >
                    <div className={`w-1.5 h-1.5 rounded-full ${getIconColor(feature.color)} mr-3`} />
                    {detail}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        {/* Stats Section */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
          {[
            { number: '10,000+', label: 'Agent Templates', icon: Database },
            { number: '99.99%', label: 'System Uptime', icon: Activity },
            { number: '∞', label: 'Scalable Agents', icon: Network },
            { number: '24/7', label: 'Self-Evolution', icon: Zap },
          ].map((stat) => (
            <div
              key={stat.label}
              className="text-center pro-card p-6 hover:shadow-md transition-shadow duration-300"
            >
              <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center mx-auto mb-4">
                <stat.icon className="w-6 h-6 text-blue-600" />
              </div>
              <div className="metric-value text-blue-600">{stat.number}</div>
              <div className="metric-label">{stat.label}</div>
            </div>
          ))}
        </div>
      </div>
    </section>
  )
}
