# SOUL.md

## Project soul

This project is an automation stack for chatbot workflow control.

Primary goal:

```text
User asks something in LINE
→ n8n receives webhook
→ n8n calls Hermes API wrapper
→ Hermes decides route as structured JSON
→ n8n executes workflow safely
```

## Design principles

1. n8n is the workflow controller.
2. Hermes API wrapper is the route/decision service.
3. Hermes should not directly expose itself to the public internet.
4. File access must be controlled by backend/API, not by free-form LLM path access.
5. n8n should enforce the route, confidence threshold, permission, logging, and fallback.
6. Every response from Hermes must be structured JSON.
7. Never return local file paths to the user.
8. Use signed URLs or controlled file delivery when adding file API later.

## Current architecture

```text
LINE
→ Cloudflare Tunnel / NGINX
→ n8n container
→ http://hermes:3000/route
→ Hermes API wrapper
→ n8n Switch
```

## Internal service naming

- `hermes` comes from Docker Compose service name.
- `ai_net` is the internal Docker bridge network.
- n8n can call Hermes by service name because both containers are attached to `ai_net`.

## Security

Hermes is internal only:

```yaml
expose:
  - "3000"
```

Do not use this for Hermes unless needed:

```yaml
ports:
  - "3000:3000"
```

Use `HERMES_API_TOKEN` for internal API protection.

## Routing contract

Hermes `/route` should return:

```json
{
  "ok": true,
  "route": "get_file",
  "file_intent": "proposal",
  "keyword": "ขอไฟล์ proposal คอร์ส n8n",
  "confidence": 0.88,
  "need_clarification": false
}
```

Allowed route values:

```text
get_file
create_lead
ask_info
human_approval
unknown
```

## Confidence policy

Recommended n8n handling:

```text
confidence >= 0.85 → auto route
0.50 <= confidence < 0.85 → ask clarification or soft route
confidence < 0.50 → unknown / human review
```

For file delivery:

```text
public brochure/course info → confidence >= 0.75
proposal/price list → confidence >= 0.85
internal/private file → require permission or approval
```

## Future extension

Replace rule-based routing with:

```text
ThaiLLM / OpenAI-compatible API / official Hermes Agent / LiteLLM proxy
```

The wrapper must keep the same API contract so n8n workflow does not break.
