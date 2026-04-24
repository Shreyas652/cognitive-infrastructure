'use client'

import { Check, Sparkles, Zap, Crown } from 'lucide-react'

export default function Pricing() {
  const plans = [
    {
      name: 'FREE',
      price: '$0',
      period: 'forever',
      description: 'Perfect for getting started',
      icon: Sparkles,
      features: [
        '10 AI Agents per month',
        'Basic agent templates',
        'Local LLM processing',
        'Community support',
        'Web dashboard access'
      ],
      cta: 'Start Free',
      popular: false
    },
    {
      name: 'Pro',
      price: '$99',
      period: 'per month',
      description: 'For growing businesses',
      icon: Zap,
      features: [
        '1,000 AI Agents per month',
        'Advanced agent templates',
        'Cloud LLM processing',
        'Priority support',
        'Advanced analytics',
        'Custom integrations'
      ],
      cta: 'Start Pro Trial',
      popular: true
    },
    {
      name: 'Enterprise',
      price: 'Custom',
      period: 'pricing',
      description: 'For large organizations',
      icon: Crown,
      features: [
        'Unlimited AI Agents',
        'Custom agent development',
        'Dedicated infrastructure',
        '24/7 premium support',
        'Enterprise security',
        'Custom deployment'
      ],
      cta: 'Contact Sales',
      popular: false
    }
  ]

  return (
    <section id="pricing" className="section-padding">
      <div className="container-padding">
        <div className="text-center mb-16">
          <h2 className="pro-heading-xl text-gray-900 mb-6">
            Start Free
            <span className="block text-blue-600">Scale Smart</span>
          </h2>
          <p className="text-xl pro-text max-w-3xl mx-auto">
            Begin your AI revolution today with our 100% free tier, then scale as you grow
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-6xl mx-auto">
          {plans.map((plan) => (
            <div
              key={plan.name}
              className={`relative pro-card p-8 hover:shadow-xl transition-all duration-300 ${
                plan.popular 
                  ? 'border-2 border-blue-500 shadow-lg transform scale-105' 
                  : 'hover:shadow-lg'
              }`}
            >
              {plan.popular && (
                <div className="absolute -top-4 left-1/2 transform -translate-x-1/2 bg-blue-600 text-white px-4 py-1 rounded-full text-sm font-medium">
                  Most Popular
                </div>
              )}

              <div className="text-center mb-8">
                <div className={`w-12 h-12 mx-auto mb-4 flex items-center justify-center rounded-lg ${
                  plan.popular ? 'bg-blue-100' : 'bg-gray-100'
                }`}>
                  <plan.icon className={`w-6 h-6 ${plan.popular ? 'text-blue-600' : 'text-gray-600'}`} />
                </div>
                <h3 className="pro-heading-md text-gray-900 mb-2">{plan.name}</h3>
                <p className="pro-text mb-6">{plan.description}</p>
                
                <div className="mb-6">
                  <span className="text-4xl font-bold text-gray-900">{plan.price}</span>
                  <span className="text-gray-500 ml-2">/{plan.period}</span>
                </div>

                <button className={`w-full py-3 px-6 rounded-lg font-medium transition-all duration-200 ${
                  plan.popular 
                    ? 'pro-button pro-button-primary' 
                    : 'pro-button pro-button-secondary'
                }`}>
                  {plan.cta}
                </button>
              </div>

              <ul className="space-y-4">
                {plan.features.map((feature) => (
                  <li
                    key={feature}
                    className="flex items-center text-gray-600"
                  >
                    <Check className={`w-5 h-5 mr-3 ${plan.popular ? 'text-blue-600' : 'text-green-500'}`} />
                    {feature}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        <div className="text-center mt-16">
          <p className="text-lg text-gray-600 mb-4">
            All plans include our revolutionary self-evolving AI technology
          </p>
          <p className="text-sm text-gray-500">
            No hidden fees • Cancel anytime • 30-day money-back guarantee
          </p>
        </div>
      </div>
    </section>
  )
}
