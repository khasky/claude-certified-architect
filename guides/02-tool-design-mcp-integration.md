# Domain 2: Tool design & MCP integration

Tools turn language into action: querying systems of record, changing state, or fetching fresh facts. MCP (Model Context Protocol) is how many apps expose resources, tools, and prompts to model clients in a consistent way. This guide is about clear contracts, safe execution, and integrations you can actually run in prod.

---

## 2.1 What makes a good tool (API design for LLMs)

Models behave better when tools are:

- **Narrow** — one clear job per tool (avoid "do everything" endpoints).
- **Explicit** — parameter names and descriptions that spell out units, time zones, and IDs.
- **Deterministic where possible** — same args, same observable behavior (unless you intentionally randomize).
- **Structured in / structured out** — JSON schema or equivalent; avoid ambiguous prose in required fields.

### Error handling that helps the model recover

Return machine-readable errors:

```json
{
  "ok": false,
  "error_code": "TICKET_NOT_FOUND",
  "message": "No ticket with id 48291 in project ACME",
  "hint": "Use search_tickets with customer email"
}
```

Do not send stack traces to the model in production (log them server-side).

### Authorization model

The model proposes intent; your server enforces permission:

- Bind every tool call to an authenticated principal (user, service account, partner tenant).
- Reject arguments that reference resources outside that principal's scope before execution.

---

## 2.2 Tool use vs MCP (mental model)

| Layer                  | Role                                                                                                         |
| ---------------------- | ------------------------------------------------------------------------------------------------------------ |
| **Anthropic tool use** | Messages API feature where the model emits `tool_use` blocks; your app runs tools and returns `tool_result`. |
| **MCP**                | Protocol for exposing tools/resources to clients (including Claude Code) in a consistent way.                |
| **Your backend**       | Owns business logic, authz, rate limits, auditing, and mapping MCP tool names to internal APIs.              |

You can use both: MCP for developer ergonomics in Claude Code, and direct tool definitions in a custom server for your product API.

---

## 2.3 MCP fundamentals (what architects should know)

MCP servers can expose:

- **Tools** — callable functions with schemas.
- **Resources** — readable data (files, URLs, records) with URIs.
- **Prompts** — reusable templates (where the client supports them).

Transport options include stdio (local processes) and HTTP/SSE (remote). Pick based on deployment: local dev vs shared service.

### Security considerations

- Treat MCP like any other integration surface: authenticate clients, scope filesystem access, avoid arbitrary shell execution without sandboxing.
- Name data exfiltration risks explicitly: a model asked to "email all files" can chain tools; enforce policy at execution time.

---

## 2.4 Distributing tools across agents

Rules of thumb:

- **Shared core tools** — logging, search, read-only CRM.
- **Specialist-only tools** — destructive actions (refunds) only on the "payments" agent role.
- **Version tools** — when schemas change, keep backward compatibility or use explicit versioning (`create_ticket_v2`).

Avoid dumping 100 tools in one flat list: use namespacing, router prompts, or intent classifiers to cut tool-selection mistakes.

---

## 2.5 Claude "built-in" capabilities vs your tools

Product documentation moves; always check current docs. In general:

- First-party surfaces (Claude Code, Claude apps) may bundle browsing, filesystem, or repo work under product-specific policies.
- Your API integration should still use least privilege and auditing even when the demo makes everything look effortless.

---

## 2.6 Testing tools before production

- Contract tests on schemas (reject unknown fields; validate ranges).
- Adversarial args (SQL-ish strings, path traversal attempts, oversize payloads).
- Latency budgets per tool; fail fast with errors the model can act on.

---

## Sample exam-style prompts (conceptual)

1. A tool returns a 500 HTML page as text to the model. What should you change?
2. Why is a narrower tool surface often more reliable than a generic SQL tool?
3. Where should tenant isolation be enforced in an MCP-backed architecture?

---

## Quick self-check

1. Write a JSON error object for "rate limited" that includes a `retry_after` hint.
2. Explain one risk of exposing email-sending as a tool without constraints.
3. Compare stdio MCP vs remote MCP for a 500-person company's internal wiki integration.

---

## Further reading

- [MCP documentation](https://docs.anthropic.com/en/docs/mcp)
- [Tool use (Anthropic API)](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)
- [Claude Code MCP integration](https://docs.anthropic.com/en/docs/claude-code/overview) (overview links MCP section)
