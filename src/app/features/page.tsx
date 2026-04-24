import Features from '@/components/sections/Features'
import Navigation from '@/components/layout/Navigation'
import Footer from '@/components/sections/Footer'

export default function FeaturesPage() {
  return (
    <main className="min-h-screen bg-white">
      <Navigation />
      <div className="pt-16">
        <Features />
      </div>
      <Footer />
    </main>
  )
}
