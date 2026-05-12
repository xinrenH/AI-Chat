<script setup>
import { ROLE } from '@/constants/chat'

defineProps({
  messages: {
    type: Array,
    default: () => [],
  },
  summaryMarkdown: {
    type: String,
    default: '',
  },
})
</script>

<template>
  <div class="message-list">
    <div
      v-for="msg in messages"
      :key="msg.id"
      class="message"
      :class="msg.role === ROLE.USER ? 'is-user' : 'is-assistant'"
    >
      <div class="bubble">{{ msg.content }}</div>
    </div>

    <section v-if="summaryMarkdown" class="summary">
      <h3>方案预览</h3>
      <pre>{{ summaryMarkdown }}</pre>
    </section>
  </div>
</template>

<style scoped>
.message-list {
  flex: 1;
  min-height: 0;
  overflow-y: auto;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.message {
  display: flex;
}

.is-user {
  justify-content: flex-end;
}

.is-assistant {
  justify-content: flex-start;
}

.bubble {
  max-width: 80%;
  white-space: pre-wrap;
  word-break: break-word;
  border-radius: 16px;
  padding: 10px 14px;
  border: 1px solid var(--border);
  line-height: 1.5;
}

.is-user .bubble {
  background: #e6f0fa;
  border-color: #c6dbf1;
}

.is-assistant .bubble {
  background: #fff;
}

.summary {
  margin-top: 8px;
  border: 1px dashed #7ea3c4;
  background: #f3f8fc;
  border-radius: 12px;
  padding: 12px;
}

.summary h3 {
  margin: 0 0 8px;
  font-size: 14px;
}

.summary pre {
  margin: 0;
  font-size: 13px;
  white-space: pre-wrap;
  font-family: Consolas, "Courier New", monospace;
}
</style>
