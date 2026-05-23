from app.services.routing_service import detect_route


def test_file_route():
    result = detect_route("ขอไฟล์ proposal คอร์ส n8n")
    assert result["route"] == "get_file"
    assert result["file_intent"] == "proposal"


def test_lead_route():
    result = detect_route("สนใจสมัครคอร์ส")
    assert result["route"] == "create_lead"
