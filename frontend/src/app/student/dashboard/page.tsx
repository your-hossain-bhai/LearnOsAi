'use client'

import { useEffect, useState } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { useRouter } from 'next/navigation'
import { apiClient, LessonResponse, AnalyticsResponse, StudentProfileResponse } from '@/lib/api'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { motion } from 'framer-motion'
import { LineChart, Line, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import Link from 'next/link'
import toast from 'react-hot-toast'
import { useOnlineStatus } from '@/hooks/useOfflineSync'

export default function StudentDashboard() {
  const router = useRouter()
  const { user, isChecking, isAuthenticated } = useAuth()
  const isOnline = useOnlineStatus()
  const [profile, setProfile] = useState<StudentProfileResponse | null>(null)
  const [lessons, setLessons] = useState<LessonResponse[]>([])
  const [nextLesson, setNextLesson] = useState<LessonResponse | null>(null)
  const [analytics, setAnalytics] = useState<AnalyticsResponse | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    if (isChecking) return
    if (!isAuthenticated) {
      router.push('/auth/login')
      return
    }

    const loadData = async () => {
      try {
        const [profileData, lessonsData, nextLessonData, analyticsData] = await Promise.all([
          apiClient.getStudentProfile(),
          apiClient.getLessons(undefined, 0, 5),
          apiClient.getNextLesson(),
          apiClient.getAnalyticsSummary(),
        ])

        setProfile(profileData)
        setLessons(lessonsData)
        setNextLesson(nextLessonData)
        setAnalytics(analyticsData)
      } catch (error) {
        toast.error('Failed to load dashboard')
      } finally {
        setIsLoading(false)
      }
    }

    loadData()
  }, [isChecking, isAuthenticated, router])

  if (isChecking || isLoading) {
    return <DashboardSkeleton />
  }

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

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <div className="border-b sticky top-0 bg-background/95 backdrop-blur z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center">
          <div>
            <h1 className="text-3xl font-bold">Welcome, {user?.full_name}</h1>
            <p className="text-muted-foreground">
              {isOnline ? '🟢 Online' : '🔴 Offline mode'}
            </p>
          </div>
          <Button variant="outline" onClick={() => router.push('/student/profile')}>
            Profile
          </Button>
        </div>
      </div>

      <motion.div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8" variants={container} initial="hidden" animate="show">
        {/* Quick Stats */}
        <motion.div variants={item} className="grid md:grid-cols-4 gap-4 mb-8">
          <Card>
            <CardContent className="p-6">
              <div className="text-3xl font-bold text-primary">{analytics?.completed_lessons ?? 0}</div>
              <p className="text-sm text-muted-foreground">Lessons Completed</p>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-6">
              <div className="text-3xl font-bold text-primary">{analytics?.average_score?.toFixed(0) ?? 0}%</div>
              <p className="text-sm text-muted-foreground">Average Score</p>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-6">
              <div className="text-3xl font-bold text-primary">{analytics?.engagement_score?.toFixed(2) ?? 0}</div>
              <p className="text-sm text-muted-foreground">Engagement</p>
            </CardContent>
          </Card>
          <Card>
            <CardContent className="p-6">
              <div className="text-3xl font-bold text-destructive">{(analytics?.dropout_risk ?? 0).toFixed(2)}</div>
              <p className="text-sm text-muted-foreground">Dropout Risk</p>
            </CardContent>
          </Card>
        </motion.div>

        {/* Next Lesson CTA */}
        {nextLesson && (
          <motion.div variants={item} className="mb-8">
            <Card className="bg-gradient-to-r from-primary/10 to-primary/5 border-primary/20">
              <CardContent className="p-6">
                <div className="flex justify-between items-start">
                  <div>
                    <h2 className="text-2xl font-bold mb-2">Ready to continue learning?</h2>
                    <p className="text-muted-foreground mb-4">
                      Next: {nextLesson.title} ({nextLesson.bloom_level})
                    </p>
                    <Link href={`/student/lessons/${nextLesson.id}`}>
                      <Button>Start Lesson</Button>
                    </Link>
                  </div>
                  <div className="text-4xl">📚</div>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        )}

        {/* Main Content */}
        <div className="grid lg:grid-cols-3 gap-8">
          {/* Left Column - Lessons & Chat */}
          <motion.div variants={item} className="lg:col-span-2 space-y-8">
            {/* Recent Lessons */}
            <Card>
              <CardHeader>
                <CardTitle>Recent Lessons</CardTitle>
                <CardDescription>Continue your learning journey</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-3">
                  {lessons.length > 0 ? (
                    lessons.map((lesson) => (
                      <motion.div
                        key={lesson.id}
                        whileHover={{ x: 4 }}
                        className="p-4 border rounded-lg hover:bg-accent cursor-pointer transition"
                        onClick={() => router.push(`/student/lessons/${lesson.id}`)}
                      >
                        <div className="flex justify-between items-start">
                          <div>
                            <h3 className="font-semibold">{lesson.title}</h3>
                            <p className="text-sm text-muted-foreground">{lesson.description}</p>
                          </div>
                          <span className="text-xs bg-primary/20 text-primary px-2 py-1 rounded">
                            {lesson.bloom_level}
                          </span>
                        </div>
                      </motion.div>
                    ))
                  ) : (
                    <p className="text-muted-foreground">No lessons available</p>
                  )}
                </div>
              </CardContent>
            </Card>

            {/* Chat Quick Access */}
            <Card>
              <CardHeader>
                <CardTitle>AI Tutor</CardTitle>
                <CardDescription>Get instant help with your studies</CardDescription>
              </CardHeader>
              <CardContent>
                <Link href="/student/tutor">
                  <Button className="w-full">Open Tutor Chat</Button>
                </Link>
              </CardContent>
            </Card>
          </motion.div>

          {/* Right Column - Analytics */}
          <motion.div variants={item} className="space-y-8">
            {/* Bloom Level Progress */}
            <Card>
              <CardHeader>
                <CardTitle>Current Level</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div>
                    <p className="text-sm font-medium mb-2">Bloom Level: {analytics?.current_bloom_level}</p>
                    <div className="w-full bg-muted rounded-full h-2">
                      <div
                        className="bg-primary h-2 rounded-full"
                        style={{ width: `${((analytics?.mastery_level ?? 0) * 100)}%` }}
                      />
                    </div>
                    <p className="text-xs text-muted-foreground mt-2">
                      {((analytics?.mastery_level ?? 0) * 100).toFixed(0)}% mastery
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Weak Topics */}
            <Card>
              <CardHeader>
                <CardTitle>Areas to Focus</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="space-y-2">
                  {analytics?.weak_topics && analytics.weak_topics.length > 0 ? (
                    analytics.weak_topics.map((topic, i) => (
                      <div key={i} className="text-sm">
                        <span className="font-medium">📌 {topic}</span>
                      </div>
                    ))
                  ) : (
                    <p className="text-sm text-muted-foreground">Great job! No weak areas identified.</p>
                  )}
                </div>
              </CardContent>
            </Card>

            {/* Study Time */}
            <Card>
              <CardHeader>
                <CardTitle>Study Time</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="text-3xl font-bold">
                  {analytics?.total_study_time_hours?.toFixed(1)}h
                </div>
                <p className="text-sm text-muted-foreground">Total hours</p>
              </CardContent>
            </Card>
          </motion.div>
        </div>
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
