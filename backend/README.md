# 灵感织机后端（FastAPI）

## 1. 当前状态
1. 已完成 MVP 后端骨架
2. 默认使用 JSON 文件存储（无需 MySQL）
3. MySQL 配置已预留，等你重装后可切换

## 2. 启动步骤
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 3. 关键接口
1. `POST /api/v1/chat/message`
2. `POST /api/v1/chat/reset`
3. `GET /api/v1/chat/session/{sessionId}`
4. `GET /api/v1/chat/export?sessionId=...`
5. `GET /health`

## 4. 配置说明
1. 使用 `.env` 覆盖默认配置（可从 `.env.example` 复制）
2. 当前建议：`STORAGE_BACKEND=json`
3. JSON 数据文件默认路径：`backend/data/chat_store.json`
4. 可回退：`STORAGE_BACKEND=memory`
5. MySQL 可用后再切换为 `mysql`

## 5. 下一步
1. 接入 MySQL 持久化仓储
2. 增加 Alembic 迁移
3. 与前端联调并收敛状态机细节
