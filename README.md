# n8n + Hermes API Wrapper Stack

This project is a production-friendly starter stack for:

```text
LINE / Webhook
→ n8n
→ http://hermes:3000/route
→ Python FastAPI Hermes API wrapper
→ n8n Switch / IF
→ File API / ThaiLLM / Supabase / Google Sheet
```

## Important concept

`hermes` is the Docker Compose service name.

From n8n, use:

```text
http://hermes:3000/route
```

This only works because `n8n` and `hermes` are in the same Docker network: `ai_net`.

## Setup

```bash
cp .env.example .env
docker compose up -d --build
```

## Health check

```bash
docker exec -it n8n sh
wget -qO- http://hermes:3000/health
```

Expected:

```json
{"ok":true,"service":"hermes-api","status":"healthy"}
```

## n8n HTTP Request node

Method:

```text
POST
```

URL:

```text
http://hermes:3000/route
```

Headers:

```json
{
  "Authorization": "Bearer CHANGE_THIS_INTERNAL_HERMES_TOKEN",
  "Content-Type": "application/json"
}
```

Body for LINE webhook:

```json
{
  "user_id": "={{ $json.body.events[0].source.userId }}",
  "reply_token": "={{ $json.body.events[0].replyToken }}",
  "message": "={{ $json.body.events[0].message.text }}",
  "channel": "line"
}
```

## Endpoint summary

```text
GET  /health
POST /route
POST /select-file
```

## Current state

This package is a Python/FastAPI wrapper with rule-based routing.

It does not yet call official Hermes Agent or ThaiLLM directly.  
Later you can replace `app/services/routing_service.py` with a real LLM or Hermes call.
