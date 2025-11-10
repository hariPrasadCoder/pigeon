import { api } from '../lib/api'

export interface Message {
  id: string
  content: string
  role: 'user' | 'assistant'
  user_id: string
  organization_id: string
  conversation_id: string | null
  created_at: string
  metadata?: any
}

export interface Conversation {
  id: string
  organization_id: string
  created_at: string
  messages: Message[]
}

export interface SendMessageRequest {
  message: string
  conversation_id?: string
}

export interface SendMessageResponse {
  message: Message
  ai_response: Message
  conversation_id: string
}

export const chatService = {
  /**
   * Send a message to the AI and get a response
   */
  async sendMessage(request: SendMessageRequest): Promise<SendMessageResponse> {
    const response = await api.post<SendMessageResponse>('/chat/', request)
    return response.data
  },

  /**
   * Get all conversations for the current user's organization
   */
  async getChatHistory(): Promise<Conversation[]> {
    const response = await api.get<Conversation[]>('/chat/history')
    return response.data
  },

  /**
   * Get a specific conversation with all messages
   */
  async getConversation(conversationId: string): Promise<Conversation> {
    const response = await api.get<Conversation>(`/chat/conversations/${conversationId}`)
    return response.data
  },
}
