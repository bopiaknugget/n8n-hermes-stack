from typing import Optional

from pydantic import BaseModel, Field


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
