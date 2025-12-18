'use client'

import { useEffect, useState } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { useRouter } from 'next/navigation'
import { apiClient, QuizResponse, LessonPlanResponse } from '@/lib/api'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Select } from '@/components/ui/select'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { motion } from 'framer-motion'
import toast from 'react-hot-toast'

export default function TeacherDashboard() {
  const router = useRouter()
  const { user, isAuthenticated, isChecking } = useAuth()
  const [activeTab, setActiveTab] = useState('dashboard')
  const [isLoading, setIsLoading] = useState(true)

  // Lesson Plan Generation
  const [lessonPlanForm, setLessonPlanForm] = useState({
    title: '',
    subject: '',
    grade: '',
    duration: '45',
  })
  const [generatedPlan, setGeneratedPlan] = useState<LessonPlanResponse | null>(null)
  const [isGeneratingPlan, setIsGeneratingPlan] = useState(false)

  // Quiz Generation
  const [quizForm, setQuizForm] = useState({
    lesson_id: '',
    num_questions: '10',
    bloom_level: 'understand',
    difficulty: '5',
  })
  const [generatedQuiz, setGeneratedQuiz] = useState<QuizResponse | null>(null)
  const [isGeneratingQuiz, setIsGeneratingQuiz] = useState(false)

  useEffect(() => {
    if (isChecking) return
    if (!isAuthenticated) {
      router.push('/auth/login')
      return
    }
    setIsLoading(false)
  }, [isChecking, isAuthenticated, router])

  const handleGenerateLessonPlan = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsGeneratingPlan(true)

    try {
      const plan = await apiClient.generateLessonPlan(
        lessonPlanForm.title,
        lessonPlanForm.subject,
        lessonPlanForm.grade,
        parseInt(lessonPlanForm.duration)
      )
      setGeneratedPlan(plan)
      toast.success('Lesson plan generated!')
    } catch (error) {
      toast.error('Failed to generate lesson plan')
    } finally {
      setIsGeneratingPlan(false)
    }
  }

  const handleGenerateQuiz = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsGeneratingQuiz(true)

    try {
      const quiz = await apiClient.generateQuiz(
        quizForm.lesson_id,
        parseInt(quizForm.num_questions),
        quizForm.bloom_level,
        parseInt(quizForm.difficulty)
      )
      setGeneratedQuiz(quiz)
      toast.success('Quiz generated!')
    } catch (error) {
      toast.error('Failed to generate quiz')
    } finally {
      setIsGeneratingQuiz(false)
    }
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

  if (isLoading) {
    return <DashboardSkeleton />
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <div className="border-b sticky top-0 bg-background/95 backdrop-blur z-10">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <h1 className="text-3xl font-bold">Teacher Co-Pilot</h1>
          <p className="text-muted-foreground">AI-powered tools for educators</p>
        </div>
      </div>

      <motion.div className="max-w-7xl mx-auto px-4 py-8" variants={container} initial="hidden" animate="show">
        <Tabs defaultValue="dashboard" value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full max-w-md grid-cols-3">
            <TabsTrigger value="dashboard">Dashboard</TabsTrigger>
            <TabsTrigger value="lesson-plan">Lesson Plan</TabsTrigger>
            <TabsTrigger value="quiz">Quiz Generator</TabsTrigger>
          </TabsList>

          {/* Dashboard Tab */}
          <TabsContent value="dashboard">
            <motion.div variants={item} className="grid md:grid-cols-4 gap-4">
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-primary">24</div>
                  <p className="text-sm text-muted-foreground">Students</p>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-primary">45</div>
                  <p className="text-sm text-muted-foreground">Lessons Created</p>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-primary">78%</div>
                  <p className="text-sm text-muted-foreground">Class Average</p>
                </CardContent>
              </Card>
              <Card>
                <CardContent className="p-6">
                  <div className="text-3xl font-bold text-destructive">3</div>
                  <p className="text-sm text-muted-foreground">At Risk</p>
                </CardContent>
              </Card>
            </motion.div>

            <motion.div variants={item} className="mt-8">
              <Card>
                <CardHeader>
                  <CardTitle>Class Overview</CardTitle>
                  <CardDescription>Recent activity and trends</CardDescription>
                </CardHeader>
                <CardContent>
                  <p className="text-muted-foreground">
                    Use the Lesson Plan and Quiz Generator tabs to create engaging content for your students.
                  </p>
                </CardContent>
              </Card>
            </motion.div>
          </TabsContent>

          {/* Lesson Plan Tab */}
          <TabsContent value="lesson-plan">
            <motion.div variants={item} className="grid lg:grid-cols-2 gap-8">
              {/* Form */}
              <Card>
                <CardHeader>
                  <CardTitle>Generate Lesson Plan</CardTitle>
                  <CardDescription>AI will create a structured lesson plan</CardDescription>
                </CardHeader>
                <CardContent>
                  <form onSubmit={handleGenerateLessonPlan} className="space-y-4">
                    <div>
                      <label className="block text-sm font-medium mb-1">Lesson Title</label>
                      <Input
                        placeholder="e.g., Quadratic Equations"
                        value={lessonPlanForm.title}
                        onChange={(e) =>
                          setLessonPlanForm({ ...lessonPlanForm, title: e.target.value })
                        }
                        required
                      />
                    </div>

                    <div>
                      <label className="block text-sm font-medium mb-1">Subject</label>
                      <Select
                        value={lessonPlanForm.subject}
                        onChange={(e) =>
                          setLessonPlanForm({ ...lessonPlanForm, subject: e.target.value })
                        }
                        required
                      >
                        <option value="">Select subject</option>
                        <option value="Math">Math</option>
                        <option value="Science">Science</option>
                        <option value="English">English</option>
                        <option value="ICT">ICT</option>
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium mb-1">Grade Level</label>
                      <Select
                        value={lessonPlanForm.grade}
                        onChange={(e) =>
                          setLessonPlanForm({ ...lessonPlanForm, grade: e.target.value })
                        }
                        required
                      >
                        <option value="">Select grade</option>
                        {[...Array(12)].map((_, i) => (
                          <option key={i + 1} value={`${i + 1}`}>
                            Grade {i + 1}
                          </option>
                        ))}
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium mb-1">
                        Duration (minutes)
                      </label>
                      <Input
                        type="number"
                        value={lessonPlanForm.duration}
                        onChange={(e) =>
                          setLessonPlanForm({ ...lessonPlanForm, duration: e.target.value })
                        }
                      />
                    </div>

                    <Button type="submit" disabled={isGeneratingPlan} className="w-full">
                      {isGeneratingPlan ? 'Generating...' : 'Generate Plan'}
                    </Button>
                  </form>
                </CardContent>
              </Card>

              {/* Result */}
              {generatedPlan && (
                <Card>
                  <CardHeader>
                    <CardTitle>Generated Plan</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div>
                      <h4 className="font-semibold mb-2">{generatedPlan.title}</h4>
                      <p className="text-sm text-muted-foreground mb-4">
                        {generatedPlan.duration_minutes} minutes
                      </p>
                    </div>

                    <div>
                      <h5 className="font-medium text-sm mb-2">Objectives</h5>
                      <ul className="text-sm space-y-1">
                        {generatedPlan.objectives.map((obj, i) => (
                          <li key={i}>• {obj}</li>
                        ))}
                      </ul>
                    </div>

                    <div>
                      <h5 className="font-medium text-sm mb-2">Activities</h5>
                      <ul className="text-sm space-y-1">
                        {generatedPlan.activities.map((act, i) => (
                          <li key={i}>• {act}</li>
                        ))}
                      </ul>
                    </div>

                    <Button className="w-full">Use This Plan</Button>
                  </CardContent>
                </Card>
              )}
            </motion.div>
          </TabsContent>

          {/* Quiz Tab */}
          <TabsContent value="quiz">
            <motion.div variants={item} className="grid lg:grid-cols-2 gap-8">
              {/* Form */}
              <Card>
                <CardHeader>
                  <CardTitle>Generate Quiz</CardTitle>
                  <CardDescription>AI will create quiz questions</CardDescription>
                </CardHeader>
                <CardContent>
                  <form onSubmit={handleGenerateQuiz} className="space-y-4">
                    <div>
                      <label className="block text-sm font-medium mb-1">Lesson ID</label>
                      <Input
                        placeholder="lesson-id"
                        value={quizForm.lesson_id}
                        onChange={(e) =>
                          setQuizForm({ ...quizForm, lesson_id: e.target.value })
                        }
                        required
                      />
                    </div>

                    <div>
                      <label className="block text-sm font-medium mb-1">
                        Number of Questions
                      </label>
                      <Select
                        value={quizForm.num_questions}
                        onChange={(e) =>
                          setQuizForm({ ...quizForm, num_questions: e.target.value })
                        }
                      >
                        <option value="5">5</option>
                        <option value="10">10</option>
                        <option value="15">15</option>
                        <option value="20">20</option>
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium mb-1">Bloom Level</label>
                      <Select
                        value={quizForm.bloom_level}
                        onChange={(e) =>
                          setQuizForm({ ...quizForm, bloom_level: e.target.value })
                        }
                      >
                        <option value="remember">Remember</option>
                        <option value="understand">Understand</option>
                        <option value="apply">Apply</option>
                        <option value="analyze">Analyze</option>
                        <option value="evaluate">Evaluate</option>
                        <option value="create">Create</option>
                      </Select>
                    </div>

                    <div>
                      <label className="block text-sm font-medium mb-1">Difficulty (1-10)</label>
                      <Input
                        type="range"
                        min="1"
                        max="10"
                        value={quizForm.difficulty}
                        onChange={(e) =>
                          setQuizForm({ ...quizForm, difficulty: e.target.value })
                        }
                      />
                      <p className="text-xs text-muted-foreground mt-1">
                        Level: {quizForm.difficulty}
                      </p>
                    </div>

                    <Button type="submit" disabled={isGeneratingQuiz} className="w-full">
                      {isGeneratingQuiz ? 'Generating...' : 'Generate Quiz'}
                    </Button>
                  </form>
                </CardContent>
              </Card>

              {/* Result */}
              {generatedQuiz && (
                <Card>
                  <CardHeader>
                    <CardTitle>Generated Quiz</CardTitle>
                  </CardHeader>
                  <CardContent className="space-y-4 max-h-96 overflow-y-auto">
                    <div>
                      <h4 className="font-semibold mb-2">{generatedQuiz.title}</h4>
                      <p className="text-sm text-muted-foreground mb-4">
                        {generatedQuiz.total_questions} questions • {generatedQuiz.time_limit_minutes}{' '}
                        min
                      </p>
                    </div>

                    {generatedQuiz.questions.map((q, i) => (
                      <div key={i} className="border-t pt-4">
                        <p className="font-medium text-sm mb-2">
                          {i + 1}. {q.question}
                        </p>
                        <ul className="text-sm space-y-1">
                          {q.options.map((opt, j) => (
                            <li
                              key={j}
                              className={
                                j === q.correct_answer
                                  ? 'text-green-600 font-medium'
                                  : 'text-muted-foreground'
                              }
                            >
                              {j === q.correct_answer ? '✓' : '○'} {opt}
                            </li>
                          ))}
                        </ul>
                      </div>
                    ))}

                    <Button className="w-full">Publish Quiz</Button>
                  </CardContent>
                </Card>
              )}
            </motion.div>
          </TabsContent>
        </Tabs>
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
