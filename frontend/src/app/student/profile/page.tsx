'use client'

import { useEffect, useState } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { useRouter } from 'next/navigation'
import { apiClient, StudentProfileResponse } from '@/lib/api'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Select } from '@/components/ui/select'
import { motion } from 'framer-motion'
import toast from 'react-hot-toast'

export default function ProfilePage() {
  const router = useRouter()
  const { user, logout } = useAuth()
  const [profile, setProfile] = useState<StudentProfileResponse | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [isSaving, setIsSaving] = useState(false)
  const [formData, setFormData] = useState({
    grade_level: '',
    target_exam: '',
    learning_speed: 'normal',
    preferred_language: 'en' as const,
  })

  useEffect(() => {
    const loadProfile = async () => {
      try {
        const data = await apiClient.getStudentProfile()
        setProfile(data)
        setFormData({
          grade_level: data.grade_level,
          target_exam: data.target_exam,
          learning_speed: data.learning_speed,
          preferred_language: data.preferred_language,
        })
      } catch (error) {
        toast.error('Failed to load profile')
      } finally {
        setIsLoading(false)
      }
    }

    loadProfile()
  }, [])

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsSaving(true)

    try {
      const updated = await apiClient.updateStudentProfile(formData)
      setProfile(updated)
      toast.success('Profile updated!')
    } catch (error) {
      toast.error('Failed to update profile')
    } finally {
      setIsSaving(false)
    }
  }

  if (isLoading) {
    return <div className="h-screen bg-background animate-pulse" />
  }

  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <div className="border-b sticky top-0 bg-background/95 backdrop-blur z-10">
        <div className="max-w-2xl mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-2xl font-bold">My Profile</h1>
          <Button variant="outline" onClick={() => router.back()}>
            Back
          </Button>
        </div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="max-w-2xl mx-auto px-4 py-8"
      >
        {/* User Info */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle>Account Information</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div>
              <label className="block text-sm font-medium mb-1">Full Name</label>
              <Input type="text" value={user?.full_name || ''} disabled />
            </div>
            <div>
              <label className="block text-sm font-medium mb-1">Email</label>
              <Input type="email" value={user?.email || ''} disabled />
            </div>
            <div>
              <label className="block text-sm font-medium mb-1">Role</label>
              <Input type="text" value={user?.role || ''} disabled />
            </div>
          </CardContent>
        </Card>

        {/* Learning Profile */}
        <Card className="mb-8">
          <CardHeader>
            <CardTitle>Learning Preferences</CardTitle>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSave} className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Grade Level</label>
                <Select
                  value={formData.grade_level}
                  onChange={(e) =>
                    setFormData({ ...formData, grade_level: e.target.value })
                  }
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
                <label className="block text-sm font-medium mb-1">Target Exam</label>
                <Input
                  placeholder="e.g., JSC, SSC, HSC"
                  value={formData.target_exam}
                  onChange={(e) =>
                    setFormData({ ...formData, target_exam: e.target.value })
                  }
                />
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">Learning Speed</label>
                <Select
                  value={formData.learning_speed}
                  onChange={(e) =>
                    setFormData({
                      ...formData,
                      learning_speed: e.target.value,
                    })
                  }
                >
                  <option value="slow">Slow (more time per lesson)</option>
                  <option value="normal">Normal</option>
                  <option value="fast">Fast (quick progression)</option>
                </Select>
              </div>

              <div>
                <label className="block text-sm font-medium mb-1">
                  Preferred Language
                </label>
                <Select
                  value={formData.preferred_language}
                  onChange={(e) =>
                    setFormData({
                      ...formData,
                      preferred_language: e.target.value as 'en' | 'bn',
                    })
                  }
                >
                  <option value="en">English</option>
                  <option value="bn">বাংলা (Bangla)</option>
                </Select>
              </div>

              <Button type="submit" disabled={isSaving} className="w-full">
                {isSaving ? 'Saving...' : 'Save Changes'}
              </Button>
            </form>
          </CardContent>
        </Card>

        {/* Logout */}
        <Button
          variant="destructive"
          className="w-full"
          onClick={() => {
            logout()
            router.push('/')
          }}
        >
          Sign Out
        </Button>
      </motion.div>
    </div>
  )
}
