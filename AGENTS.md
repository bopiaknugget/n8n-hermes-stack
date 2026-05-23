# AGENTS.md

## Role

You are maintaining a VPS-based automation stack for n8n + Hermes API wrapper.

## Rules

- Keep n8n as workflow controller.
- Keep Hermes private inside Docker network.
- Do not expose Hermes with `ports` unless explicitly requested.
- Use `expose` for internal-only services.
- Use `http://hermes:3000` from n8n, not `localhost`.
- Keep `N8N_ENCRYPTION_KEY` stable after credentials are created.
- Do not commit `.env`.

## File map

```text
docker-compose.yml
  Main service orchestration.

.env.example
  Template for secrets and environment.

hermes-api/app/main.py
  FastAPI entrypoint.

hermes-api/app/routers/hermes.py
  HTTP endpoints.

hermes-api/app/services/routing_service.py
  Route detection logic.

hermes-api/app/services/file_selection_service.py
  File candidate selection logic.

hermes-api/app/core/config.py
  Environment config.

hermes-api/app/schemas/*.py
  Pydantic request/response contracts.
```

## Development task rules

When changing route output, update:

1. `app/schemas/route.py`
2. `app/services/routing_service.py`
3. `docs/n8n-http-request.md`
4. README examples

## Production warning

Do not replace:

```yaml
ports:
  - "127.0.0.1:5678:5678"
```

with public:

```yaml
ports:
  - "5678:5678"
```

unless reverse proxy and firewall are already handled.
