import { defineStore } from 'pinia'
import { exportChatMarkdown, postChatMessage, resetChatSession } from '@/api/chat'
import { CHAT_STATE, ROLE, WELCOME_MESSAGE } from '@/constants/chat'
import { nowTs } from '@/utils/time'

function makeMessage(role, content) {
  return {
    id: `${role}-${nowTs()}-${Math.random().toString(36).slice(2, 8)}`,
    role,
    content,
    ts: nowTs(),
  }
}

export const useChatStore = defineStore('chat', {
  state: () => ({
    sessionId: '',
    state: CHAT_STATE.INIT,
    intentType: '',
    subAgent: '',
    round: 0,
    summaryMarkdown: '',
    messages: [makeMessage(ROLE.ASSISTANT, WELCOME_MESSAGE)],
    pending: false,
    error: '',
  }),
  actions: {
    appendUserMessage(content) {
      this.messages.push(makeMessage(ROLE.USER, content))
    },
    appendAssistantMessage(content) {
      this.messages.push(makeMessage(ROLE.ASSISTANT, content))
    },
    applyServerPayload(payload) {
      this.sessionId = payload.sessionId || this.sessionId
      this.state = payload.state || this.state
      this.intentType = payload.intentType || this.intentType
      this.subAgent = payload.subAgent || this.subAgent
      this.summaryMarkdown = payload.summaryMarkdown || ''
      this.round += 1
      if (payload.reply) {
        this.appendAssistantMessage(payload.reply)
      }
    },
    applyLocalFallback(userText) {
      const text = userText.toLowerCase()
      if (this.state === CHAT_STATE.INIT) {
        if (/(app|网站|工具|平台|产品)/.test(text)) {
          this.state = CHAT_STATE.AGENT_ROUNDS
          this.intentType = 'product'
          this.subAgent = 'product_manager'
          this.appendAssistantMessage(
            '已识别为产品方向，我将切换到产品经理模式。先说说目标用户是谁？',
          )
          return
        }
        if (/(视频|短片|动画|画面|视觉)/.test(text)) {
          this.state = CHAT_STATE.AGENT_ROUNDS
          this.intentType = 'visual'
          this.subAgent = 'art_director'
          this.appendAssistantMessage(
            '已识别为视觉创意方向，我将切换到创意总监模式。你想传达什么情绪？',
          )
          return
        }
        this.appendAssistantMessage('我需要更明确一点：你是偏产品工具，还是偏视频视觉创作？')
        return
      }

      if (this.state === CHAT_STATE.AGENT_ROUNDS) {
        if (this.round < 2) {
          this.round += 1
          this.appendAssistantMessage('收到，我再追问一步：这个方案最关键的差异点是什么？')
          return
        }
        this.state = CHAT_STATE.SUMMARY_SHOWN
        this.summaryMarkdown = `# 方案草稿\n\n- 方向：${this.intentType}\n- 关键要点：${userText}\n- 下一步：补全目标用户与执行路径`
        this.appendAssistantMessage('我已生成方案草稿，你可以继续调整，或直接导出 Markdown。')
        return
      }

      this.appendAssistantMessage('方案已生成。你可以继续补充细节，或重置后开始新会话。')
    },
    async sendMessage(content) {
      const text = content.trim()
      if (!text || this.pending) {
        return
      }

      this.error = ''
      this.pending = true
      this.appendUserMessage(text)

      try {
        const payload = await postChatMessage({
          sessionId: this.sessionId || undefined,
          message: text,
        })
        this.applyServerPayload(payload)
      } catch (error) {
        this.error = error.message
        this.applyLocalFallback(text)
      } finally {
        this.pending = false
      }
    },
    async resetSession() {
      this.error = ''
      this.pending = false

      if (this.sessionId) {
        try {
          await resetChatSession({ sessionId: this.sessionId })
        } catch (_error) {
          // 后端不可用时仅本地重置
        }
      }

      this.sessionId = ''
      this.state = CHAT_STATE.INIT
      this.intentType = ''
      this.subAgent = ''
      this.round = 0
      this.summaryMarkdown = ''
      this.messages = [makeMessage(ROLE.ASSISTANT, WELCOME_MESSAGE)]
    },
    async exportSummary() {
      if (!this.summaryMarkdown) {
        return
      }

      const filename = `灵感织机方案-${new Date()
        .toISOString()
        .replace(/[-:]/g, '')
        .slice(0, 13)}.md`

      if (this.sessionId) {
        try {
          const blob = await exportChatMarkdown(this.sessionId)
          this.downloadBlob(blob, filename)
          return
        } catch (_error) {
          // 后端不可用则走本地导出
        }
      }

      const fallbackBlob = new Blob([this.summaryMarkdown], {
        type: 'text/markdown;charset=utf-8',
      })
      this.downloadBlob(fallbackBlob, filename)
    },
    downloadBlob(blob, filename) {
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = filename
      a.click()
      URL.revokeObjectURL(url)
    },
  },
})
