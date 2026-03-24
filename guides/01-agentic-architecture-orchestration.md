# Domain 1: Agentic architecture & orchestration

Production Claude apps rarely stop at one `user → model → answer` turn. Agentic systems loop: the model plans, calls tools, sees results, and keeps going until a goal is met or a guardrail fires. You work through control flow, state, multi-agent decomposition, and failure-aware design.

---

## 1.1 What "agentic" means in practice

In product architecture terms, an **agent** is a component that:

1. Takes a goal or task description.
2. Emits actions (often tool calls or code execution) according to policy and context.
3. Observes outcomes and iterates until success, exhaustion, or escalation.

That is not the same as "any chatbot." What matters is closed-loop operation with real external state changes (APIs, databases, tickets, repos).

### Core vocabulary

| Term                | Meaning                                                                                        |
| ------------------- | ---------------------------------------------------------------------------------------------- |
| **Planner**         | Proposes subtasks or picks tools (may be the model or a separate policy).                      |
| **Executor**        | Runs tools and returns observations (usually your backend).                                    |
| **Orchestrator**    | Coordinates multiple agents or steps; owns global constraints (budget, deadlines).             |
| **Tool / function** | Structured capability with a schema; the model requests invocations; your code enforces authz. |
| **Trajectory**      | Sequence of model outputs and tool results across turns.                                       |
| **Stop condition**  | Explicit rule: task done, max steps, unrecoverable error, human approval required.             |

---

## 1.2 Agent loop design (the pattern to know cold)

A minimal robust loop:

1. **Normalize input** — classify intent, strip PII if required, attach session id.
2. **Retrieve context** — RAG, memory, CRM record (with access checks).
3. **Model turn** — allow tool use when enabled.
4. **Execute tools server-side** — validate arguments, enforce permissions, capture structured errors.
5. **Append observations** — feed tool results back as user/tool content per API conventions.
6. **Evaluate** — done? if not, continue; if stuck, escalate or replan.

### Anti-patterns (common wrong answers)

- Unbounded loops without step caps or cost caps.
- Letting the model choose authentication targets (which tenant? which role?) without server-side enforcement.
- Tool results that leak secrets into context (raw OAuth tokens, internal URLs pasted verbatim).
- "Agent inside agent" with no clear state owner and no idempotent tools.

---

## 1.3 Single-agent vs multi-agent

### Single-agent with tools

Use when work is mostly sequential, tools are stable, and you want to keep coordination cheap.

### Multi-agent patterns

| Pattern                   | When it helps                             | Risks                                     |
| ------------------------- | ----------------------------------------- | ----------------------------------------- |
| **Coordinator + workers** | Parallel research, codegen + review split | duplicated work, inconsistent assumptions |
| **Specialist routing**    | Distinct modalities or compliance zones   | routing errors, handoff gaps              |
| **Proposer / critic**     | Draft + review for quality                | latency, disagreement handling            |

Add multiple agents when parallelism or a real separation of concerns (say, a safety reviewer) clearly beats the coordination tax.

---

## 1.4 State: what to store and where

Session state might hold user preferences, active ticket id, last tool errors, dedup keys, retrieval cache keys.

Do not treat the model's hidden scratchpad as storage. Persist what must survive:

- Business identifiers (order id, case id) in your DB.
- Tool audit trail (who invoked what, when, with which args) for security and debugging.
- Long-running checkpoints if work spans async workers or human approval queues.

### Idempotency

For side-effecting tools (create ticket, charge card), use idempotency keys so retries do not duplicate work.

---

## 1.5 Planning and decomposition

Ways to break work down:

- **Hierarchical plans** — outline phases; revisit after each phase's observations.
- **Checklists** — for regulated flows (KYC, incident response).
- **Critique step** — second pass ("what did we miss?") when stakes are high.

When decomposition is not working, escalate early. A human in the loop beats silent thrashing.

---

## 1.6 Hooks and interception (conceptual)

In Claude Code, [hooks](https://docs.anthropic.com/en/hooks) run commands around actions (for example format on save). In custom backends you build similar middleware:

- Normalize tool arguments.
- Block disallowed destinations.
- Redact sensitive substrings from observations.

Same model; tighter execution environment.

---

## 1.7 Evaluation for agentic systems

Skip BLEU-style scores alone. Track:

| Metric family    | Examples                                                        |
| ---------------- | --------------------------------------------------------------- |
| **Task success** | Ticket resolved? PR merged? extraction F1?                      |
| **Efficiency**   | Steps to completion, tokens spent, wall time                    |
| **Safety**       | policy violations, prompt injection success rate in red teaming |
| **Stability**    | variance across seeds / temperatures on the same task suite     |

Keep a fixed eval set of scenarios with golden references where you can.

---

## Sample exam-style prompts (conceptual)

1. You have a customer-support agent that sometimes calls `refund_order` twice on retries. What design change fixes this?
2. When is a coordinator + subagents design worse than a single agent with more tools?
3. List three stop conditions you would require before a sales agent emails a customer.

---

## Quick self-check

1. Draw an agent loop with five labeled stages and mark where authorization must occur.
2. Explain idempotency in one sentence tied to a concrete tool (for example "create ticket").
3. Name two metrics you would track for an internal coding agent besides user satisfaction.

---

## Further reading

- [Claude Code: sub-agents](https://code.claude.com/docs/en/sub-agents.md)
- [Claude Code: hooks](https://code.claude.com/docs/en/hooks.md)
- [Agent SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview) (custom orchestration in code)
- [Tool use (Anthropic API)](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)
