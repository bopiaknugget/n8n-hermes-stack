from app.schemas.file_selection import SelectFileRequest, SelectFileResponse


def select_file_from_candidates(payload: SelectFileRequest) -> SelectFileResponse:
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

    # Mock logic for now:
    # Later replace this with ThaiLLM / official Hermes / ranking logic.
    selected = allowed_candidates[0]

    return SelectFileResponse(
        ok=True,
        selected_file_id=selected.file_id,
        selected_file_name=selected.file_name or selected.title,
        need_approval=False,
        confidence=0.85,
        reason="Selected first allowed candidate. Replace this with LLM ranking later.",
    )
