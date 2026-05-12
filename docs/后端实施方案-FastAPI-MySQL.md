# 后端实施方案（FastAPI + MySQL）

## 1. 目标
基于已确认技术栈（`Vue3 + JavaScript + Vite` 前端，`Python + FastAPI + MySQL` 后端），落地 MVP 后端服务，支持：
1. 对话消息处理
2. 会话状态流转
3. Markdown 方案生成与导出
4. 会话重置与恢复

## 2. 推荐版本
1. Python：`3.11+`
2. FastAPI：`0.116+`
3. Uvicorn：`0.35+`
4. SQLAlchemy：`2.0+`
5. Alembic：`1.16+`
6. MySQL：`8.0+`

## 3. 后端目录结构（建议）
```text
backend/
  app/
    api/
      v1/
        chat.py
    core/
      config.py
      logging.py
    db/
      base.py
      session.py
    models/
      chat_session.py
      chat_message.py
    schemas/
      chat.py
    services/
      intent_service.py
      agent_service.py
      summary_service.py
      chat_service.py
    utils/
      markdown_export.py
    main.py
  alembic/
  alembic.ini
  requirements.txt
  .env.example
```

## 4. 依赖清单（requirements.txt）
```txt
fastapi
uvicorn[standard]
sqlalchemy
alembic
pymysql
pydantic-settings
python-multipart
```

## 5. 环境变量（.env.example）
```env
APP_NAME=linggan-backend
APP_ENV=dev
APP_HOST=0.0.0.0
APP_PORT=8000

MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DB=ai_chat_web
MYSQL_CHARSET=utf8mb4
```

## 6. MySQL 表结构（MVP）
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

## 7. API 设计（MVP）
## 7.1 POST `/api/v1/chat/message`
1. 入参
```json
{
  "sessionId": "optional-session-key",
  "message": "我想做一个根据宋词生成视频的网站"
}
```
2. 出参
```json
{
  "sessionId": "abc123",
  "state": "agent_rounds",
  "intentType": "product",
  "subAgent": "product_manager",
  "reply": "你设想的这个工具，最主要用户是谁？",
  "summaryMarkdown": null
}
```

## 7.2 POST `/api/v1/chat/reset`
1. 入参：`sessionId`
2. 出参：`state=init`

## 7.3 GET `/api/v1/chat/session/{sessionId}`
1. 作用：恢复会话
2. 出参：状态、消息列表、summary

## 7.4 GET `/api/v1/chat/export?sessionId=...`
1. 作用：导出 Markdown
2. 出参：`text/markdown` 文件流

## 8. 服务分层职责
1. `intent_service.py`
- 识别意图：`product` / `visual` / `unsupported` / `unknown`
2. `agent_service.py`
- 根据 `intentType` 输出子 Agent 追问内容
3. `summary_service.py`
- 到达阈值后生成结构化 Markdown
4. `chat_service.py`
- 编排全流程：读写会话、状态流转、消息入库、返回响应

## 9. 开发顺序（建议）
1. 初始化工程与配置加载（`main.py`、`config.py`）
2. 建库与迁移（SQLAlchemy Model + Alembic）
3. 打通 `POST /chat/message` 最小闭环
4. 补齐重置、恢复、导出接口
5. 增加异常处理与日志
6. 增加最小测试（接口冒烟 + 状态机用例）

## 10. 最小测试清单
1. 首次消息可创建会话并返回欢迎后追问
2. 产品方向输入能进入 `product_manager`
3. 视觉方向输入能进入 `art_director`
4. 非 MVP 意图返回范围提示
5. 满足轮次后生成 `summaryMarkdown`
6. 导出接口返回 `.md` 内容
7. 重置接口可清空会话状态到 `init`

## 11. 验收标准
1. 四个 API 可用且与前端联调通过
2. 状态机行为符合技术说明文档
3. MySQL 有效落库（会话与消息可追踪）
4. 导出文档内容完整，含工具推荐区块
5. 错误输入不崩溃，返回可读错误信息

## 12. 风险与控制
1. 规则式意图识别误判
- 控制：保留 `unknown` 分支并回问澄清
2. Prompt 漂移导致输出不稳定
- 控制：固定模板 + 样例回归测试
3. 会话并发冲突
- 控制：按 `session_key` 更新，必要时加乐观锁字段
