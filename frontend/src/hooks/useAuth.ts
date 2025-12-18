import { useEffect, useState, useCallback } from 'react'
import { useAuthStore } from '@/stores/auth'
import { apiClient } from '@/lib/api'
import { useRouter } from 'next/navigation'

export function useAuth() {
  const router = useRouter()
  const authStore = useAuthStore()
  const [isChecking, setIsChecking] = useState(true)

  useEffect(() => {
    const checkAuth = async () => {
      try {
        if (authStore.token && !authStore.user) {
          const user = await apiClient.getCurrentUser()
          authStore.setUser(user)
        }
      } catch (error) {
        authStore.logout()
      } finally {
        setIsChecking(false)
      }
    }

    checkAuth()
  }, [authStore, authStore.token])

  const login = useCallback(
    async (email: string, password: string) => {
      authStore.setIsLoading(true)
      try {
        const tokens = await apiClient.login(email, password)
        apiClient.setAuthToken(tokens.access_token)
        authStore.setToken(tokens.access_token)

        const user = await apiClient.getCurrentUser()
        authStore.setUser(user)
        return user
      } catch (error) {
        authStore.setIsLoading(false)
        throw error
      } finally {
        authStore.setIsLoading(false)
      }
    },
    [authStore]
  )

  const register = useCallback(
    async (email: string, password: string, full_name: string, role: string) => {
      authStore.setIsLoading(true)
      try {
        const tokens = await apiClient.register(email, password, full_name, role)
        apiClient.setAuthToken(tokens.access_token)
        authStore.setToken(tokens.access_token)

        const user = await apiClient.getCurrentUser()
        authStore.setUser(user)
        return user
      } catch (error) {
        authStore.setIsLoading(false)
        throw error
      } finally {
        authStore.setIsLoading(false)
      }
    },
    [authStore]
  )

  const logout = useCallback(() => {
    apiClient.clearAuthToken()
    authStore.logout()
    router.push('/')
  }, [authStore, router])

  return {
    user: authStore.user,
    token: authStore.token,
    isLoading: authStore.isLoading,
    isAuthenticated: authStore.isAuthenticated,
    isChecking,
    login,
    register,
    logout,
  }
}
