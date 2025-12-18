'use client'

import { useEffect, useState } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { useRouter } from 'next/navigation'
import { apiClient, AnalyticsResponse } from '@/lib/api'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { motion } from 'framer-motion'
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'
import toast from 'react-hot-toast'

export default function ParentDashboard() {
  const router = useRouter()
  const { user, isAuthenticated, isChecking } = useAuth()
  const [children, setChildren] = useState<any[]>([])
  const [selectedChild, setSelectedChild] = useState<string | null>(null)
  const [analytics, setAnalytics] = useState<AnalyticsResponse | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    if (isChecking) return
    if (!isAuthenticated) {
      router.push('/auth/login')
      return
    }

    // Mock children data - in production, fetch from API
    setChildren([
      {
        id: 'child-1',
        name: 'Ahmed Khan',
        grade: '9',
        email: 'ahmed@student.com',
      },
      {
        id: 'child-2',
        name: 'Zainab Khan',
        grade: '8',
        email: 'zainab@student.com',
      },
    ])
    setSelectedChild('child-1')
    setIsLoading(false)
  }, [isChecking, isAuthenticated, router])

  useEffect(() => {
    if (!selectedChild) return

    const loadAnalytics = async () => {
      try {
        // In production, pass child_id to API
        const data = await apiClient.getAnalyticsSummary()
        setAnalytics(data)
      } catch (error) {
        toast.error('Failed to load child analytics')
      }
    }

    loadAnalytics()
  }, [selectedChild])

  const container = {
    hidden: { opacity: 0 },
    show: {
      opacity: 1,
      transition: { staggerChildren: 0.1 },
    },
  }

  const item = {
    hidden: { opacity: 0, y: 20 },
    show: { opacity: 1, y: 0 },
  }

  if (isLoading) {
    return <DashboardSkeleton />
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <div className="border-b sticky top-0 bg-background/95 backdrop-blur z-10">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <h1 className="text-3xl font-bold">Parent Dashboard</h1>
          <p className="text-muted-foreground">Monitor your child's learning progress</p>
        </div>
      </div>

      <motion.div className="max-w-7xl mx-auto px-4 py-8" variants={container} initial="hidden" animate="show">
        {/* Child Selection */}
        <motion.div variants={item} className="mb-8">
          <div className="flex gap-4 overflow-x-auto pb-2">
            {children.map((child) => (
              <Button
                key={child.id}
                variant={selectedChild === child.id ? 'default' : 'outline'}
                onClick={() => setSelectedChild(child.id)}
              >
                {child.name} (Grade {child.grade})
              </Button>
            ))}
          </div>
        </motion.div>

        {analytics && (
          <>
            {/* Quick Stats */}
            <motion.div variants={item} className="grid md:grid-cols-4 gap-4 mb-8">
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-primary">{analytics.completed_lessons}</div>
                  <p className="text-sm text-muted-foreground">Lessons Completed</p>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-primary">
                    {analytics.average_score?.toFixed(0)}%
                  </div>
                  <p className="text-sm text-muted-foreground">Average Score</p>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-primary">
                    {analytics.engagement_score?.toFixed(2)}
                  </div>
                  <p className="text-sm text-muted-foreground">Engagement</p>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-destructive">
                    {(analytics.dropout_risk ?? 0).toFixed(2)}
                  </div>
                  <p className="text-sm text-muted-foreground">Dropout Risk</p>
                </CardContent>
              </Card>
            </motion.div>

            {/* Main Content */}
            <div className="grid lg:grid-cols-3 gap-8">
              {/* Learning Progress */}
              <motion.div variants={item} className="lg:col-span-2">
                <Card>
                  <CardHeader>
                    <CardTitle>Learning Progress</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-4">
                      <div>
                        <p className="text-sm font-medium mb-2">
                          Current Level: {analytics.current_bloom_level}
                        </p>
                        <div className="w-full bg-muted rounded-full h-2">
                          <div
                            className="bg-primary h-2 rounded-full transition-all"
                            style={{
                              width: `${((analytics.mastery_level ?? 0) * 100)}%`,
                            }}
                          />
                        </div>
                        <p className="text-xs text-muted-foreground mt-2">
                          {((analytics.mastery_level ?? 0) * 100).toFixed(0)}% mastery
                        </p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </motion.div>

              {/* Areas of Concern */}
              <motion.div variants={item}>
                <Card>
                  <CardHeader>
                    <CardTitle>Areas to Monitor</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-2">
                      {analytics.weak_topics && analytics.weak_topics.length > 0 ? (
                        analytics.weak_topics.map((topic, i) => (
                          <div key={i} className="text-sm p-2 bg-yellow-50 dark:bg-yellow-900/20 rounded">
                            ⚠️ {topic}
                          </div>
                        ))
                      ) : (
                        <p className="text-sm text-muted-foreground">
                          Your child is doing well in all areas!
                        </p>
                      )}
                    </div>
                  </CardContent>
                </Card>
              </motion.div>
            </div>
          </>
        )}
      </motion.div>
    </div>
  )
}

function DashboardSkeleton() {
  return (
    <div className="min-h-screen bg-background animate-pulse">
      <div className="border-b bg-muted h-20" />
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="grid md:grid-cols-4 gap-4 mb-8">
          {[...Array(4)].map((_, i) => (
            <div key={i} className="h-24 bg-muted rounded-lg" />
          ))}
        </div>
      </div>
    </div>
  )
}
