import os
from typing import Any, Optional

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field


app = FastAPI(
    title="Hermes API Wrapper",
    version="1.0.0",
    description="Internal Python API wrapper for n8n routing",
)


HERMES_API_TOKEN = os.getenv("HERMES_API_TOKEN")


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


class FileCandidate(BaseModel):
    file_id: str
    file_name: Optional[str] = None
    title: Optional[str] = None
    permission: Optional[str] = "public"


class SelectFileRequest(BaseModel):
    message: Optional[str] = None
    candidates: list[FileCandidate]


class SelectFileResponse(BaseModel):
    ok: bool = True
    selected_file_id: Optional[str] = None
    selected_file_name: Optional[str] = None
    need_approval: bool = False
    confidence: float = Field(default=0.0, ge=0, le=1)
    reason: str


def verify_internal_token(authorization: Optional[str]) -> None:
    """
    Optional internal token check.
    If HERMES_API_TOKEN is empty, token check is disabled.
    """
    if not HERMES_API_TOKEN:
        return

    expected = f"Bearer {HERMES_API_TOKEN}"

    if authorization != expected:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized",
        )


def detect_file_intent(text: str) -> str:
    if "proposal" in text or "ใบเสนอ" in text:
        return "proposal"

    if "brochure" in text or "โบรชัวร์" in text:
        return "brochure"

    if "ราคา" in text or "price" in text:
        return "price_list"

    if "คอร์ส" in text or "course" in text:
        return "course_document"

    return "general_file"


def detect_route(message: str) -> dict[str, Any]:
    text = message.lower().strip()

    file_keywords = [
        "file",
        "document",
        "proposal",
        "brochure",
        "pdf",
        "เอกสาร",
        "ไฟล์",
        "โบรชัวร์",
        "ใบเสนอ",
        "ราคา",
        "คอร์ส",
    ]

    lead_keywords = [
        "สนใจ",
        "สมัคร",
        "จอง",
        "ติดต่อกลับ",
        "เบอร์",
        "โทร",
        "line",
        "contact",
    ]

    has_file_intent = any(keyword.lower() in text for keyword in file_keywords)
    has_lead_intent = any(keyword.lower() in text for keyword in lead_keywords)

    if has_file_intent:
        return {
            "route": "get_file",
            "file_intent": detect_file_intent(text),
            "keyword": message,
            "confidence": 0.88,
            "need_clarification": False,
        }

    if has_lead_intent:
        return {
            "route": "create_lead",
            "lead_intent": "course_interest",
            "keyword": message,
            "confidence": 0.82,
            "need_clarification": False,
        }

    return {
        "route": "ask_info",
        "reply_text": "ขอรายละเอียดเพิ่มเติมได้ครับ",
        "confidence": 0.65,
        "need_clarification": True,
    }


@app.get("/")
def root() -> dict[str, Any]:
    return {
        "ok": True,
        "service": "hermes-api",
        "message": "Python Hermes API wrapper is running",
    }


@app.get("/health")
def health() -> dict[str, Any]:
    return {
        "ok": True,
        "service": "hermes-api",
        "status": "healthy",
    }


@app.post("/route", response_model=RouteResponse)
def route_message(
    payload: RouteRequest,
    authorization: Optional[str] = Header(default=None),
) -> RouteResponse:
    verify_internal_token(authorization)

    result = detect_route(payload.message)

    return RouteResponse(
        ok=True,
        user_id=payload.user_id,
        channel=payload.channel or "unknown",
        reply_token=payload.reply_token,
        **result,
    )


@app.post("/select-file", response_model=SelectFileResponse)
def select_file(
    payload: SelectFileRequest,
    authorization: Optional[str] = Header(default=None),
) -> SelectFileResponse:
    verify_internal_token(authorization)

    allowed_candidates = [
        file for file in payload.candidates
        if file.permission != "admin_only"
    ]

    if not allowed_candidates:
        return SelectFileResponse(
            ok=True,
            selected_file_id=None,
            selected_file_name=None,
            need_approval=True,
            confidence=0.0,
            reason="No allowed file candidate found",
        )

    selected = allowed_candidates[0]

    return SelectFileResponse(
        ok=True,
        selected_file_id=selected.file_id,
        selected_file_name=selected.file_name or selected.title,
        need_approval=False,
        confidence=0.85,
        reason="Selected first allowed candidate. Replace this with LLM ranking later.",
    )
