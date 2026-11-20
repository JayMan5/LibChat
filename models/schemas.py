from pydantic import BaseModel
from typing import Optional, List


class ChatRequest(BaseModel):
    mode: str  # 'guided' or 'ask'
    option: Optional[str] = None
    question: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    confidence: float
    source_documents: Optional[List[str]] = None


class MenuRequest(BaseModel):
    action: Optional[str] = None
