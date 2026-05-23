# Hostinger deployment

Recommended deployment method:

```text
Hostinger VPS
→ Docker Manager or SSH
→ Docker Compose project
→ n8n + hermes in same compose file
```

## Steps by SSH

```bash
unzip n8n-hermes-stack-complete.zip
cd n8n-hermes-stack-complete
cp .env.example .env
nano .env
docker compose up -d --build
```

## Test

```bash
docker compose ps
docker compose logs -f hermes
docker exec -it n8n sh
wget -qO- http://hermes:3000/health
```

## Important

For current Cloudflare Tunnel setup, n8n is bound to localhost:

```yaml
ports:
  - "127.0.0.1:5678:5678"
```

This is intentional.
