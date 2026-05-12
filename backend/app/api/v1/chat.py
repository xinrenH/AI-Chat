from urllib.parse import quote

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.schemas.chat import (
    ChatMessageRequest,
    ChatMessageResponse,
    ChatResetRequest,
    ChatSessionResponse,
    MessageItem,
)
from app.services.chat_flow import bootstrap_welcome, handle_message
from app.services.storage import Message, create_chat_store

router = APIRouter()
store = create_chat_store()


def _try_persist() -> None:
    persist = getattr(store, "persist", None)
    if callable(persist):
        persist()


@router.post("/message", response_model=ChatMessageResponse)
async def post_message(payload: ChatMessageRequest) -> ChatMessageResponse:
    session = store.get_or_create(payload.sessionId)
    bootstrap_welcome(session)
    session.messages.append(Message(role="user", content=payload.message.strip()))

    reply, summary = handle_message(session, payload.message.strip())
    session.messages.append(Message(role="assistant", content=reply))
    _try_persist()

    return ChatMessageResponse(
        sessionId=session.session_id,
        state=session.state,
        intentType=session.intent_type,
        subAgent=session.sub_agent,
        reply=reply,
        summaryMarkdown=summary,
    )


@router.post("/reset")
async def reset_session(payload: ChatResetRequest) -> dict:
    session = store.reset(payload.sessionId)
    if not session:
        raise HTTPException(status_code=404, detail="session not found")
    bootstrap_welcome(session)
    _try_persist()
    return {"sessionId": session.session_id, "state": session.state}


@router.get("/session/{session_id}", response_model=ChatSessionResponse)
async def get_session(session_id: str) -> ChatSessionResponse:
    session = store.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="session not found")
    bootstrap_welcome(session)

    messages = [
        MessageItem(role=msg.role, content=msg.content, ts=msg.ts)
        for msg in session.messages
    ]
    return ChatSessionResponse(
        sessionId=session.session_id,
        state=session.state,
        intentType=session.intent_type,
        subAgent=session.sub_agent,
        summaryMarkdown=session.summary_markdown,
        messages=messages,
    )


@router.get("/export")
async def export_markdown(sessionId: str) -> StreamingResponse:
    session = store.get(sessionId)
    if not session:
        raise HTTPException(status_code=404, detail="session not found")
    if not session.summary_markdown:
        raise HTTPException(status_code=400, detail="summary not ready")

    content = session.summary_markdown.encode("utf-8")
    filename_ascii = "linggan-plan.md"
    filename_utf8 = quote("灵感织机方案.md")
    headers = {
        "Content-Disposition": (
            f"attachment; filename={filename_ascii}; "
            f"filename*=UTF-8''{filename_utf8}"
        )
    }
    return StreamingResponse(iter([content]), media_type="text/markdown", headers=headers)
