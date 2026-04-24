'use client'

import { useState } from 'react'
import { Building2, Users, TrendingUp, DollarSign, Clock, CheckCircle2, ArrowRight, Briefcase, Stethoscope, Settings, Scale, ShoppingCart, Monitor } from 'lucide-react'

const industries = [
  {
    id: 'financial_services',
    name: 'Financial Services',
    icon: TrendingUp,
    description: 'Investment banks, insurance, fintech companies',
    color: 'blue',
    positions: ['Quantitative Analyst', 'Risk Manager', 'Investment Advisor', 'Compliance Officer'],
    tools: ['Bloomberg API', 'Trading Platforms', 'Risk Models', 'CRM Systems'],
    savings: '85-95%',
    workforce: '50-500 AI employees',
    roi: '900%',
    payback: '1.3 months'
  },
  {
    id: 'healthcare',
    name: 'Healthcare',
    icon: Stethoscope,
    description: 'Hospitals, clinics, medical research institutions',
    color: 'green',
    positions: ['Clinical Data Analyst', 'Medical Coder', 'Patient Coordinator', 'Pharmacist Assistant'],
    tools: ['Epic EHR', 'Medical Databases', 'ICD-10', 'Billing Systems'],
    savings: '80-90%',
    workforce: '30-300 AI employees',
    roi: '900%',
    payback: '1.3 months'
  },
  {
    id: 'manufacturing',
    name: 'Manufacturing',
    icon: Settings,
    description: 'Production facilities, quality control, supply chain',
    color: 'orange',
    positions: ['Production Planner', 'Quality Inspector', 'Maintenance Engineer', 'Supply Chain Coordinator'],
    tools: ['ERP Systems', 'IoT Sensors', 'Computer Vision', 'Predictive Models'],
    savings: '85-92%',
    workforce: '100-1000 AI employees',
    roi: '900%',
    payback: '1.3 months'
  },
  {
    id: 'legal_services',
    name: 'Legal Services',
    icon: Scale,
    description: 'Law firms, corporate legal departments, compliance',
    color: 'purple',
    positions: ['Contract Analyst', 'Legal Researcher', 'Compliance Specialist', 'Paralegal Assistant'],
    tools: ['Legal Databases', 'Document Analysis', 'Contract Management', 'Audit Systems'],
    savings: '90-95%',
    workforce: '20-200 AI employees',
    roi: '900%',
    payback: '1.3 months'
  },
  {
    id: 'retail_ecommerce',
    name: 'Retail & E-commerce',
    icon: ShoppingCart,
    description: 'Online stores, retail chains, customer service',
    color: 'pink',
    positions: ['Merchandising Analyst', 'Customer Success Manager', 'Inventory Manager', 'Marketing Coordinator'],
    tools: ['Sales Analytics', 'CRM Systems', 'Inventory Management', 'Marketing Automation'],
    savings: '85-93%',
    workforce: '50-500 AI employees',
    roi: '900%',
    payback: '1.3 months'
  },
  {
    id: 'technology',
    name: 'Technology',
    icon: Monitor,
    description: 'Software companies, IT services, tech support',
    color: 'cyan',
    positions: ['Software Developer', 'QA Engineer', 'DevOps Specialist', 'Technical Writer'],
    tools: ['Development Tools', 'CI/CD Pipelines', 'Monitoring Systems', 'Documentation Platforms'],
    savings: '80-88%',
    workforce: '25-250 AI employees',
    roi: '900%',
    payback: '1.3 months'
  }
]

const companySizes = [
  { id: 'startup', name: 'Startup', employees: '10-50', aiEmployees: '5-25', multiplier: 0.2 },
  { id: 'small', name: 'Small Business', employees: '50-200', aiEmployees: '25-100', multiplier: 0.5 },
  { id: 'medium', name: 'Medium Enterprise', employees: '200-1K', aiEmployees: '100-500', multiplier: 1.0 },
  { id: 'large', name: 'Large Corporation', employees: '1K-10K', aiEmployees: '500-2.5K', multiplier: 2.0 },
  { id: 'enterprise', name: 'Global Enterprise', employees: '10K+', aiEmployees: '2.5K+', multiplier: 5.0 }
]

const getColorClasses = (color: string) => {
  const colors = {
    blue: 'bg-blue-50 border-blue-200 text-blue-800',
    green: 'bg-green-50 border-green-200 text-green-800',
    orange: 'bg-orange-50 border-orange-200 text-orange-800',
    purple: 'bg-purple-50 border-purple-200 text-purple-800',
    pink: 'bg-pink-50 border-pink-200 text-pink-800',
    cyan: 'bg-cyan-50 border-cyan-200 text-cyan-800'
  }
  return colors[color as keyof typeof colors] || colors.blue
}

