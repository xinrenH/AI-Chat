from typing import Literal

from pydantic import BaseModel, Field


ChatState = Literal["init", "intent_detected", "agent_rounds", "summary_shown"]
IntentType = Literal["product", "visual", "unsupported", "unknown"]
SubAgent = Literal["product_manager", "art_director"]
Role = Literal["user", "assistant", "system"]


class MessageItem(BaseModel):
    role: Role
    content: str
    ts: int


class ChatMessageRequest(BaseModel):
    sessionId: str | None = Field(default=None)
    message: str = Field(min_length=1, max_length=5000)


class ChatMessageResponse(BaseModel):
    sessionId: str
    state: ChatState
    intentType: IntentType | None = Field(default=None)
    subAgent: SubAgent | None = Field(default=None)
    reply: str
    summaryMarkdown: str | None = Field(default=None)


class ChatResetRequest(BaseModel):
    sessionId: str


class ChatSessionResponse(BaseModel):
    sessionId: str
    state: ChatState
    intentType: IntentType | None = Field(default=None)
    subAgent: SubAgent | None = Field(default=None)
    summaryMarkdown: str | None = Field(default=None)
    messages: list[MessageItem]
