from typing import Optional

from fastapi import APIRouter, Header

from app.core.security import verify_internal_token
from app.schemas.file_selection import SelectFileRequest, SelectFileResponse
from app.schemas.route import RouteRequest, RouteResponse
from app.services.file_selection_service import select_file_from_candidates
from app.services.routing_service import detect_route


router = APIRouter()


@router.post("/route", response_model=RouteResponse)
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


@router.post("/select-file", response_model=SelectFileResponse)
def select_file(
    payload: SelectFileRequest,
    authorization: Optional[str] = Header(default=None),
) -> SelectFileResponse:
    verify_internal_token(authorization)

    return select_file_from_candidates(payload)
