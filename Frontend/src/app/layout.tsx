import type { Metadata } from 'next'
import { Inter, Space_Grotesk, JetBrains_Mono } from 'next/font/google'
import './globals.css'
import { Providers } from '@/components/providers'
import { Toaster } from 'react-hot-toast'
import Navigation from '@/components/layout/Navigation'

const inter = Inter({ 
  subsets: ['latin'],
  variable: '--font-sans',
})

const spaceGrotesk = Space_Grotesk({ 
  subsets: ['latin'],
  variable: '--font-display',
})

const jetbrainsMono = JetBrains_Mono({ 
  subsets: ['latin'],
  variable: '--font-mono',
})

export const metadata: Metadata = {
  metadataBase: new URL('https://cognitive-infrastructure.com'),
  title: 'Cognitive Infrastructure - Self-Evolving Enterprise AI Ecosystem',
  description: 'The world\'s first self-evolving enterprise AI ecosystem where AI agents autonomously build and manage other AI agents.',
  keywords: 'AI, Machine Learning, Enterprise, Automation, MCP, Agents, Cognitive Computing',
  authors: [{ name: 'Cognitive Infrastructure Team' }],
  creator: 'Cognitive Infrastructure',
  publisher: 'Cognitive Infrastructure',
  robots: 'index, follow',
  openGraph: {
    type: 'website',
    locale: 'en_US',
    url: 'https://cognitive-infrastructure.com',
    title: 'Cognitive Infrastructure - Self-Evolving Enterprise AI',
    description: 'Revolutionary AI ecosystem where agents build and manage other agents autonomously.',
    siteName: 'Cognitive Infrastructure',
    images: [
      {
        url: '/og-image.png',
        width: 1200,
        height: 630,
        alt: 'Cognitive Infrastructure - AI Ecosystem',
      },
    ],
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Cognitive Infrastructure - Self-Evolving Enterprise AI',
    description: 'Revolutionary AI ecosystem where agents build and manage other agents autonomously.',
    images: ['/twitter-image.png'],
    creator: '@cognitive_ai',
  },
  icons: {
    icon: '/favicon.ico',
    shortcut: '/favicon-16x16.png',
    apple: '/apple-touch-icon.png',
  },
  manifest: '/site.webmanifest',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body 
        className={`${inter.variable} ${spaceGrotesk.variable} ${jetbrainsMono.variable} font-sans antialiased`}
        suppressHydrationWarning={true}
      >
        <Providers>
          <div className="relative min-h-screen bg-white">
            {/* Navigation */}
            <Navigation />
            
            {/* Main content */}
            <main className="relative z-10">
              {children}
            </main>
            
            {/* Toast notifications */}
            <Toaster
              position="top-right"
              toastOptions={{
                duration: 4000,
                style: {
                  background: '#ffffff',
                  color: '#374151',
                  border: '1px solid #e5e7eb',
                },
              }}
            />
          </div>
        </Providers>
      </body>
    </html>
  )
}
