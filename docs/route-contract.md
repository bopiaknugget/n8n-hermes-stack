# Route contract

## POST /route

Request:

```json
{
  "user_id": "Uxxxx",
  "reply_token": "reply-token",
  "message": "ขอไฟล์ proposal คอร์ส n8n",
  "channel": "line"
}
```

Response:

```json
{
  "ok": true,
  "user_id": "Uxxxx",
  "channel": "line",
  "reply_token": "reply-token",
  "route": "get_file",
  "confidence": 0.88,
  "keyword": "ขอไฟล์ proposal คอร์ส n8n",
  "file_intent": "proposal",
  "lead_intent": null,
  "reply_text": null,
  "need_clarification": false
}
```

## POST /select-file

Request:

```json
{
  "message": "ขอ proposal สำหรับ SME",
  "candidates": [
    {
      "file_id": "file_001",
      "file_name": "n8n-sme-proposal.pdf",
      "permission": "public"
    }
  ]
}
```

Response:

```json
{
  "ok": true,
  "selected_file_id": "file_001",
  "selected_file_name": "n8n-sme-proposal.pdf",
  "need_approval": false,
  "confidence": 0.85,
  "reason": "Selected first allowed candidate. Replace this with LLM ranking later."
}
```
