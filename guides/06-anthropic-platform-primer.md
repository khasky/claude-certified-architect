# Anthropic platform & APIs at a glance

This primer maps surfaces (API, Claude Code, Bedrock) to exam-style mental models. It is a shortcut, not a substitute for [official documentation](https://docs.anthropic.com/).

---

## Core surfaces

| Surface                      | Role                                                                                         |
| ---------------------------- | -------------------------------------------------------------------------------------------- |
| **Anthropic API (Messages)** | First-party HTTP API for `messages.create` with tools, streaming, PDFs (where supported).    |
| **Claude Code**              | Agentic development tool: repo-aware edits, terminal, MCP, CI integrations.                  |
| **Amazon Bedrock**           | Managed Claude inside AWS accounts; IAM/VPC integration; common enterprise procurement path. |
| **Google Cloud / Vertex**    | Another cloud distribution channel for Claude (enterprise patterns).                         |
| **Microsoft Azure**          | Another cloud distribution channel (availability varies by region/product).                  |

The [Claude Partner Network announcement](https://www.anthropic.com/news/claude-partner-network) mentions multi-cloud availability. That is useful context for where architecture may run; it is not a certification blueprint by itself.

---

## Messages API concepts

| Concept           | One-line role                                                                     |
| ----------------- | --------------------------------------------------------------------------------- |
| **Model id**      | Selects capability tier and context limits; names change over time—check console. |
| **System prompt** | Stable instructions; keep separate from user payloads when possible.              |
| **Messages**      | Conversation as roles (`user`, `assistant`) with content blocks.                  |
| **Tool use**      | Model requests a tool invocation; you execute and return `tool_result` blocks.    |
| **Streaming**     | SSE chunks for UX responsiveness; still aggregate for logging as needed.          |
| **Batches**       | Async bulk processing for offline workloads—see current Message Batches docs.     |

---

## Claude Code concepts

| Concept               | Role                                                                 |
| --------------------- | -------------------------------------------------------------------- |
| **`CLAUDE.md`**       | Persistent project instructions and conventions.                     |
| **Commands / skills** | Repeatable workflows (`/…`).                                         |
| **Hooks**             | Shell automation around events.                                      |
| **MCP**               | Connect external systems (tickets, docs, APIs) via protocol servers. |
| **Sub-agents**        | Parallel delegated workstreams inside a session.                     |

---

## MCP concepts

| Concept       | Role                                                 |
| ------------- | ---------------------------------------------------- |
| **Tool**      | Callable function exposed to the client with schema. |
| **Resource**  | Readable URI-addressed content.                      |
| **Transport** | stdio vs remote HTTP—deployment decision.            |

---

## Security building blocks (platform-agnostic)

| Control              | Typical exam angle                                              |
| -------------------- | --------------------------------------------------------------- |
| **API keys / IAM**   | Separate dev/prod keys; rotate; never commit.                   |
| **Tenant isolation** | Partition data and tool targets per customer.                   |
| **Audit logs**       | Who invoked tools, when, with what args (redacted).             |
| **Allowlists**       | Domains, repos, and commands agents may touch.                  |
| **Output policies**  | PII redaction, blocked topics (implement with care and review). |

---

## How to study integrations for the architect exam

1. Match pattern to scenario: tool use for extraction; MCP for enterprise knowledge; batches for offline enrichment.
2. Know failure modes: unbounded loops, tool injection, leaky tool results, summarization loss.
3. Know Claude Code ops: `CLAUDE.md`, hooks, CI patterns, review habits.

---

## Official links

- [Anthropic API documentation](https://docs.anthropic.com/en/api/getting-started)
- [Claude Code overview](https://docs.anthropic.com/en/docs/claude-code/overview)
- [MCP](https://docs.anthropic.com/en/docs/mcp)
- [Claude Certified Architect — Foundations (Academy)](https://anthropic.skilljar.com/claude-certified-architect-foundations-access-request)
