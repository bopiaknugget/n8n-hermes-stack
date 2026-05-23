from typing import Optional

from pydantic import BaseModel, Field


class RouteRequest(BaseModel):
    user_id: Optional[str] = None
    channel: Optional[str] = "unknown"
    message: str
    reply_token: Optional[str] = None


class RouteResponse(BaseModel):
    ok: bool = True
    user_id: Optional[str] = None
    channel: str = "unknown"
    reply_token: Optional[str] = None
    route: str
    confidence: float = Field(ge=0, le=1)
    keyword: Optional[str] = None
    file_intent: Optional[str] = None
    lead_intent: Optional[str] = None
    reply_text: Optional[str] = None
    need_clarification: bool = False
