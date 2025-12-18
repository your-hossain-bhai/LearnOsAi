import type { Metadata } from 'next'
import '@/globals.css'
import { Providers } from './providers'

export const metadata: Metadata = {
  title: 'LearnOS AI - Adaptive Learning Platform',
  description:
    'AI-powered adaptive learning platform tailored to Bangladesh NCTB curriculum',
  viewport: 'width=device-width, initial-scale=1',
  icons: {
    icon: '/favicon.ico',
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <Providers>{children}</Providers>
      </body>
    </html>
  )
}
