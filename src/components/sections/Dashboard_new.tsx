'use client'

import { Activity, Users, Cpu, Zap, TrendingUp, Shield, Clock } from 'lucide-react'

export default function Dashboard() {
  const metrics = [
    { icon: Activity, title: 'Active Agents', value: '147', change: '+12%', color: 'blue' },
    { icon: Users, title: 'User Sessions', value: '2.3K', change: '+8%', color: 'green' },
    { icon: Cpu, title: 'Processing Power', value: '89%', change: '+5%', color: 'purple' },
    { icon: Zap, title: 'Efficiency Gain', value: '+42%', change: '+15%', color: 'orange' },
  ]

  const getColorClasses = (color: string) => {
    const colors = {
      blue: 'bg-blue-100 text-blue-600',
      green: 'bg-green-100 text-green-600',
      purple: 'bg-purple-100 text-purple-600',
      orange: 'bg-orange-100 text-orange-600'
    }
    return colors[color as keyof typeof colors] || colors.blue
  }

  return (
    <section className="section-padding bg-white">
      <div className="container-padding">
        <div className="text-center mb-16">
          <h2 className="pro-heading-xl text-gray-900 mb-6">
            Real-Time <span className="text-blue-600">Analytics Dashboard</span>
          </h2>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            Monitor and manage your AI ecosystem with comprehensive insights, 
            performance metrics, and intelligent automation analytics.
          </p>
        </div>

        {/* Main Dashboard Card */}
        <div className="pro-card p-8 mb-12">
          {/* Metrics Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            {metrics.map((metric, index) => (
              <div key={metric.title} className="bg-gray-50 rounded-lg p-6 border hover:shadow-md transition-shadow duration-300">
                <div className="flex items-center justify-between mb-4">
                  <div className={`w-12 h-12 rounded-lg ${getColorClasses(metric.color)} flex items-center justify-center`}>
                    <metric.icon className="w-6 h-6" />
                  </div>
                  <div className="text-right">
                    <div className="flex items-center text-green-600 text-sm">
                      <TrendingUp className="w-4 h-4 mr-1" />
                      {metric.change}
                    </div>
                  </div>
                </div>
                
                <div>
                  <div className="text-2xl font-bold text-gray-900 mb-1">{metric.value}</div>
                  <div className="text-sm text-gray-600">{metric.title}</div>
                </div>
              </div>
            ))}
          </div>

          {/* Dashboard Features */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div className="space-y-6">
              <h3 className="pro-heading-lg text-gray-900">Live Monitoring</h3>
              
              <div className="space-y-4">
                <div className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                  <div className="flex items-center">
                    <div className="w-3 h-3 bg-green-500 rounded-full mr-3 animate-pulse"></div>
                    <span className="text-gray-900 font-medium">System Health</span>
                  </div>
                  <span className="text-green-600 font-semibold">Optimal</span>
                </div>
                
                <div className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                  <div className="flex items-center">
                    <div className="w-3 h-3 bg-blue-500 rounded-full mr-3 animate-pulse"></div>
                    <span className="text-gray-900 font-medium">Agent Response Time</span>
                  </div>
                  <span className="text-blue-600 font-semibold">47ms</span>
                </div>
                
                <div className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                  <div className="flex items-center">
                    <div className="w-3 h-3 bg-purple-500 rounded-full mr-3 animate-pulse"></div>
                    <span className="text-gray-900 font-medium">Memory Usage</span>
                  </div>
                  <span className="text-purple-600 font-semibold">78%</span>
                </div>
              </div>
            </div>

            <div className="space-y-6">
              <h3 className="pro-heading-lg text-gray-900">Key Features</h3>
              
              <div className="space-y-4">
                <div className="flex items-start space-x-4">
                  <div className="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center flex-shrink-0">
                    <Shield className="w-4 h-4 text-blue-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-1">Security Monitoring</h4>
                    <p className="text-gray-600 text-sm">Real-time threat detection and automated security responses</p>
                  </div>
                </div>
                
                <div className="flex items-start space-x-4">
                  <div className="w-8 h-8 bg-green-100 rounded-lg flex items-center justify-center flex-shrink-0">
                    <TrendingUp className="w-4 h-4 text-green-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-1">Performance Analytics</h4>
                    <p className="text-gray-600 text-sm">Comprehensive metrics and optimization recommendations</p>
                  </div>
                </div>
                
                <div className="flex items-start space-x-4">
                  <div className="w-8 h-8 bg-purple-100 rounded-lg flex items-center justify-center flex-shrink-0">
                    <Clock className="w-4 h-4 text-purple-600" />
                  </div>
                  <div>
                    <h4 className="font-semibold text-gray-900 mb-1">Historical Data</h4>
                    <p className="text-gray-600 text-sm">Track trends and patterns across time periods</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Additional Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="text-center p-6 border rounded-lg">
            <div className="text-3xl font-bold text-blue-600 mb-2">99.9%</div>
            <div className="text-gray-600">Uptime SLA</div>
          </div>
          
          <div className="text-center p-6 border rounded-lg">
            <div className="text-3xl font-bold text-green-600 mb-2">50ms</div>
            <div className="text-gray-600">Average Response</div>
          </div>
          
          <div className="text-center p-6 border rounded-lg">
            <div className="text-3xl font-bold text-purple-600 mb-2">24/7</div>
            <div className="text-gray-600">AI Monitoring</div>
          </div>
        </div>
      </div>
    </section>
  )
}
