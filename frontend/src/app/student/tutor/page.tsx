'use client'

import { useEffect, useRef, useState } from 'react'
import { useAuth } from '@/hooks/useAuth'
import { useRouter } from 'next/navigation'
import { useOfflineSync } from '@/hooks/useOfflineSync'
import { apiClient, TutorMessageResponse } from '@/lib/api'
import { Button } from '@/components/ui/button'
import { Card } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { motion, AnimatePresence } from 'framer-motion'
import toast from 'react-hot-toast'
import { db } from '@/lib/db'
import { v4 as uuidv4 } from 'uuid'

export default function TutorPage() {
  const router = useRouter()
  const { user, isAuthenticated, isChecking } = useAuth()
  const { isOnline, saveTutorMessage } = useOfflineSync()
  const [messages, setMessages] = useState<TutorMessageResponse[]>([])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(true)
  const [isSending, setIsSending] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (isChecking) return
    if (!isAuthenticated) {
      router.push('/auth/login')
      return
    }

    const loadMessages = async () => {
      try {
        if (isOnline) {
          const history = await apiClient.getTutorChatHistory()
          setMessages(history)
          // Also save to local DB
          for (const msg of history) {
            await db.saveTutorMessage({
              messageId: msg.id,
              role: msg.role,
              content: msg.content,
              ragContext: msg.rag_context,
              timestamp: new Date(msg.created_at).getTime(),
              synced: true,
            })
          }
        } else {
          // Load from local DB
          const localMessages = await db.getTutorMessages(50)
          setMessages(
            localMessages
              .reverse()
              .map((m) => ({
                id: m.messageId,
                role: m.role,
                content: m.content,
                rag_context: m.ragContext,
                created_at: new Date(m.timestamp).toISOString(),
              }))
          )
        }
      } catch (error) {
        toast.error('Failed to load chat history')
      } finally {
        setIsLoading(false)
      }
    }

    loadMessages()
  }, [isChecking, isAuthenticated, router, isOnline])

  // Auto-scroll
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const handleSendMessage = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!input.trim()) return

    const userMessage = input
    setInput('')
    setIsSending(true)

    // Add user message immediately
    const userMsg: TutorMessageResponse = {
      id: uuidv4(),
      role: 'user',
      content: userMessage,
      created_at: new Date().toISOString(),
    }
    setMessages((prev) => [...prev, userMsg])

    try {
      if (isOnline) {
        // Send to backend
        const response = await apiClient.sendTutorMessage(userMessage)
        setMessages((prev) => [...prev, response])

        // Save both to local DB
        await saveTutorMessage({
          messageId: userMsg.id,
          role: 'user',
          content: userMessage,
          timestamp: Date.now(),
          synced: true,
        })
        await saveTutorMessage({
          messageId: response.id,
          role: 'assistant',
          content: response.content,
          ragContext: response.rag_context,
          timestamp: new Date(response.created_at).getTime(),
          synced: true,
        })
      } else {
        // Offline mode: show stored message
        const offlineResponse: TutorMessageResponse = {
          id: uuidv4(),
          role: 'assistant',
          content: 'You are in offline mode. This message will be processed when you go online.',
          created_at: new Date().toISOString(),
        }
        setMessages((prev) => [...prev, offlineResponse])

        // Save to queue
        await saveTutorMessage({
          messageId: userMsg.id,
          role: 'user',
          content: userMessage,
          timestamp: Date.now(),
          synced: false,
        })
        toast.success('Message queued for sync')
      }
    } catch (error) {
      toast.error('Failed to send message')
      // Remove the message on error
      setMessages((prev) => prev.filter((m) => m.id !== userMsg.id))
    } finally {
      setIsSending(false)
    }
  }

  const handleClearHistory = async () => {
    if (!confirm('Clear all chat history?')) return

    try {
      await apiClient.clearTutorHistory()
      setMessages([])
      await db.tutorMessages.clear()
      toast.success('Chat history cleared')
    } catch (error) {
      toast.error('Failed to clear history')
    }
  }

  if (isChecking || isLoading) {
    return <ChatSkeleton />
  }

  return (
    <div className="min-h-screen bg-background flex flex-col">
      {/* Header */}
      <div className="border-b sticky top-0 bg-background/95 backdrop-blur z-10">
        <div className="max-w-4xl mx-auto px-4 py-4 flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold">AI Tutor</h1>
            <p className="text-sm text-muted-foreground">
              {isOnline ? '🟢 Online' : '🔴 Offline mode'}
            </p>
          </div>
          <Button variant="outline" size="sm" onClick={handleClearHistory}>
            Clear History
          </Button>
        </div>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto max-w-4xl mx-auto w-full">
        <div className="p-4 space-y-4">
          {messages.length === 0 ? (
            <div className="h-full flex items-center justify-center">
              <div className="text-center">
                <div className="text-5xl mb-4">🤖</div>
                <h2 className="text-2xl font-bold mb-2">Welcome to AI Tutor</h2>
                <p className="text-muted-foreground">Ask me anything about your lessons!</p>
              </div>
            </div>
          ) : (
            <AnimatePresence>
              {messages.map((msg, i) => (
                <motion.div
                  key={msg.id}
                  initial={{ opacity: 0, y: 10 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -10 }}
                  className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
                >
                  <Card
                    className={`max-w-xs px-4 py-2 ${
                      msg.role === 'user'
                        ? 'bg-primary text-primary-foreground'
                        : 'bg-muted'
                    }`}
                  >
                    <p className="text-sm">{msg.content}</p>
                    {msg.rag_context && msg.role === 'assistant' && (
                      <details className="mt-2 text-xs opacity-75">
                        <summary className="cursor-pointer">Context</summary>
                        <p className="mt-1">{msg.rag_context}</p>
                      </details>
                    )}
                  </Card>
                </motion.div>
              ))}
            </AnimatePresence>
          )}
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Input */}
      <div className="border-t bg-background sticky bottom-0">
        <form
          onSubmit={handleSendMessage}
          className="max-w-4xl mx-auto px-4 py-4 flex gap-2"
        >
          <Input
            type="text"
            placeholder="Ask me a question..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            disabled={isSending}
          />
          <Button type="submit" disabled={isSending || !input.trim()}>
            {isSending ? 'Sending...' : 'Send'}
          </Button>
        </form>
      </div>
    </div>
  )
}

function ChatSkeleton() {
  return (
    <div className="min-h-screen bg-background flex flex-col">
      <div className="border-b h-20 bg-muted animate-pulse" />
      <div className="flex-1 p-4 space-y-4">
        {[...Array(3)].map((_, i) => (
          <div key={i} className="flex gap-4">
            {i % 2 === 0 ? (
              <>
                <div className="flex-1" />
                <div className="w-32 h-12 bg-muted rounded-lg animate-pulse" />
              </>
            ) : (
              <>
                <div className="w-32 h-12 bg-muted rounded-lg animate-pulse" />
                <div className="flex-1" />
              </>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
