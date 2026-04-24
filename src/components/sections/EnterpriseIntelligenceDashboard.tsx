'use client'

import { useState, useEffect } from 'react'
import { Activity, Users, DollarSign, TrendingUp, Building2, Zap, Shield, Clock, ChevronRight, BarChart3, PieChart, LineChart } from 'lucide-react'

interface IndustryMetrics {
  industry: string
  workforce_size: number
  positions: string[]
  estimated_cost_savings: number
  productivity_gain: number
  deployment_status: string
  success_metrics: {
    roi_percentage: number
    payback_months: number
    cost_reduction_percentage: number
  }
}

interface LiveMetrics {
  totalAIEmployees: number
  totalSavings: number
  avgProductivity: number
  systemUptime: number
  activeIndustries: number
  tasksCompleted: number
}

const mockDeployments: IndustryMetrics[] = [
  {
    industry: 'financial_services',
    workforce_size: 45,
    positions: ['Quantitative Analyst', 'Risk Manager', 'Investment Advisor', 'Compliance Officer'],
    estimated_cost_savings: 4500000,
    productivity_gain: 157.5,
    deployment_status: 'active',
    success_metrics: {
      roi_percentage: 900,
      payback_months: 1.3,
      cost_reduction_percentage: 90
    }
  },
  {
    industry: 'healthcare',
    workforce_size: 75,
    positions: ['Clinical Data Analyst', 'Medical Coder', 'Patient Coordinator', 'Pharmacist Assistant'],
    estimated_cost_savings: 6750000,
    productivity_gain: 262.5,
    deployment_status: 'active',
    success_metrics: {
      roi_percentage: 900,
      payback_months: 1.3,
      cost_reduction_percentage: 87
    }
  },
  {
    industry: 'manufacturing',
    workforce_size: 120,
    positions: ['Production Planner', 'Quality Inspector', 'Maintenance Engineer', 'Supply Chain Coordinator'],
    estimated_cost_savings: 10800000,
    productivity_gain: 420,
    deployment_status: 'active',
    success_metrics: {
      roi_percentage: 900,
      payback_months: 1.3,
      cost_reduction_percentage: 88
    }
  }
]

const industryIcons = {
  financial_services: TrendingUp,
  healthcare: Activity,
  manufacturing: Building2,
  legal_services: Shield,
  retail_ecommerce: Users,
  technology: Zap
}

const industryColors = {
  financial_services: 'blue',
  healthcare: 'green',
  manufacturing: 'orange',
  legal_services: 'purple',
  retail_ecommerce: 'pink',
  technology: 'cyan'
}

