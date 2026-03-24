# Domain 3: Claude Code configuration & workflows

Claude Code is Anthropic's agentic coding product: it reads repos, edits files, runs commands, and talks to external systems (including via MCP). As an architect you need to configure it for teams, standardize workflows, and hook it into CI/CD without creating new failure modes.

Primary reference: [Claude Code overview](https://docs.anthropic.com/en/docs/claude-code/overview).

---

## 3.1 Installation and surfaces (where work runs)

Claude Code ships for terminal, IDE extensions (VS Code, Cursor, JetBrains), desktop, and web. The engine is meant to behave consistently across those; your team standards should still assume local differences (paths, secrets, test runners).

Practical takeaway: pick one golden path for your team (for example CLI + a CI recipe) and document prerequisites: language versions, package manager, test command.

---

## 3.2 `CLAUDE.md`: project memory and rules

[`CLAUDE.md`](https://code.claude.com/docs/en/memory.md) is markdown in the repo (often at root) that Claude Code reads for persistent instructions: style guides, architecture constraints, test commands, and security rules.

### What to put in `CLAUDE.md`

- Build and test commands (`pnpm test`, `pytest -q`, etc.).
- Architecture boundaries ("do not import UI into domain layer").
- Review checklist (security, telemetry, migrations).
- Forbidden patterns (for example direct DB access from controllers).

### Hierarchies and multiple packages

In monorepos you may use path-specific guidance (subfolder `CLAUDE.md` or patterns from Anthropic docs). Put local rules next to the code they affect.

---

## 3.3 Custom slash commands and skills

[Custom commands / skills](https://code.claude.com/docs/en/skills.md) package repeatable workflows (`/review-pr`, `/migrate-jest-to-vitest`). For orgs they are templates that keep developers from drifting apart.

Design principles:

- One command, one outcome — measurable completion criteria.
- Explicit inputs — which branch, ticket id, environment.
- Safety rails — when human confirmation is required.

---

## 3.4 Hooks

[Hooks](https://code.claude.com/docs/en/hooks.md) run shell commands around events (for example after edits). Common uses:

- Auto-formatting and lint fixes.
- Generating types after schema changes.
- Blocking commits that fail fast checks (if that matches team policy).

Caution: hooks run with user permissions. Treat them like CI scripts: deterministic, fast, and no secret leakage.

---

## 3.5 Plan mode and review workflows

IDE integrations often push plan → diff → review. On the architecture side:

- Require human review for high-risk directories (`infra/`, `auth/`, payment code).
- Use small PRs as guardrails for agent-generated changes.

---

## 3.6 CI/CD integration

Claude Code supports automation via CLI and documented CI integrations ([GitHub Actions](https://code.claude.com/docs/en/github-actions.md), [GitLab CI/CD](https://code.claude.com/docs/en/gitlab-ci-cd.md)).

### CI design patterns

| Pattern           | Use case                    | Notes                                              |
| ----------------- | --------------------------- | -------------------------------------------------- |
| **PR review bot** | Summarize diff, find risks  | scope tokens; avoid full-repo context every run    |
| **Triage bot**    | Label issues from templates | deterministic labels; least-privilege GitHub token |
| **Batch codegen** | Update strings, fix lints   | idempotent commits; clear rollback                 |

Secrets: never embed long-lived API keys in workflow YAML visible to forks. Use OIDC, environments, and short-lived tokens.

---

## 3.7 Message Batches API (async workloads)

For high-volume, non-interactive work (offline classification, enrichment), Anthropic provides batch APIs (see [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) in the API docs). That is not "Claude Code" itself, but it belongs in the workflow picture: interactive vs async vs streaming.

Batches help when you care about cost optimization, relaxed latency, or large backlogs.

They hurt when you need user-facing chat or sub-second feedback.

---

## 3.8 Sub-agents and parallel work

[Sub-agents](https://code.claude.com/docs/en/sub-agents.md) let Claude Code parallelize subtasks. Architecturally:

- Define merge strategy (who resolves conflicts).
- Keep shared state in git, not in ad-hoc chat text.

---

## Sample exam-style prompts (conceptual)

1. What belongs in `CLAUDE.md` vs in a custom command?
2. Name two risks of running aggressive hooks on every file save in a large monorepo.
3. When would you choose batch API processing over interactive Messages API calls?

---

## Quick self-check

1. Draft a 10-line `CLAUDE.md` skeleton for a TypeScript service with `pnpm test` and a "no `any` in `src/domain`" rule.
2. List three items every CI job that calls Claude should log for auditability.
3. Explain how you would prevent a CI bot from exfiltrating secrets from private env vars.

---

## Further reading

- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart.md)
- [Settings](https://code.claude.com/docs/en/settings.md)
- [Best practices](https://code.claude.com/docs/en/best-practices.md)
- [CLI reference](https://code.claude.com/docs/en/cli-reference.md)
