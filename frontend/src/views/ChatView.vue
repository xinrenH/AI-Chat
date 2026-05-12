<script setup>
import { computed } from 'vue'
import ChatToolbar from '@/components/chat/ChatToolbar.vue'
import MessageList from '@/components/chat/MessageList.vue'
import MessageInput from '@/components/chat/MessageInput.vue'
import QuickPrompts from '@/components/chat/QuickPrompts.vue'
import { QUICK_PROMPTS } from '@/constants/chat'
import { useChatStore } from '@/stores/chat'

const chatStore = useChatStore()

const canExport = computed(() => Boolean(chatStore.summaryMarkdown))

function onSend(content) {
  chatStore.sendMessage(content)
}

function onPickQuick(message) {
  chatStore.sendMessage(message)
}

function onReset() {
  chatStore.resetSession()
}

function onExport() {
  chatStore.exportSummary()
}
</script>

<template>
  <section class="chat-view">
    <ChatToolbar
      :can-export="canExport"
      :pending="chatStore.pending"
      @reset="onReset"
      @export="onExport"
    />
    <MessageList :messages="chatStore.messages" :summary-markdown="chatStore.summaryMarkdown" />
    <p v-if="chatStore.error" class="error-tip">提示：后端暂不可用，当前为本地模拟对话。</p>
    <QuickPrompts :items="QUICK_PROMPTS" :disabled="chatStore.pending" @choose="onPickQuick" />
    <MessageInput :pending="chatStore.pending" @send="onSend" />
  </section>
</template>

<style scoped>
.chat-view {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.error-tip {
  margin: 0;
  padding: 10px 16px;
  font-size: 12px;
  color: #92400e;
  background: #fff7ed;
  border-top: 1px solid #fed7aa;
}
</style>
