# 灵感织机 MVP 技术说明文档（待审核）

## 1. 文档信息
- 依据来源：`html/需求v1.0.html`
- 版本：V1.1（技术框架确认版）
- 日期：2026-05-12
- 状态：待你审核确认

## 2. 目标与范围
本项目实现一个单会话 AI 创意梳理 Web 应用。  
用户输入模糊想法后，系统先做意图识别，再切换对应子 Agent 进行多轮引导，最后生成并导出 Markdown 方案。

### 2.1 MVP 必做范围
1. 总控对话界面（开场白 + 消息流 + 输入区）
2. 意图识别（仅两类）
- 产品/工具方向
- 视频/视觉创意方向
3. 子 Agent 引导（仅两类）
- 数字产品经理 Agent
- 艺术创意总监 Agent
4. 多轮追问与中途总结
5. 方案预览（Markdown 文本展示）
6. 导出 `.md` 文件
7. 会话重置
8. 工具推荐与起步提示词附加

### 2.2 MVP 不做范围
1. 写作/小说等其他细分子 Agent
2. 图片、语音等多模态输入
3. 登录/注册与账号体系
4. 历史会话列表、多会话管理
5. 方案在线二次编辑器
6. 分享链接与协作
7. 付费/点数系统

## 3. 总体技术架构
## 3.1 前端
1. 技术：`Vue3 + JavaScript + Vite`
2. 页面：单页应用（SPA）
3. 核心组件
- Header：产品标题与操作按钮
- Chat Panel：消息流容器
- Input Panel：输入框与发送按钮
- Action Bar：重置、导出、快捷入口

## 3.2 后端（建议）
1. 技术：`Python + FastAPI`
2. 职责
- 接收用户消息
- 执行意图识别
- 选择子 Agent Prompt
- 维护当前会话上下文（单会话）
- 生成结构化 Markdown 方案

## 3.3 数据库
1. 技术：`MySQL 8.x`
2. ORM 与迁移建议
- ORM：`SQLAlchemy`
- 迁移：`Alembic`
3. 目标
- 会话与消息可持久化
- 后续支持多会话管理时可平滑扩展

## 3.4 模型编排层
1. `Orchestrator`：总控 Agent，做意图分类与路由
2. `SubAgent-Product`：产品经理追问链
3. `SubAgent-Art`：创意总监追问链
4. `SummaryBuilder`：按模板输出 Markdown 方案

## 4. 对话状态机设计
建议使用显式状态机，避免流程错乱。

### 4.1 状态定义
1. `init`：初始欢迎态
2. `intent_detected`：已识别方向并完成 Agent 切换
3. `agent_rounds`：子 Agent 多轮追问中
4. `summary_shown`：方案已生成并展示

### 4.2 状态流转
1. `init -> intent_detected`：首条消息识别为产品或视觉
2. `intent_detected -> agent_rounds`：子 Agent 发起第一问
3. `agent_rounds -> summary_shown`：达到追问轮次或信息充分
4. `* -> init`：用户点击重置

### 4.3 关键规则
1. 非支持意图时，返回澄清提问，不进入子 Agent
2. 小说/故事方向统一提示“当前不在 MVP 支持范围”
3. 方案生成后，默认允许继续微调或重置重来

## 5. 功能模块技术说明
## 5.1 总控意图识别
1. 输入：用户自然语言
2. 输出
- `intent_type`: `product` | `visual` | `unsupported` | `unknown`
- `confidence`: 0~1
3. MVP 阶段可采用“关键词 + 规则”方式；后续可升级为模型分类

## 5.2 子 Agent 追问模块
1. 产品经理 Agent 追问主题
- 目标用户
- 核心使用场景
- 差异化与难点
2. 创意总监 Agent 追问主题
- 核心情绪
- 关键画面
- 视觉元素与风格参数
3. 每轮输出包含
- `assistant_reply`
- `round_summary`（可选）
- `is_ready_for_summary`（布尔）

