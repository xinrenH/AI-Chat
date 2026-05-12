<script setup>
defineProps({
  canExport: {
    type: Boolean,
    default: false,
  },
  pending: {
    type: Boolean,
    default: false,
  },
})

const emit = defineEmits(['reset', 'export'])
</script>

<template>
  <div class="toolbar">
    <button class="btn btn-reset" :disabled="pending" @click="emit('reset')">
      重置会话
    </button>
    <button class="btn btn-export" :disabled="!canExport || pending" @click="emit('export')">
      导出 Markdown
    </button>
  </div>
</template>

<style scoped>
.toolbar {
  display: flex;
  gap: 10px;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  background: #fff;
}

.btn {
  border: 1px solid transparent;
  border-radius: 999px;
  padding: 8px 14px;
  cursor: pointer;
}

.btn:disabled {
  opacity: 0.55;
  cursor: not-allowed;
}

.btn-reset {
  background: var(--danger-bg);
  color: var(--danger-text);
}

.btn-export {
  background: var(--primary);
  color: #fff;
}

.btn-export:hover:enabled {
  background: var(--primary-hover);
}
</style>
