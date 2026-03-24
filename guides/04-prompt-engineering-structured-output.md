# Domain 4: Prompt engineering & structured output

Production systems need repeatable instructions, grounding, and outputs you can verify in code. This guide covers prompt design, few-shot discipline, tool use for structure, and validation loops. Most teams under-invest here until something breaks in prod.

---

## 4.1 Prompting foundations (what still matters)

### Roles and structure

A strong prompt usually separates:

- **System** — stable policy, tone, safety constraints, tool usage rules.
- **User / task** — the specific request, inputs, and acceptance criteria.
- **Optional context** — retrieved docs, JSON blobs, prior turns (watch token cost).

### Clarity beats cleverness

- State success criteria explicitly ("output must cite source ids").
- Specify format (markdown table vs JSON) and what to do on missing data ("return `null` and list assumptions").

---

## 4.2 Few-shot and in-context learning

**Zero-shot** — fastest to iterate; weaker on niche formats.

**Few-shot** — include 2–5 diverse examples covering edge cases (empty input, conflicting instructions, "unknown").

**Failure modes**

- Overfitting to examples — model copies incidental wording.
- Too many examples — burns context; keep sets small and curated.

---

## 4.3 Chain-of-thought (CoT) and reasoning visibility

Asking the model to show reasoning can lift accuracy on complex tasks at the cost of tokens and sometimes overconfidence.

Practical guidance:

- For customer-facing answers, split internal reasoning from user-visible content.
- For high-stakes decisions, add a critic or second pass ("list weaknesses in your previous answer").

---

## 4.4 Structured output strategies

| Strategy                           | When to use        | Notes                                                    |
| ---------------------------------- | ------------------ | -------------------------------------------------------- |
| **JSON in prose**                  | Quick prototypes   | fragile; validate strictly                               |
| **Tool use / function calling**    | Production schemas | strongest enforcement when paired with server validation |
| **Grammar / constrained decoding** | When supported     | reduces invalid tokens (availability varies by stack)    |

### JSON reliability tactics

- Put a schema in the prompt (field names, types, nullability).
- Forbid extra commentary outside JSON when you parse programmatically.
- Run a parser; on failure, retry with the error message (see example `structured_output_tool_use.py`).

---

## 4.5 Tool use as the typed interface

In the Messages API, defining a tool with a JSON Schema-like input is the usual way to get structured intent from the model.

Patterns:

- `extract_entities` tool returning structured fields for downstream code.
- `classify_intent` tool for routing to different handlers.

Always validate tool arguments server-side.

---

## 4.6 Multi-pass review strategies

Common production pattern:

1. Draft answer or structured object.
2. Validate against schema / business rules.
3. If invalid: repair pass with the validation errors included.
4. Optional safety pass for policy (PII, disallowed claims).

Cap retry count to avoid runaway loops.

---

## 4.7 Sampling parameters (high level)

| Parameter             | Effect                                             |
| --------------------- | -------------------------------------------------- |
| **Temperature**       | Higher → more diverse; lower → more deterministic. |
| **Top-p**             | Nucleus sampling; narrows token choices.           |
| **Max output tokens** | Hard cap on length/cost; may truncate.             |

Exam-style intuition: extraction and tooling often use lower temperature; brainstorming uses higher.

---

## 4.8 Evaluation of prompts

Version prompts like code (`prompts/extract_entities/v3.md`). Track:

- Parse success rate
- Task accuracy on a frozen eval set
- Regression tests when models update

---

## Sample exam-style prompts (conceptual)

1. Why is "return JSON" alone weaker than "return JSON matching this schema" plus tool use?
2. Describe a two-pass workflow for reducing hallucinated citations in RAG.
3. When would you increase temperature for a classification task? When decrease?

---

## Quick self-check

1. Write a minimal system prompt for a tool-using agent that must refuse to guess missing numeric fields.
2. Explain schema validation + retry in three bullets.
3. Name two costs of chain-of-thought in production.

---

## Further reading

- [Build with Claude (docs hub)](https://docs.anthropic.com/en/docs/build-with-claude/overview)
- [Tool use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use)
- [Messages API reference](https://docs.anthropic.com/en/api/messages)
