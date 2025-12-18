import { useEffect, useState } from 'react'
import { db, TutorMessageDB, AttemptDB, SyncQueueItem } from '@/lib/db'

export function useOfflineSync() {
  const [isOnline, setIsOnline] = useState(true)
  const [syncQueue, setSyncQueue] = useState<SyncQueueItem[]>([])
  const [isSyncing, setIsSyncing] = useState(false)

  useEffect(() => {
    // Check initial online status
    setIsOnline(navigator.onLine)

    const handleOnline = () => setIsOnline(true)
    const handleOffline = () => setIsOnline(false)

    window.addEventListener('online', handleOnline)
    window.addEventListener('offline', handleOffline)

    return () => {
      window.removeEventListener('online', handleOnline)
      window.removeEventListener('offline', handleOffline)
    }
  }, [])

  useEffect(() => {
    const loadSyncQueue = async () => {
      const items = await db.getSyncQueue()
      setSyncQueue(items)
    }

    loadSyncQueue()
  }, [])

  const addToQueue = async (type: 'message' | 'attempt' | 'profile', data: any) => {
    const item = await db.addToSyncQueue({
      type,
      data,
      timestamp: Date.now(),
      retries: 0,
    })
    setSyncQueue((prev) => [...prev, { id: item, type, data, timestamp: Date.now(), retries: 0 }])
  }

  const saveTutorMessage = async (message: TutorMessageDB) => {
    await db.saveTutorMessage(message)
    if (!isOnline) {
      await addToQueue('message', message)
    }
  }

  const saveAttempt = async (attempt: AttemptDB) => {
    await db.saveLessonAttempt(attempt)
    if (!isOnline) {
      await addToQueue('attempt', attempt)
    }
  }

  return {
    isOnline,
    syncQueue,
    isSyncing,
    addToQueue,
    saveTutorMessage,
    saveAttempt,
  }
}

export function useOnlineStatus() {
  const [isOnline, setIsOnline] = useState(true)

  useEffect(() => {
    setIsOnline(navigator.onLine)

    const handleOnline = () => setIsOnline(true)
    const handleOffline = () => setIsOnline(false)

    window.addEventListener('online', handleOnline)
    window.addEventListener('offline', handleOffline)

    return () => {
      window.removeEventListener('online', handleOnline)
      window.removeEventListener('offline', handleOffline)
    }
  }, [])

  return isOnline
}
