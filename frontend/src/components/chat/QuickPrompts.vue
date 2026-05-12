<script setup>
defineProps({
  items: {
    type: Array,
    default: () => [],
  },
  disabled: {
    type: Boolean,
    default: false,
  },
})

const emit = defineEmits(['choose'])
</script>

<template>
  <div class="quick-row">
    <button
      v-for="item in items"
      :key="item.id"
      class="quick-btn"
      :disabled="disabled"
      @click="emit('choose', item.message)"
    >
      {{ item.label }}
    </button>
  </div>
</template>

<style scoped>
.quick-row {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  padding: 10px 16px;
  border-top: 1px solid var(--border);
  background: #fff;
}

.quick-btn {
  border: 1px solid var(--border);
  border-radius: 999px;
  background: #f8fbff;
  color: #1f3d56;
  padding: 8px 14px;
  cursor: pointer;
}

.quick-btn:hover:enabled {
  background: #eaf4ff;
}

.quick-btn:disabled {
  opacity: 0.55;
  cursor: not-allowed;
}
</style>
