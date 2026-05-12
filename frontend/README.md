# 灵感织机前端（Vue3 + JavaScript + Vite）

## 1. 启动方式
```bash
npm install
npm run dev
```

## 2. 构建命令
```bash
npm run build
npm run preview
```

## 3. 目录说明
```text
src/
  api/           # 接口请求封装（axios）
  components/    # 可复用组件（当前含 chat 组件）
  constants/     # 常量（状态、快捷语、欢迎语）
  layouts/       # 页面布局（AppShell）
  router/        # 路由入口
  stores/        # Pinia 状态管理
  utils/         # 工具函数
  views/         # 路由页面
```

## 4. 扩展约定
1. 新页面统一在 `views/` 下创建，通过 `router/index.js` 注册路由。
2. 业务状态优先放入 `stores/`，避免组件间隐式耦合。
3. API 调用统一走 `api/http.js`，禁止在组件里直接写 axios。
4. 与后端联调时通过 `.env` 设置 `VITE_API_BASE_URL`，不在代码写死域名。
5. 聊天流程相关状态字段（state、intentType、subAgent）由 store 统一维护。

## 5. 当前实现说明
1. 已接入 `vue-router + pinia + axios` 基础能力。
2. 已完成聊天页骨架：消息区、输入区、快捷入口、重置、导出按钮。
3. 后端不可用时自动走本地 fallback，便于前端先行联调交互。
