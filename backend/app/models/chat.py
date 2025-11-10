from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class MessageBase(BaseModel):
    content: str
    conversation_id: Optional[str] = None


class MessageCreate(MessageBase):
    pass


class MessageResponse(BaseModel):
    id: str
    content: str
    role: str  # 'user' or 'assistant'
    user_id: str
    organization_id: str
    conversation_id: Optional[str] = None
    created_at: datetime
    metadata: Optional[dict] = None

    class Config:
        from_attributes = True


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    message: MessageResponse
    ai_response: MessageResponse
    conversation_id: str


class ConversationResponse(BaseModel):
    id: str
    organization_id: str
    created_at: datetime
    messages: List[MessageResponse] = []

    class Config:
        from_attributes = True
