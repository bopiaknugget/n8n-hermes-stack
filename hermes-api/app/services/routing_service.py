from typing import Any

from app.core.config import settings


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
            "confidence": settings.route_confidence_file,
            "need_clarification": False,
        }

    if has_lead_intent:
        return {
            "route": "create_lead",
            "lead_intent": "course_interest",
            "keyword": message,
            "confidence": settings.route_confidence_lead,
            "need_clarification": False,
        }

    return {
        "route": "ask_info",
        "reply_text": "ขอรายละเอียดเพิ่มเติมได้ครับ",
        "confidence": settings.route_confidence_info,
        "need_clarification": True,
    }
