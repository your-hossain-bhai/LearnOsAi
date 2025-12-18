'use client'

import { motion } from 'framer-motion'
import Link from 'next/link'
import { Button } from '@/components/ui/button'
import { Card } from '@/components/ui/card'
import { useRouter } from 'next/navigation'

const container = {
  hidden: { opacity: 0 },
  show: {
    opacity: 1,
    transition: {
      staggerChildren: 0.2,
    },
  },
}

const item = {
  hidden: { opacity: 0, y: 20 },
  show: { opacity: 1, y: 0 },
}

export default function Home() {
  const router = useRouter()

  return (
    <div className="min-h-screen bg-gradient-to-b from-primary/10 via-background to-background">
      {/* Navigation */}
      <nav className="border-b sticky top-0 bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="text-2xl font-bold text-primary">LearnOS AI</div>
          <div className="flex gap-4">
            <Link href="/auth/login">
              <Button variant="ghost">Sign In</Button>
            </Link>
            <Button onClick={() => router.push('/auth/register')}>Get Started</Button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <motion.div
          className="text-center"
          variants={container}
          initial="hidden"
          animate="show"
        >
          <motion.h1 variants={item} className="text-5xl sm:text-6xl font-bold mb-6">
            Adaptive Learning,{' '}
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary to-primary/60">
              Personalized for You
            </span>
          </motion.h1>

          <motion.p variants={item} className="text-xl text-muted-foreground mb-8 max-w-2xl mx-auto">
            AI-powered adaptive learning platform tailored to Bangladesh's NCTB curriculum. Learn at
            your pace with intelligent tutoring and personalized guidance.
          </motion.p>

          <motion.div variants={item} className="flex gap-4 justify-center">
            <Button size="lg" onClick={() => router.push('/auth/register')}>
              Start Learning Free
            </Button>
            <Button size="lg" variant="outline">
              Learn More
            </Button>
          </motion.div>
        </motion.div>
      </section>

      {/* Features Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <motion.div
          className="grid md:grid-cols-3 gap-8"
          variants={container}
          initial="hidden"
          whileInView="show"
          viewport={{ once: true }}
        >
          <motion.div variants={item}>
            <Card className="p-6 h-full">
              <div className="w-12 h-12 bg-primary/20 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">🤖</span>
              </div>
              <h3 className="text-lg font-semibold mb-2">AI Tutor</h3>
              <p className="text-muted-foreground">
                24/7 intelligent tutoring powered by RAG technology and LLMs for personalized help.
              </p>
            </Card>
          </motion.div>

          <motion.div variants={item}>
            <Card className="p-6 h-full">
              <div className="w-12 h-12 bg-primary/20 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">📚</span>
              </div>
              <h3 className="text-lg font-semibold mb-2">Adaptive Lessons</h3>
              <p className="text-muted-foreground">
                Lessons that adapt to your learning speed using Bloom's taxonomy and mastery-based
                progression.
              </p>
            </Card>
          </motion.div>

          <motion.div variants={item}>
            <Card className="p-6 h-full">
              <div className="w-12 h-12 bg-primary/20 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">📊</span>
              </div>
              <h3 className="text-lg font-semibold mb-2">Analytics & Insights</h3>
              <p className="text-muted-foreground">
                Real-time performance tracking and predictive insights to guide your learning path.
              </p>
            </Card>
          </motion.div>

          <motion.div variants={item}>
            <Card className="p-6 h-full">
              <div className="w-12 h-12 bg-primary/20 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">📱</span>
              </div>
              <h3 className="text-lg font-semibold mb-2">Offline Learning</h3>
              <p className="text-muted-foreground">
                Learn anywhere, anytime. Offline mode with automatic sync when online.
              </p>
            </Card>
          </motion.div>

          <motion.div variants={item}>
            <Card className="p-6 h-full">
              <div className="w-12 h-12 bg-primary/20 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">👨‍🏫</span>
              </div>
              <h3 className="text-lg font-semibold mb-2">Teacher Tools</h3>
              <p className="text-muted-foreground">
                AI-powered lesson planning and quiz generation for educators.
              </p>
            </Card>
          </motion.div>

          <motion.div variants={item}>
            <Card className="p-6 h-full">
              <div className="w-12 h-12 bg-primary/20 rounded-lg flex items-center justify-center mb-4">
                <span className="text-2xl">👨‍👩‍👧</span>
              </div>
              <h3 className="text-lg font-semibold mb-2">Parent Monitoring</h3>
              <p className="text-muted-foreground">
                Track your child's progress and receive insights about their learning journey.
              </p>
            </Card>
          </motion.div>
        </motion.div>
      </section>

      {/* CTA Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 text-center">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
        >
          <h2 className="text-4xl font-bold mb-4">Ready to Transform Your Learning?</h2>
          <p className="text-xl text-muted-foreground mb-8">
            Join thousands of students already learning with LearnOS AI.
          </p>
          <Button size="lg" onClick={() => router.push('/auth/register')}>
            Get Started Today
          </Button>
        </motion.div>
      </section>

      {/* Footer */}
      <footer className="border-t py-8 mt-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center text-muted-foreground">
          <p>&copy; 2024 LearnOS AI. Adaptive learning for everyone.</p>
        </div>
      </footer>
    </div>
  )
}
