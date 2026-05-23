# Architecture

## Current flow

```text
LINE Message
→ LINE Webhook
→ Cloudflare Tunnel / NGINX 443
→ n8n Webhook Node
→ HTTP Request Node
→ http://hermes:3000/route
→ n8n Switch Node
```

## Why Docker Compose

Docker Compose lets n8n and Hermes share an internal bridge network.

```text
n8n container
→ ai_net
→ hermes container
```

Because the service is named `hermes`, Docker DNS resolves:

```text
http://hermes:3000
```

## Public vs private

Public:

```text
n8n webhook URL
```

Private:

```text
hermes:3000
future file-api:4000
postgres:5432
```
