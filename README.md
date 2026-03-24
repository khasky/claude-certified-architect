# Everything you need to know to become a Claude Certified Architect

This repo is prep material for **Claude Certified Architect — Foundations**, Anthropic's first technical certification for solution architects who build production apps on Claude.

**Authoritative program facts (primary source):** Anthropic announced the certification with the [Claude Partner Network](https://www.anthropic.com/news/claude-partner-network) (March 12, 2026). The exam is described as a technical test for solution architects building production applications with Claude; it launched for partners first, with more role-based certs planned later. Registration and the current exam guide live in Anthropic Academy (Skilljar). At enrollment, use whatever you see there for format, duration, pricing, eligibility, and policies; those details can change.

- **Certification page (from Anthropic's announcement):** [Claude Certified Architect, Foundations — access request](https://anthropic.skilljar.com/claude-certified-architect-foundations-access-request)

---

## Who this is for

- Solution and application architects who own Claude integrations: APIs, agents, tools, and developer workflows (including Claude Code).
- Senior engineers stepping into architecture reviews for agentic systems, MCP, and structured LLM outputs.
- Partner practitioners studying for Foundations while aligning with Anthropic's partner enablement story.

The exam rewards design judgment (orchestration, tool boundaries, reliability, safe production habits), not memorizing a single SDK version.

---

## Exam snapshot (confirm in Anthropic Academy)

Marketing pages and third-party prep sites often repeat numbers: multiple-choice format, time limits, scaled passing scores. Treat those as rumors until they appear in your official exam guide or enrollment flow. When you register, check:

- Question style (multiple choice vs other item types), time allowed, and retake policy
- Whether scenario-based items are used and how they are weighted
- Closed-book / proctoring rules and what reference materials (if any) are allowed
- How NDA and certification branding rules apply

This repo stays focused on skills and architecture content that stays useful when policies shift.

---

## Content domains and study priorities

Official materials may label or weight domains differently. The table below matches commonly published themes for _Claude Certified Architect — Foundations_ and is a practical way to structure study. If your exam guide uses other names or percentages, reconcile against that.

| Domain | Topic                                  | Typical study priority                                                  |
| ------ | -------------------------------------- | ----------------------------------------------------------------------- |
| **1**  | Agentic architecture & orchestration   | High — loops, planners, multi-agent patterns, state, failure handling   |
| **2**  | Tool design & MCP integration          | High — tool contracts, errors, MCP servers, least privilege             |
| **3**  | Claude Code configuration & workflows  | High — `CLAUDE.md`, commands, hooks, CI patterns, batch/async workflows |
| **4**  | Prompt engineering & structured output | High — specs, few-shot, JSON/tool use, validation loops                 |
| **5**  | Context management & reliability       | Medium–High — long sessions, compaction, escalation, observability      |

---

## Scenario themes to practice (illustrative)

Prep communities often list six recurring scenario families (for example: support resolution agent, multi-agent research, structured extraction, developer productivity, CI/CD with Claude Code). Use them as practice stories so you can wire domains 1–5 together. Confirm which scenarios, if any, your official materials mention for the exam.

---

## How to use this repo

1. Read domains 1–5 in order. Later sections assume vocabulary from earlier ones (tools, MCP, sessions).
2. Cross-check operational details in [Anthropic documentation](https://docs.anthropic.com/) and [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code/overview); product behavior changes.
3. Run the examples under `examples/` so API shapes connect to the concepts (Messages API, tool use / structured outputs, cosine similarity for RAG-style designs).
4. Do the self-check questions at the end of each guide without peeking, then revisit weak spots.

### Suggested study sequence (example)

| Phase | Focus                 | Activities                                                                                        |
| ----- | --------------------- | ------------------------------------------------------------------------------------------------- |
| **1** | Agentic foundations   | Domain 1 guide; sketch an agent loop with explicit stop conditions and failure branches.          |
| **2** | Tools & MCP           | Domain 2 guide; design one MCP-backed tool with clear input schema and error taxonomy.            |
| **3** | Claude Code           | Domain 3 guide; write a minimal `CLAUDE.md` and one slash command for a repeatable team workflow. |
| **4** | Prompts & structure   | Domain 4 guide; implement JSON validation + retry on a toy task with the Messages API.            |
| **5** | Context & reliability | Domain 5 guide; list what must survive past 200k tokens and how you would catch regressions.      |
| **6** | Platform map          | `guides/06-anthropic-platform-primer.md`; drill which surface fits which scenario.                |
| **7** | Integration           | Walk one end-to-end design: user → orchestrator → subagents → tools → persistence → evaluation.   |

---

## Guide index

| Guide                                            | File                                                                                                   |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| Domain 1: Agentic architecture & orchestration   | [guides/01-agentic-architecture-orchestration.md](guides/01-agentic-architecture-orchestration.md)     |
| Domain 2: Tool design & MCP integration          | [guides/02-tool-design-mcp-integration.md](guides/02-tool-design-mcp-integration.md)                   |
| Domain 3: Claude Code configuration & workflows  | [guides/03-claude-code-configuration-workflows.md](guides/03-claude-code-configuration-workflows.md)   |
| Domain 4: Prompt engineering & structured output | [guides/04-prompt-engineering-structured-output.md](guides/04-prompt-engineering-structured-output.md) |
| Domain 5: Context management & reliability       | [guides/05-context-management-reliability.md](guides/05-context-management-reliability.md)             |
| Anthropic platform & APIs at a glance            | [guides/06-anthropic-platform-primer.md](guides/06-anthropic-platform-primer.md)                       |

---

## Code examples

| Example                                                                          | Description                                                                    |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| [examples/messages_api.py](examples/messages_api.py)                             | Messages API with tools off; system prompt, sampling params, token usage.      |
| [examples/structured_output_tool_use.py](examples/structured_output_tool_use.py) | Structured output via tool use (schema-shaped tool) and a parse/validate loop. |
| [examples/rag_similarity_concept.py](examples/rag_similarity_concept.py)         | Cosine similarity between vectors (retrieval ranking concept).                 |
| [examples/requirements.txt](examples/requirements.txt)                           | Python dependencies for the samples.                                           |

Examples expect an `ANTHROPIC_API_KEY` (or the env var your SDK uses) and a supported model id. Swap in model names that your account and region actually expose.

---

## Official and primary resources

- [Claude Partner Network announcement](https://www.anthropic.com/news/claude-partner-network) — certification introduction (primary source for launch context).
- [Claude Certified Architect, Foundations — Anthropic Academy](https://anthropic.skilljar.com/claude-certified-architect-foundations-access-request) — enrollment and academy-hosted materials (authoritative for exam logistics).
- [Anthropic API documentation](https://docs.anthropic.com/en/api/getting-started) — Messages API, tools, batches, and safety settings.
- [Claude Code overview](https://docs.anthropic.com/en/docs/claude-code/overview) — installation, `CLAUDE.md`, hooks, MCP, CI integrations.
- [Model Context Protocol (MCP)](https://docs.anthropic.com/en/docs/mcp) — connecting models to external tools and data.
- [Claude on AWS (Amazon Bedrock)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages.html) — when your architecture runs Claude through Bedrock instead of first-party API.

---

## Disclaimer

This guide is educational and not affiliated with Anthropic. Exam content, eligibility, and product behavior change; verify certification details in Anthropic Academy and product docs before you schedule a test or design production systems.
