<template>
  <div class="app-page">
    <div class="app-shell">
      <header class="app-header">
        <div>
          <h1>灵感织机</h1>
          <p>总控意图拆解 · 专业 Agent 引导</p>
        </div>
      </header>
      <main class="app-main">
        <RouterView />
      </main>
    </div>
  </div>
</template>

<style scoped>
.app-page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
}

.app-shell {
  width: min(980px, 100%);
  height: min(860px, 92vh);
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 22px;
  box-shadow: var(--shadow);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.app-header {
  padding: 18px 24px;
  border-bottom: 1px solid var(--border);
  background: linear-gradient(180deg, #ffffff 0%, #f7fafd 100%);
}

.app-header h1 {
  margin: 0;
  font-size: 24px;
  letter-spacing: 0.3px;
}

.app-header p {
  margin: 6px 0 0;
  color: var(--text-muted);
  font-size: 13px;
}

.app-main {
  flex: 1;
  min-height: 0;
  background: var(--surface-soft);
}

@media (max-width: 768px) {
  .app-page {
    padding: 10px;
  }

  .app-shell {
    height: 95vh;
    border-radius: 14px;
  }
}
</style>