export default function EnterpriseIntelligenceDashboard() {
  const [deployments, setDeployments] = useState<IndustryMetrics[]>(mockDeployments)
  const [liveMetrics, setLiveMetrics] = useState<LiveMetrics>({
    totalAIEmployees: 0,
    totalSavings: 0,
    avgProductivity: 0,
    systemUptime: 99.97,
    activeIndustries: 0,
    tasksCompleted: 0
  })
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    // Calculate live metrics from deployments
    const totalEmployees = deployments.reduce((sum, dep) => sum + dep.workforce_size, 0)
    const totalSavings = deployments.reduce((sum, dep) => sum + dep.estimated_cost_savings, 0)
    const avgProductivity = deployments.reduce((sum, dep) => sum + dep.productivity_gain, 0) / deployments.length
    const activeIndustries = deployments.length
    
    setLiveMetrics({
      totalAIEmployees: totalEmployees,
      totalSavings: totalSavings,
      avgProductivity: avgProductivity,
      systemUptime: 99.97,
      activeIndustries: activeIndustries,
      tasksCompleted: Math.floor(totalEmployees * 24.5) // ~24.5 tasks per AI employee per day
    })

    // Simulate loading
    setTimeout(() => setIsLoading(false), 1000)

    // Simulate real-time updates
    const interval = setInterval(() => {
      setLiveMetrics(prev => ({
        ...prev,
        tasksCompleted: prev.tasksCompleted + Math.floor(Math.random() * 10) + 5,
        systemUptime: Math.min(99.99, prev.systemUptime + 0.001)
      }))
    }, 3000)

    return () => clearInterval(interval)
  }, [deployments])

  const getIndustryIcon = (industry: string) => {
    return industryIcons[industry as keyof typeof industryIcons] || Building2
  }

  const getIndustryColor = (industry: string) => {
    return industryColors[industry as keyof typeof industryColors] || 'blue'
  }

  const formatCurrency = (amount: number) => {
    if (amount >= 1000000) {
      return `$${(amount / 1000000).toFixed(1)}M`
    }
    return `$${amount.toLocaleString()}`
  }

  const formatIndustryName = (industry: string) => {
    return industry.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())
  }

  if (isLoading) {
    return (
      <section className="section-padding bg-gray-50">
        <div className="container-padding">
          <div className="flex items-center justify-center h-96">
            <div className="text-center">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
              <p className="text-gray-600">Loading Enterprise Intelligence Dashboard...</p>
            </div>
          </div>
        </div>
      </section>
    )
  }

  return (
    <section id="enterprise-dashboard" className="section-padding bg-gray-50">
      <div className="container-padding">
        {/* Header */}
        <div className="text-center mb-12">
          <h2 className="pro-heading-xl text-gray-900 mb-6">
            Enterprise Intelligence
            <span className="block text-blue-600">Live Dashboard</span>
          </h2>
          <p className="text-xl pro-text max-w-3xl mx-auto">
            Real-time monitoring of your AI workforce deployments across all industries. 
            Track performance, savings, and productivity in real-time.
          </p>
        </div>

        {/* Key Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
          <div className="pro-card p-6 bg-gradient-to-br from-blue-50 to-blue-100">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-blue-600 rounded-lg flex items-center justify-center">
                <Users className="w-6 h-6 text-white" />
              </div>
              <div className="text-right">
                <div className="text-2xl font-bold text-blue-600">{liveMetrics.totalAIEmployees.toLocaleString()}</div>
                <div className="text-sm text-blue-700">AI Employees Active</div>
              </div>
            </div>
            <div className="text-xs text-blue-600 font-medium">24/7 Operation</div>
          </div>

          <div className="pro-card p-6 bg-gradient-to-br from-green-50 to-green-100">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-green-600 rounded-lg flex items-center justify-center">
                <DollarSign className="w-6 h-6 text-white" />
              </div>
              <div className="text-right">
                <div className="text-2xl font-bold text-green-600">{formatCurrency(liveMetrics.totalSavings)}</div>
                <div className="text-sm text-green-700">Annual Savings</div>
              </div>
            </div>
            <div className="text-xs text-green-600 font-medium">vs Human Workforce</div>
          </div>

          <div className="pro-card p-6 bg-gradient-to-br from-purple-50 to-purple-100">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-purple-600 rounded-lg flex items-center justify-center">
                <TrendingUp className="w-6 h-6 text-white" />
              </div>
              <div className="text-right">
                <div className="text-2xl font-bold text-purple-600">{liveMetrics.avgProductivity.toFixed(1)}x</div>
                <div className="text-sm text-purple-700">Avg Productivity</div>
              </div>
            </div>
            <div className="text-xs text-purple-600 font-medium">vs Human Baseline</div>
          </div>

          <div className="pro-card p-6 bg-gradient-to-br from-orange-50 to-orange-100">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-orange-600 rounded-lg flex items-center justify-center">
                <Activity className="w-6 h-6 text-white" />
              </div>
              <div className="text-right">
                <div className="text-2xl font-bold text-orange-600">{liveMetrics.systemUptime.toFixed(2)}%</div>
                <div className="text-sm text-orange-700">System Uptime</div>
              </div>
            </div>
            <div className="text-xs text-orange-600 font-medium">Enterprise Grade</div>
          </div>
        </div>

        {/* Live Activity Feed */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-12">
          {/* Real-time Activity */}
          <div className="lg:col-span-1">
            <div className="pro-card p-6">
              <div className="flex items-center space-x-3 mb-6">
                <div className="w-3 h-3 bg-green-500 rounded-full animate-pulse"></div>
                <h3 className="pro-heading-md text-gray-900">Live Activity</h3>
              </div>
              
              <div className="space-y-4">
                <div className="text-center p-4 bg-gray-50 rounded-lg">
                  <div className="text-3xl font-bold text-gray-900">{liveMetrics.tasksCompleted.toLocaleString()}</div>
                  <div className="text-sm text-gray-600">Tasks Completed Today</div>
                </div>
                
                <div className="space-y-3">
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-600">Active Industries</span>
                    <span className="font-semibold">{liveMetrics.activeIndustries}</span>
                  </div>
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-600">Avg Response Time</span>
                    <span className="font-semibold text-green-600">&lt;50ms</span>
                  </div>
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-600">Error Rate</span>
                    <span className="font-semibold text-green-600">0.001%</span>
                  </div>
                  <div className="flex items-center justify-between text-sm">
                    <span className="text-gray-600">Cost per Task</span>
                    <span className="font-semibold text-blue-600">$0.02</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Industry Performance */}
          <div className="lg:col-span-2">
            <div className="pro-card p-6">
              <h3 className="pro-heading-md text-gray-900 mb-6">Industry Deployments</h3>
              
              <div className="space-y-4">
                {deployments.map((deployment) => {
                  const Icon = getIndustryIcon(deployment.industry)
                  const color = getIndustryColor(deployment.industry)
                  
                  return (
                    <div key={deployment.industry} className="p-4 border border-gray-200 rounded-lg hover:shadow-md transition-shadow">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-4">
                          <div className={`w-10 h-10 bg-${color}-100 rounded-lg flex items-center justify-center`}>
                            <Icon className={`w-5 h-5 text-${color}-600`} />
                          </div>
                          <div>
                            <h4 className="font-semibold text-gray-900">{formatIndustryName(deployment.industry)}</h4>
                            <p className="text-sm text-gray-600">{deployment.workforce_size} AI employees active</p>
                          </div>
                        </div>
                        
                        <div className="text-right">
                          <div className="font-semibold text-green-600">{formatCurrency(deployment.estimated_cost_savings)}/year</div>
                          <div className="text-sm text-gray-600">{deployment.success_metrics.roi_percentage}% ROI</div>
                        </div>
                      </div>
                      
                      <div className="mt-4 grid grid-cols-3 gap-4 text-sm">
                        <div className="text-center">
                          <div className="font-semibold text-blue-600">{deployment.productivity_gain.toFixed(1)}x</div>
                          <div className="text-gray-600">Productivity</div>
                        </div>
                        <div className="text-center">
                          <div className="font-semibold text-purple-600">{deployment.success_metrics.payback_months.toFixed(1)}mo</div>
                          <div className="text-gray-600">Payback</div>
                        </div>
                        <div className="text-center">
                          <div className="font-semibold text-green-600">{deployment.success_metrics.cost_reduction_percentage}%</div>
                          <div className="text-gray-600">Cost Reduction</div>
                        </div>
                      </div>
                    </div>
                  )
                })}
              </div>
            </div>
          </div>
        </div>

        {/* Performance Charts Placeholder */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="pro-card p-6 text-center">
            <BarChart3 className="w-12 h-12 text-blue-600 mx-auto mb-4" />
            <h4 className="font-semibold text-gray-900 mb-2">Productivity Trends</h4>
            <p className="text-sm text-gray-600">Track AI workforce productivity over time</p>
          </div>
          
          <div className="pro-card p-6 text-center">
            <PieChart className="w-12 h-12 text-green-600 mx-auto mb-4" />
            <h4 className="font-semibold text-gray-900 mb-2">Cost Breakdown</h4>
            <p className="text-sm text-gray-600">Analyze cost savings by department</p>
          </div>
          
          <div className="pro-card p-6 text-center">
            <LineChart className="w-12 h-12 text-purple-600 mx-auto mb-4" />
            <h4 className="font-semibold text-gray-900 mb-2">ROI Analysis</h4>
            <p className="text-sm text-gray-600">Monitor return on investment metrics</p>
          </div>
        </div>
      </div>
    </section>
  )
}
