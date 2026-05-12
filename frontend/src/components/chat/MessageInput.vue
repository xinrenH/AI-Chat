<script setup>
import { ref } from 'vue'

const props = defineProps({
  pending: {
    type: Boolean,
    default: false,
  },
})

const emit = defineEmits(['send'])
const inputValue = ref('')

function submit() {
  if (!inputValue.value.trim() || props.pending) {
    return
  }
  emit('send', inputValue.value)
  inputValue.value = ''
}
</script>

<template>
  <div class="input-row">
    <input
      v-model="inputValue"
      :disabled="pending"
      placeholder="说说你的想法，越具体越好..."
      @keydown.enter.prevent="submit"
    >
    <button :disabled="pending || !inputValue.trim()" @click="submit">
      {{ pending ? '发送中...' : '发送' }}
    </button>
  </div>
</template>

<style scoped>
.input-row {
  display: flex;
  gap: 10px;
  padding: 12px 16px 16px;
  border-top: 1px solid var(--border);
  background: #fff;
}

input {
  flex: 1;
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 10px 14px;
  outline: none;
}

input:focus {
  border-color: #8bb0d0;
  box-shadow: 0 0 0 3px rgba(91, 146, 192, 0.15);
}

button {
  border: none;
  border-radius: 999px;
  background: var(--primary);
  color: #fff;
  padding: 10px 18px;
  cursor: pointer;
}

button:hover:enabled {
  background: var(--primary-hover);
}

button:disabled {
  opacity: 0.55;
  cursor: not-allowed;
}
</style>
