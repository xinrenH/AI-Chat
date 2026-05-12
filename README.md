# AI+Chat-Web

基于 `Vue3 + JavaScript + Vite`（前端）与 `FastAPI`（后端）的 AI 对话式创意梳理项目。  
当前后端默认使用本地 JSON 文件存储，便于在 MySQL 未就绪时先联调开发。

## 1. 项目结构
```text
frontend/    # Vue3 前端
backend/     # FastAPI 后端
docs/        # 需求、技术说明、变更记录
html/        # 静态设计稿与需求稿
```

## 2. 前端启动
目录：`frontend`

```bash
npm install
npm run dev
```

默认开发地址：`http://127.0.0.1:5173`

## 3. 后端启动
目录：`backend`

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

健康检查：`http://127.0.0.1:8000/health`

## 4. 前后端联调
前端可通过 `.env` 配置后端地址：

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
```

## 5. 后端存储模式（重点）
当前支持：
1. `json`：数据落盘到 `backend/data/chat_store.json`（默认）
2. `memory`：仅内存存储，服务重启后数据丢失

配置文件：`backend/.env`

### 5.1 使用 JSON 存储（默认）
```env
STORAGE_BACKEND=json
JSON_STORE_PATH=data/chat_store.json
```

### 5.2 切回内存存储
```env
STORAGE_BACKEND=memory
```

修改后重启后端生效。

## 6. 后端当前接口
1. `POST /api/v1/chat/message`
2. `POST /api/v1/chat/reset`
3. `GET /api/v1/chat/session/{sessionId}`
4. `GET /api/v1/chat/export?sessionId=...`
5. `GET /health`

## 7. 相关文档
1. [技术说明-灵感织机-MVP.md](d:\AAALearn\AI+Chat-Web\docs\技术说明-灵感织机-MVP.md)
2. [后端实施方案-FastAPI-MySQL.md](d:\AAALearn\AI+Chat-Web\docs\后端实施方案-FastAPI-MySQL.md)
3. [前后端联调说明.md](d:\AAALearn\AI+Chat-Web\docs\前后端联调说明.md)
4. [后端存储切换记录-20260512.md](d:\AAALearn\AI+Chat-Web\docs\后端存储切换记录-20260512.md)
