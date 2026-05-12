import http from './http'

export async function postChatMessage(payload) {
  const { data } = await http.post('/chat/message', payload)
  return data
}

export async function resetChatSession(payload) {
  const { data } = await http.post('/chat/reset', payload)
  return data
}

export async function fetchChatSession(sessionId) {
  const { data } = await http.get(`/chat/session/${sessionId}`)
  return data
}

export async function exportChatMarkdown(sessionId) {
  const response = await http.get('/chat/export', {
    params: { sessionId },
    responseType: 'blob',
  })
  return response.data
}
