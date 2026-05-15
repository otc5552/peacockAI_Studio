# Distributed AI Coding Agent — Architecture

## 1. Goals

Enable a **mobile client** to drive a **local laptop runtime** that can read projects, edit files, run terminals, build artifacts, stream logs, retry failures, and return downloadable outputs — with auditability and sandboxing.

## 2. Layered Design (why this split)

| Layer | Responsibility | Rationale |
|-------|----------------|-----------|
| **Mobile (Flutter)** | UX, chat, sessions, downloads | Thin client; no secrets; resilient offline messaging via reconnect |
| **Gateway (FastAPI)** | REST + auth hooks + artifact URLs | Standard HTTP caching, file downloads, mobile-friendly |
| **WebSocket Hub** | Streaming events (thinking, logs, tokens, status) | Bidirectional low-latency; avoids polling |
| **Task Queue** | Serialize AI/build/shell work | Prevents overlapping builds; enables retries and priorities |
| **Agent Runtime** | Plan → act → observe → repair loop | Single orchestration brain; swappable strategies |
| **Execution Layer** | Terminal, FS, Git, builders | Sandboxed; same interfaces for every stack |
| **Provider Router** | OpenRouter, Claude, Gemini, Ollama, … | Model-specific adapters behind one interface |

Modularity: each layer depends only on **contracts** (schemas + protocols), not concrete vendors.

## 3. Event Protocol (WebSocket)

All messages are JSON envelopes:

```json
{
  "v": 1,
  "channel": "task | session | system",
  "type": "thinking | log | build | status | chunk | artifact | error",
  "task_id": "uuid",
  "session_id": "uuid",
  "payload": {}
}
```

This keeps Flutter and future web clients aligned without protocol forks.

## 4. Task Model

- **Task**: atomic unit of work (user prompt + optional project root + constraints).
- **Session**: conversation scope; many tasks; persisted messages for replay.
- **Artifacts**: build outputs registered with MIME type and path; exposed via signed URLs or token query (Phase 1: path under managed `artifacts/` dir).

## 5. Security Model

- **Workspace jail**: all FS ops rooted at configured `AGENT_WORKSPACE_ROOT`.
- **Command policy**: blocklist (`rm -rf`, fork bombs, raw `curl | sh`) + optional **approve_sensitive** flag on task (mobile must confirm for destructive ops — wired in later phases).
- **Audit**: append-only task logs stored in SQLite.

## 6. Provider Router (multi-model)

Tasks carry `preferred_provider` / `task_kind` (code vs reasoning vs cheap). Router scores candidates (latency, cost, capability) — Phase 1 implements registration + fallback order; scoring expands later.

## 7. Repository Layout

```
agent_platform/     # New gateway-oriented backend core
backend/            # Legacy Peacock routes (models, tools) — merged into one app
mobile_app/         # Flutter shell (Phase 1 scaffold)
```

## 8. Evolution Path

1. **Phase 1 (current):** REST v1 + WS hub + queue + runtime skeleton + SQLite persistence + Flutter scaffold.
2. **Phase 2:** Full provider adapters + tool calling JSON schema + git/build matrix.
3. **Phase 3:** Mobile approvals UI + artifact signing + metrics dashboard polish.
