'use client'

import { useState } from 'react'
import Link from 'next/link'
import { ChevronRight, Play, Shield, Zap, Globe, Users } from 'lucide-react'
import AgentCreatorModal from '@/components/modals/AgentCreatorModal'

export default function Hero() {
  const [isAgentCreatorOpen, setIsAgentCreatorOpen] = useState(false)

  return (
    <section className="pro-hero section-padding pt-24">
      <div className="container-padding">
        {/* Top Banner */}
        <div className="text-center mb-8">
          <div className="inline-flex items-center px-4 py-2 rounded-full bg-blue-50 border border-blue-200 text-blue-700 text-sm font-medium">
            <span className="w-2 h-2 bg-blue-500 rounded-full mr-2"></span>
            New: Advanced AI Agent Management Platform
            <ChevronRight className="w-4 h-4 ml-1" />
          </div>
        </div>

        {/* Main Content */}
        <div className="text-center max-w-4xl mx-auto mb-12">
          <h1 className="pro-heading-xl text-gray-900 mb-6">
            Enterprise AI Agent
            <span className="block text-blue-600">Infrastructure Platform</span>
          </h1>
          
          <p className="text-xl pro-text mb-8 leading-relaxed">
            Build, deploy, and manage intelligent AI agents at scale. The enterprise-grade platform 
            for autonomous AI systems with industry-leading security, reliability, and performance.
          </p>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-12">
            <Link
              href="/create"
              className="pro-button pro-button-primary px-8 py-3 text-base"
            >
              Get Started Free
              <ChevronRight className="w-4 h-4 ml-2" />
            </Link>
            
            <Link href="/agents" className="pro-button pro-button-secondary px-8 py-3 text-base">
              <Play className="w-4 h-4 mr-2" />
              Explore Agents
            </Link>
          </div>

          {/* Trust Indicators */}
          <div className="text-center mb-12">
            <p className="text-sm text-gray-500 mb-4">Trusted by leading organizations</p>
            <div className="flex items-center justify-center space-x-8 opacity-60">
              <div className="text-gray-400 font-semibold">Enterprise Ready</div>
              <div className="text-gray-400 font-semibold">SOC 2 Compliant</div>
              <div className="text-gray-400 font-semibold">99.9% Uptime</div>
              <div className="text-gray-400 font-semibold">24/7 Support</div>
            </div>
          </div>
        </div>

        {/* Feature Grid */}
        <div className="responsive-grid max-w-6xl mx-auto mb-16">
          <div className="pro-card p-6 text-center">
            <div className="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <Shield className="w-6 h-6 text-blue-600" />
            </div>
            <h3 className="pro-heading-md text-gray-900 mb-2">Enterprise Security</h3>
            <p className="pro-text">Bank-grade security with end-to-end encryption, SSO integration, and compliance certifications.</p>
          </div>

          <div className="pro-card p-6 text-center">
            <div className="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <Zap className="w-6 h-6 text-green-600" />
            </div>
            <h3 className="pro-heading-md text-gray-900 mb-2">High Performance</h3>
            <p className="pro-text">Lightning-fast response times with auto-scaling infrastructure and intelligent load balancing.</p>
          </div>

          <div className="pro-card p-6 text-center">
            <div className="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <Globe className="w-6 h-6 text-purple-600" />
            </div>
            <h3 className="pro-heading-md text-gray-900 mb-2">Global Scale</h3>
            <p className="pro-text">Deploy worldwide with edge computing capabilities and multi-region redundancy.</p>
          </div>

          <div className="pro-card p-6 text-center">
            <div className="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center mx-auto mb-4">
              <Users className="w-6 h-6 text-orange-600" />
            </div>
            <h3 className="pro-heading-md text-gray-900 mb-2">Team Collaboration</h3>
            <p className="pro-text">Advanced role management, audit trails, and collaborative development tools.</p>
          </div>
        </div>

        {/* Stats Section */}
        <div className="bg-gray-50 rounded-lg p-8 border">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
            <div>
              <div className="metric-value">99.9%</div>
              <div className="metric-label">Uptime SLA</div>
            </div>
            <div>
              <div className="metric-value">50ms</div>
              <div className="metric-label">Average Response</div>
            </div>
            <div>
              <div className="metric-value">10M+</div>
              <div className="metric-label">API Calls/Month</div>
            </div>
            <div>
              <div className="metric-value">500+</div>
              <div className="metric-label">Enterprise Customers</div>
            </div>
          </div>
        </div>
      </div>

      {/* Agent Creator Modal */}
      <AgentCreatorModal 
        isOpen={isAgentCreatorOpen} 
        onClose={() => setIsAgentCreatorOpen(false)} 
      />
    </section>
  )
}
