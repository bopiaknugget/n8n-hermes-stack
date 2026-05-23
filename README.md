# n8n + Hermes API Wrapper Stack

This package runs:

```text
LINE / Webhook
→ n8n
→ http://hermes:3000/route
→ Python FastAPI Hermes API wrapper
```

## Structure

```text
n8n-hermes-stack/
├─ docker-compose.yml
├─ .env.example
├─ .gitignore
├─ README.md
└─ hermes-api/
   ├─ Dockerfile
   ├─ requirements.txt
   ├─ main.py
   └─ .dockerignore
```

## Setup

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` values:

```env
N8N_DOMAIN=your-domain-or-cloudflare-url
N8N_PUBLIC_URL=https://your-domain-or-cloudflare-url/
N8N_ENCRYPTION_KEY=your-fixed-n8n-key
HERMES_API_TOKEN=your-internal-token
```

Start:

```bash
docker compose up -d --build
```

Check logs:

```bash
docker compose logs -f n8n
docker compose logs -f hermes
```

Test from inside n8n container:

```bash
docker exec -it n8n sh
wget -qO- http://hermes:3000/health
```

Expected response:

```json
{"ok":true,"service":"hermes-api","status":"healthy"}
```

## n8n HTTP Request Node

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

Body example for LINE webhook:

```json
{
  "user_id": "={{ $json.body.events[0].source.userId }}",
  "reply_token": "={{ $json.body.events[0].replyToken }}",
  "message": "={{ $json.body.events[0].message.text }}",
  "channel": "line"
}
```

## Notes

- `hermes` is the Docker Compose service name.
- `http://hermes:3000` works only inside the Docker network.
- Hermes uses `expose`, not `ports`, so it is not public.
- n8n is bound to `127.0.0.1:5678`, expecting Cloudflare Tunnel or NGINX to expose it externally.
