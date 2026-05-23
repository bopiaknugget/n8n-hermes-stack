# CLAUDE.md

## Context for Claude Code / AI coding agents

This repository is a starter stack for a LINE/n8n automation system.

Current objective:

```text
n8n calls a private Python service named hermes at http://hermes:3000/route
```

The Python service is currently rule-based and should later be replaced or extended with:

- official Hermes Agent
- ThaiLLM API
- OpenAI-compatible API
- LiteLLM proxy
- custom file ranking logic

## Important constraints

- Preserve API compatibility for n8n.
- Do not expose Hermes publicly.
- Do not break Docker Compose service name `hermes`.
- Maintain `/health`, `/route`, and `/select-file`.
- Keep structured JSON responses.

## Expected response from /route

```json
{
  "ok": true,
  "route": "get_file",
  "file_intent": "proposal",
  "keyword": "user message",
  "confidence": 0.88,
  "need_clarification": false
}
```

## Good first improvements

1. Add ThaiLLM client in `app/services/llm_client.py`.
2. Add JSON schema validation for LLM output.
3. Add route confidence thresholding.
4. Add candidate file ranking for `/select-file`.
5. Add logging middleware.
