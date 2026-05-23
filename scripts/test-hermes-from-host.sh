#!/usr/bin/env sh
set -eu

TOKEN="${HERMES_API_TOKEN:-CHANGE_THIS_INTERNAL_HERMES_TOKEN}"

curl -sS -X POST "http://127.0.0.1:3000/route" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test-user",
    "channel": "local",
    "message": "ขอไฟล์ proposal คอร์ส n8n"
  }' | python -m json.tool
