import json
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from time import time
from typing import Literal
from uuid import uuid4

from app.core.config import settings

ChatState = Literal["init", "intent_detected", "agent_rounds", "summary_shown"]
IntentType = Literal["product", "visual", "unsupported", "unknown"] | None
SubAgent = Literal["product_manager", "art_director"] | None
Role = Literal["user", "assistant", "system"]


def now_ms() -> int:
    return int(time() * 1000)


@dataclass
class Message:
    role: Role
    content: str
    ts: int = field(default_factory=now_ms)


@dataclass
class Session:
    session_id: str
    state: ChatState = "init"
    intent_type: IntentType = None
    sub_agent: SubAgent = None
    round_count: int = 0
    summary_markdown: str | None = None
    messages: list[Message] = field(default_factory=list)


class ChatStore(ABC):
    @abstractmethod
    def get_or_create(self, session_id: str | None) -> Session:
        pass

    @abstractmethod
    def get(self, session_id: str) -> Session | None:
        pass

    @abstractmethod
    def reset(self, session_id: str) -> Session | None:
        pass


class MemoryChatStore(ChatStore):
    def __init__(self) -> None:
        self._sessions: dict[str, Session] = {}

    def create_session(self) -> Session:
        session_id = uuid4().hex[:16]
        session = Session(session_id=session_id)
        self._sessions[session_id] = session
        return session

    def get_or_create(self, session_id: str | None) -> Session:
        if session_id and session_id in self._sessions:
            return self._sessions[session_id]
        return self.create_session()

    def get(self, session_id: str) -> Session | None:
        return self._sessions.get(session_id)

    def reset(self, session_id: str) -> Session | None:
        session = self._sessions.get(session_id)
        if not session:
            return None
        session.state = "init"
        session.intent_type = None
        session.sub_agent = None
        session.round_count = 0
        session.summary_markdown = None
        session.messages = []
        return session


class JsonChatStore(ChatStore):
    def __init__(self, json_path: str) -> None:
        self._path = Path(json_path)
        self._sessions: dict[str, Session] = {}
        self._load()

    def _resolve_path(self) -> Path:
        if self._path.is_absolute():
            return self._path
        backend_dir = Path(__file__).resolve().parents[2]
        return backend_dir / self._path

    def _load(self) -> None:
        resolved = self._resolve_path()
        if not resolved.exists():
            resolved.parent.mkdir(parents=True, exist_ok=True)
            resolved.write_text('{"sessions":[],"messages":[]}', encoding="utf-8")

        raw = json.loads(resolved.read_text(encoding="utf-8"))
        sessions = raw.get("sessions", [])
        messages = raw.get("messages", [])
        msg_map: dict[str, list[Message]] = {}

        for item in messages:
            sid = item["sessionId"]
            msg_map.setdefault(sid, []).append(
                Message(role=item["role"], content=item["content"], ts=item["ts"])
            )

        for s in sessions:
            sid = s["sessionId"]
            self._sessions[sid] = Session(
                session_id=sid,
                state=s.get("state", "init"),
                intent_type=s.get("intentType"),
                sub_agent=s.get("subAgent"),
                round_count=s.get("round", 0),
                summary_markdown=s.get("summaryMarkdown"),
                messages=msg_map.get(sid, []),
            )

    def _save(self) -> None:
        sessions = []
        messages = []
        for sid, session in self._sessions.items():
            sessions.append(
                {
                    "sessionId": sid,
                    "state": session.state,
                    "intentType": session.intent_type,
                    "subAgent": session.sub_agent,
                    "round": session.round_count,
                    "summaryMarkdown": session.summary_markdown,
                }
            )
            for msg in session.messages:
                messages.append(
                    {
                        "sessionId": sid,
                        "role": msg.role,
                        "content": msg.content,
                        "ts": msg.ts,
                    }
                )

        payload = {"sessions": sessions, "messages": messages}
        resolved = self._resolve_path()
        resolved.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    def create_session(self) -> Session:
        session_id = uuid4().hex[:16]
        session = Session(session_id=session_id)
        self._sessions[session_id] = session
        self._save()
        return session

    def get_or_create(self, session_id: str | None) -> Session:
        if session_id and session_id in self._sessions:
            return self._sessions[session_id]
        return self.create_session()

    def get(self, session_id: str) -> Session | None:
        return self._sessions.get(session_id)

    def reset(self, session_id: str) -> Session | None:
        session = self._sessions.get(session_id)
        if not session:
            return None
        session.state = "init"
        session.intent_type = None
        session.sub_agent = None
        session.round_count = 0
        session.summary_markdown = None
        session.messages = []
        self._save()
        return session

    def persist(self) -> None:
        self._save()


def create_chat_store() -> ChatStore:
    backend = settings.storage_backend.strip().lower()
    if backend == "json":
        return JsonChatStore(settings.json_store_path)
    return MemoryChatStore()
