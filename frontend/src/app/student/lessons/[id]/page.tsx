'use client'

import { useEffect, useState } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { useRouter } from 'next/navigation'
import { apiClient, LessonResponse, AssessmentResponse } from '@/lib/api'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { motion } from 'framer-motion'
import toast from 'react-hot-toast'

export default function LessonPage({ params }: { params: { id: string } }) {
  const router = useRouter()
  const { isAuthenticated, isChecking } = useAuth()
  const [lesson, setLesson] = useState<LessonResponse | null>(null)
  const [assessments, setAssessments] = useState<AssessmentResponse[]>([])
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    if (isChecking) return
    if (!isAuthenticated) {
      router.push('/auth/login')
      return
    }

    const loadLesson = async () => {
      try {
        const lessonData = await apiClient.getLesson(params.id)
        setLesson(lessonData)
        setIsLoading(false)
      } catch (error) {
        toast.error('Failed to load lesson')
        router.push('/student/dashboard')
      }
    }

    loadLesson()
  }, [isChecking, isAuthenticated, router, params.id])

  if (isLoading) {
    return <div className="h-screen bg-background animate-pulse" />
  }

  if (!lesson) return null

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <div className="border-b sticky top-0 bg-background/95 backdrop-blur z-10">
        <div className="max-w-4xl mx-auto px-4 py-4 flex items-center gap-4">
          <Button variant="outline" size="sm" onClick={() => router.back()}>
            ← Back
          </Button>
          <div>
            <h1 className="text-2xl font-bold">{lesson.title}</h1>
            <p className="text-sm text-muted-foreground">
              {lesson.bloom_level} • {lesson.duration_minutes} mins
            </p>
          </div>
        </div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-4xl mx-auto px-4 py-8"
      >
        <Card className="mb-8">
          <CardHeader>
            <CardTitle>{lesson.title}</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <p className="text-muted-foreground">{lesson.description}</p>

            <div className="prose prose-sm max-w-none dark:prose-invert">
              <p>{lesson.content}</p>
            </div>

            <div className="bg-muted p-4 rounded-lg">
              <p className="text-sm font-medium mb-2">Lesson Details:</p>
              <ul className="text-sm space-y-1">
                <li>• Bloom Level: <strong>{lesson.bloom_level}</strong></li>
                <li>• Difficulty: <strong>{lesson.difficulty}/10</strong></li>
                <li>• Duration: <strong>{lesson.duration_minutes} minutes</strong></li>
              </ul>
            </div>

            <div className="flex gap-4">
              <Button onClick={() => router.push(`/student/tutor?lesson=${params.id}`)}>
                Ask Tutor About This
              </Button>
              <Button variant="outline" onClick={() => router.push('/student/dashboard')}>
                Back to Dashboard
              </Button>
            </div>
          </CardContent>
        </Card>

        {/* Related Assessments */}
        <Card>
          <CardHeader>
            <CardTitle>Practice Assessments</CardTitle>
          </CardHeader>
          <CardContent>
            <p className="text-sm text-muted-foreground mb-4">
              Test your understanding with assessments
            </p>
            <div className="space-y-2">
              <Button className="w-full" onClick={() => router.push('/student/dashboard')}>
                View Assessments
              </Button>
            </div>
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
