import AgentManager from '@/components/sections/AgentManager'
import Navigation from '@/components/layout/Navigation'
import Footer from '@/components/sections/Footer'

export default function AgentsPage() {
  return (
    <main className="min-h-screen bg-white">
      <Navigation />
      <div className="pt-16">
        <AgentManager />
      </div>
      <Footer />
    </main>
  )
}
