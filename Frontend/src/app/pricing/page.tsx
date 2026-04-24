import Pricing from '@/components/sections/Pricing'
import Navigation from '@/components/layout/Navigation'
import Footer from '@/components/sections/Footer'

export default function PricingPage() {
  return (
    <main className="min-h-screen bg-white">
      <Navigation />
      <div className="pt-16">
        <Pricing />
      </div>
      <Footer />
    </main>
  )
}
