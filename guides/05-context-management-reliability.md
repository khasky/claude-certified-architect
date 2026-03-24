# Domain 5: Context management & reliability

Long-horizon tasks fail when context fills up, important facts vanish, or errors stack without anyone noticing. This guide covers window economics, memory patterns, escalation, observability, and safe failure behavior for production Claude systems.

---

## 5.1 Context windows and why they matter

Current Claude models support large context windows (see model cards for exact limits). Even so:

- Cost scales with tokens in + tokens out.
- Attention quality can suffer on noisy or very long prompts ("lost in the middle" is a known issue; mitigate with structure and retrieval).
- Secrets pasted into long threads are harder to spot.

Treat context as a budget with explicit allocation (system vs RAG vs tool traces).

---

## 5.2 What to preserve across turns

Persist externally (database / object store), not only "in chat," for:

- Authorization context (tenant, role, ticket id)
- Business state machines (order status)
- Tool audit logs and idempotency keys
- User preferences that must survive session restarts

Keep in the prompt only what you need now, not the full history of every attempt.

---

## 5.3 Compaction, summarization, and memory products

Strategies when conversations grow:

| Strategy              | Idea                             | Risk                                          |
| --------------------- | -------------------------------- | --------------------------------------------- |
| **Rolling summary**   | Summarize older turns            | summary drops details; wrong facts get frozen |
| **Structured memory** | Extract key facts into DB fields | extraction errors                             |
| **RAG refresh**       | Re-fetch canonical docs          | stale index if ingestion lags                 |

For Claude Code, features like auto memory and `CLAUDE.md` cut down repeated explanations; mirror that in your apps with explicit memory stores.

---

## 5.4 Reliability patterns

### Timeouts and partial results

- Per-tool timeouts; return structured partial failure to the model.
- End-to-end deadlines for user-facing requests.

### Retries

- Blind retries only for idempotent tools.
- Exponential backoff on rate limits; surface `retry_after` when APIs provide it.

### Circuit breakers

Stop calling a failing dependency after a threshold; degrade gracefully ("support is unavailable—here's a ticket draft").

---

## 5.5 Uncertainty and escalation

Teach the model to:

- Ask clarifying questions when inputs are ambiguous.
- Refuse when policy requires human approval (refunds, medical, legal).
- Emit confidence cues carefully: calibration is hard; prefer evidence (citations) over fake precision.

Human-in-the-loop is a feature for high-stakes workflows, not a flaw.

---

## 5.6 Error propagation in agentic stacks

Errors compound across layers. Standardize:

- Error taxonomy (`USER_INPUT`, `TOOL_TIMEOUT`, `AUTHZ_DENIED`, `MODEL_PARSE`).
- User-facing vs internal messages (never leak stack traces).
- Correlation ids across logs for one user request.

---

## 5.7 Observability

Instrument:

- Latency per model call and per tool
- Token usage by feature and tenant
- Tool failure rates and top error codes
- Safety triggers (policy blocks, injection attempts)

Dashboards should answer what broke, for whom, after which deploy.

---

## 5.8 Security and abuse (cross-cutting essentials)

Even if the exam stresses reliability, production architects still need:

- Prompt injection via untrusted documents in RAG
- Tool exfiltration paths (email, HTTP callbacks)
- Least privilege on MCP tools

Mitigations: content isolation, allowlists, human approval for destructive tools, output filtering where appropriate.

---

## Sample exam-style prompts (conceptual)

1. Your summarization step drops a compliance disclaimer. How do you redesign memory so non-negotiable text is never summarized away?
2. What metrics prove an agent got less reliable after a model upgrade?
3. When is "I don't know" the best answer?

---

## Quick self-check

1. List three items you would never rely on the model to remember without external persistence.
2. Describe a circuit breaker policy for a flaky internal REST tool.
3. Explain correlation ids to a junior engineer in two sentences.

---

## Further reading

- [Claude Code memory](https://code.claude.com/docs/en/memory.md)
- [Mitigate jailbreaks and prompt injections](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks)
- [Streaming Messages](https://platform.claude.com/docs/en/build-with-claude/streaming) for latency-sensitive UX