## 5.3 方案生成模块
1. 统一输出为 Markdown
2. 模板建议字段
- 一句话定位/概念
- 目标用户
- 核心内容（功能或画面）
- 关键假设/风险
- 推荐工具
- 起步提示词

## 5.4 导出模块
1. 生成 `.md` 文件并下载
2. 文件名建议：`灵感织机方案-YYYYMMDD-HHmm.md`
3. 导出内容来源：当前最新 `summary_markdown`

## 6. 数据结构建议
## 6.1 前端会话对象
```js
/**
 * @typedef {"user"|"assistant"|"system"} MessageRole
 * @typedef {"init"|"intent_detected"|"agent_rounds"|"summary_shown"} ChatState
 */

/**
 * @typedef {Object} Message
 * @property {MessageRole} role
 * @property {string} content
 * @property {number} ts
 */

/**
 * @typedef {Object} SessionState
 * @property {ChatState} state
 * @property {"product"|"visual"|"unsupported"|"unknown"} [intentType]
 * @property {"product_manager"|"art_director"} [subAgent]
 * @property {number} round
 * @property {Message[]} messages
 * @property {string} [summaryMarkdown]
 */
```

## 6.2 MySQL 表结构（MVP 最小集）
```sql
CREATE TABLE chat_sessions (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  session_key VARCHAR(64) NOT NULL UNIQUE,
  state VARCHAR(32) NOT NULL DEFAULT 'init',
  intent_type VARCHAR(32) NULL,
  sub_agent VARCHAR(32) NULL,
  round_count INT NOT NULL DEFAULT 0,
  summary_markdown MEDIUMTEXT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE chat_messages (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  session_id BIGINT NOT NULL,
  role VARCHAR(16) NOT NULL,
  content TEXT NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_messages_session FOREIGN KEY (session_id) REFERENCES chat_sessions(id)
);
```

## 6.3 后端接口出参
```json
{
  "state": "agent_rounds",
  "intentType": "product",
  "subAgent": "product_manager",
  "reply": "你设想的这个工具，最主要用户是谁？",
  "summaryMarkdown": null
}
```

## 7. API 草案（MVP）
## 7.1 `POST /api/chat/message`
1. 入参
```json
{
  "sessionId": "optional-single-session-id",
  "message": "我想做一个根据宋词生成视频的网站"
}
```
2. 出参：见 6.2

## 7.2 `POST /api/chat/reset`
1. 入参：`sessionId`
2. 出参：重置后的 `state=init`

## 7.3 `GET /api/chat/export`
1. 入参：`sessionId`
2. 出参：`text/markdown` 文件流

## 7.4 `GET /api/chat/session/{sessionId}`
1. 作用：拉取会话当前状态与消息列表（用于页面刷新恢复）
2. 出参：`state`、`messages`、`summaryMarkdown`

## 8. 验收标准（按需求稿）
1. 首次进入显示固定欢迎语：“请告诉我，你的想法是什么？”
2. 产品/视觉两类意图能正确切换到对应子 Agent
3. 子 Agent 至少支持 3 轮以上有效追问
4. 能生成结构化 Markdown 方案并可视化预览
5. 可导出 `.md`，且包含“工具推荐”区块
6. 点击重置后清空当前会话并回到 `init`
7. 非 MVP 方向输入时给出明确范围提示

## 9. 非功能要求
1. 编码统一 `UTF-8`，禁止 `UTF-8 with BOM`
2. 桌面端和移动端均可用（基础响应式）
3. 关键操作（发送、重置、导出）反馈明确
4. 前端异常不导致页面崩溃，至少可重置恢复

## 10. 风险与后续建议
1. 仅规则识别可能误判边界意图，建议后续接入模型分类
2. 当前先做单会话体验，但数据已落 MySQL，后续加历史记录改造成本较低
3. 子 Agent Prompt 质量直接影响方案稳定性，建议增加评测样例集

---

审核关注点建议：
1. MVP 范围是否与你预期完全一致
2. 状态机是否需要增加“人工确认”节点
3. 接口草案是否按你现有后端技术栈调整