const getButtonColor = (color: string) => {
  const colors = {
    blue: 'bg-blue-600 hover:bg-blue-700',
    green: 'bg-green-600 hover:bg-green-700',
    orange: 'bg-orange-600 hover:bg-orange-700',
    purple: 'bg-purple-600 hover:bg-purple-700',
    pink: 'bg-pink-600 hover:bg-pink-700',
    cyan: 'bg-cyan-600 hover:bg-cyan-700'
  }
  return colors[color as keyof typeof colors] || colors.blue
}

export default function IndustryWorkforceDeployment() {
  const [selectedIndustry, setSelectedIndustry] = useState(industries[0])
  const [selectedSize, setSelectedSize] = useState(companySizes[2])
  const [deploymentStatus, setDeploymentStatus] = useState<'idle' | 'deploying' | 'deployed'>('idle')

  const calculateROI = () => {
    const baseCost = 100000 // Base human employee cost
    const humanWorkforce = 100 * selectedSize.multiplier
    const aiWorkforce = Math.floor(humanWorkforce * 0.8)
    const totalHumanCost = humanWorkforce * baseCost
    const totalAICost = aiWorkforce * 10000
    const savings = totalHumanCost - totalAICost
    const roi = (savings / totalAICost) * 100

    return {
      humanWorkforce: Math.floor(humanWorkforce),
      aiWorkforce,
      totalHumanCost,
      totalAICost,
      savings,
      roi: Math.floor(roi),
      paybackMonths: (totalAICost / (savings / 12))
    }
  }

  const handleDeploy = async () => {
    setDeploymentStatus('deploying')
    
    // Simulate deployment process
    await new Promise(resolve => setTimeout(resolve, 3000))
    
    setDeploymentStatus('deployed')
  }

  const roi = calculateROI()

  return (
    <section id="industry-solutions" className="section-padding bg-gradient-to-br from-gray-50 to-blue-50">
      <div className="container-padding">
        {/* Header */}
        <div className="text-center mb-16">
          <h2 className="pro-heading-xl text-gray-900 mb-6">
            Industry-Specific
            <span className="block text-blue-600">AI Workforce Solutions</span>
          </h2>
          <p className="text-xl pro-text max-w-4xl mx-auto">
            Deploy complete AI workforces tailored for your industry. From financial analysts to healthcare coordinators, 
            create specialized AI employees that work 24/7 with 85-95% cost savings.
          </p>
        </div>

        {/* Industry Selection */}
        <div className="mb-12">
          <h3 className="pro-heading-lg text-gray-900 mb-8 text-center">Select Your Industry</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {industries.map((industry) => (
              <div
                key={industry.id}
                onClick={() => setSelectedIndustry(industry)}
                className={`pro-card p-6 cursor-pointer transition-all duration-300 border-2 hover:shadow-lg ${
                  selectedIndustry.id === industry.id 
                    ? getColorClasses(industry.color) + ' shadow-lg' 
                    : 'border-gray-200 hover:border-gray-300'
                }`}
              >
                <div className="flex items-start space-x-4">
                  <div className={`w-12 h-12 rounded-lg bg-white flex items-center justify-center`}>
                    <industry.icon className={`w-6 h-6 ${selectedIndustry.id === industry.id ? `text-${industry.color}-600` : 'text-gray-600'}`} />
                  </div>
                  <div className="flex-1">
                    <h4 className="font-semibold text-gray-900 mb-2">{industry.name}</h4>
                    <p className="text-sm text-gray-600 mb-3">{industry.description}</p>
                    <div className="flex flex-wrap gap-2">
                      <span className="px-2 py-1 bg-green-100 text-green-800 text-xs rounded-full">
                        {industry.savings} savings
                      </span>
                      <span className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded-full">
                        {industry.workforce}
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Company Size Selection */}
        <div className="mb-12">
          <h3 className="pro-heading-lg text-gray-900 mb-8 text-center">Company Size</h3>
          <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
            {companySizes.map((size) => (
              <div
                key={size.id}
                onClick={() => setSelectedSize(size)}
                className={`pro-card p-4 cursor-pointer transition-all duration-300 border-2 text-center ${
                  selectedSize.id === size.id 
                    ? 'border-blue-500 bg-blue-50' 
                    : 'border-gray-200 hover:border-gray-300'
                }`}
              >
                <h4 className="font-semibold text-gray-900 mb-2">{size.name}</h4>
                <p className="text-sm text-gray-600 mb-1">{size.employees} employees</p>
                <p className="text-xs text-blue-600 font-medium">{size.aiEmployees} AI employees</p>
              </div>
            ))}
          </div>
        </div>

        {/* Selected Industry Details */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 mb-12">
          {/* Industry Details */}
          <div className="pro-card p-8">
            <div className="flex items-center space-x-4 mb-6">
              <div className={`w-16 h-16 rounded-lg ${getColorClasses(selectedIndustry.color)} flex items-center justify-center`}>
                <selectedIndustry.icon className="w-8 h-8" />
              </div>
              <div>
                <h3 className="pro-heading-lg text-gray-900">{selectedIndustry.name}</h3>
                <p className="text-gray-600">{selectedIndustry.description}</p>
              </div>
            </div>

            <div className="space-y-6">
              <div>
                <h4 className="font-semibold text-gray-900 mb-3">AI Employee Positions</h4>
                <div className="grid grid-cols-1 gap-2">
                  {selectedIndustry.positions.map((position) => (
                    <div key={position} className="flex items-center space-x-2">
                      <CheckCircle2 className="w-4 h-4 text-green-500" />
                      <span className="text-gray-700">{position}</span>
                    </div>
                  ))}
                </div>
              </div>

              <div>
                <h4 className="font-semibold text-gray-900 mb-3">Integrated Tools & Systems</h4>
                <div className="flex flex-wrap gap-2">
                  {selectedIndustry.tools.map((tool) => (
                    <span key={tool} className="px-3 py-1 bg-gray-100 text-gray-700 text-sm rounded-full">
                      {tool}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          </div>

          {/* ROI Calculator */}
          <div className="pro-card p-8 bg-gradient-to-br from-blue-50 to-indigo-50">
            <h3 className="pro-heading-lg text-gray-900 mb-6">Cost Savings Calculator</h3>
            
            <div className="space-y-6">
              <div className="grid grid-cols-2 gap-4">
                <div className="text-center">
                  <div className="text-2xl font-bold text-gray-900">{roi.humanWorkforce}</div>
                  <div className="text-sm text-gray-600">Current Employees</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold text-blue-600">{roi.aiWorkforce}</div>
                  <div className="text-sm text-gray-600">AI Employees</div>
                </div>
              </div>

              <div className="border-t pt-6">
                <div className="space-y-3">
                  <div className="flex justify-between">
                    <span className="text-gray-600">Current Annual Cost:</span>
                    <span className="font-semibold">${roi.totalHumanCost.toLocaleString()}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">AI Infrastructure Cost:</span>
                    <span className="font-semibold text-blue-600">${roi.totalAICost.toLocaleString()}</span>
                  </div>
                  <div className="flex justify-between border-t pt-3">
                    <span className="text-gray-900 font-semibold">Annual Savings:</span>
                    <span className="font-bold text-green-600">${roi.savings.toLocaleString()}</span>
                  </div>
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4 pt-4">
                <div className="text-center p-3 bg-white rounded-lg">
                  <div className="text-2xl font-bold text-green-600">{roi.roi}%</div>
                  <div className="text-sm text-gray-600">ROI</div>
                </div>
                <div className="text-center p-3 bg-white rounded-lg">
                  <div className="text-2xl font-bold text-blue-600">{roi.paybackMonths.toFixed(1)}mo</div>
                  <div className="text-sm text-gray-600">Payback</div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Deployment Section */}
        <div className="text-center">
          <div className="pro-card p-8 max-w-2xl mx-auto">
            <h3 className="pro-heading-lg text-gray-900 mb-4">Deploy Your AI Workforce</h3>
            <p className="text-gray-600 mb-6">
              Ready to transform your {selectedIndustry.name.toLowerCase()} operations? 
              Deploy {roi.aiWorkforce} specialized AI employees in just 15 minutes.
            </p>

            {deploymentStatus === 'idle' && (
              <button
                onClick={handleDeploy}
                className={`px-8 py-4 text-white font-semibold rounded-lg transition-all duration-300 flex items-center space-x-2 mx-auto ${getButtonColor(selectedIndustry.color)}`}
              >
                <Building2 className="w-5 h-5" />
                <span>Deploy AI Workforce</span>
                <ArrowRight className="w-5 h-5" />
              </button>
            )}

            {deploymentStatus === 'deploying' && (
              <div className="flex items-center justify-center space-x-3">
                <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
                <span className="text-blue-600 font-semibold">Deploying AI workforce...</span>
              </div>
            )}

            {deploymentStatus === 'deployed' && (
              <div className="text-center">
                <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
                  <CheckCircle2 className="w-8 h-8 text-green-600" />
                </div>
                <h4 className="text-xl font-semibold text-gray-900 mb-2">Deployment Successful!</h4>
                <p className="text-gray-600 mb-4">
                  Your {roi.aiWorkforce} AI employees are now online and ready to work.
                </p>
                <div className="grid grid-cols-3 gap-4 text-sm">
                  <div>
                    <div className="font-semibold text-green-600">99.9%</div>
                    <div className="text-gray-600">Uptime</div>
                  </div>
                  <div>
                    <div className="font-semibold text-blue-600">24/7</div>
                    <div className="text-gray-600">Operation</div>
                  </div>
                  <div>
                    <div className="font-semibold text-purple-600">Instant</div>
                    <div className="text-gray-600">Scaling</div>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </section>
  )
}
