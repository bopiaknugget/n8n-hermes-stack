from typing import Optional

from fastapi import HTTPException

from app.core.config import settings


def verify_internal_token(authorization: Optional[str]) -> None:
    """
    Optional internal token check.
    If HERMES_API_TOKEN is empty, token check is disabled.
    """
    if not settings.hermes_api_token:
        return

    expected = f"Bearer {settings.hermes_api_token}"

    if authorization != expected:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized",
        )
