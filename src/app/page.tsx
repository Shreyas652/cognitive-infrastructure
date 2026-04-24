import Navigation from '@/components/layout/Navigation'
import Hero from '@/components/sections/Hero'
import Features from '@/components/sections/Features'
import IndustryWorkforceDeployment from '@/components/sections/IndustryWorkforceDeployment'
import EnterpriseIntelligenceDashboard from '@/components/sections/EnterpriseIntelligenceDashboard'
import Pricing from '@/components/sections/Pricing'
import Footer from '@/components/sections/Footer'

export default function HomePage() {
  return (
    <main className="min-h-screen bg-white">
      <Navigation />
      <Hero />
      <Features />
      <IndustryWorkforceDeployment />
      <EnterpriseIntelligenceDashboard />
      <Pricing />
      <Footer />
    </main>
  )
}
