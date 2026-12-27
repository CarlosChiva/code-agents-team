### ODD Coder (odd-coder.md)

<div align="center">

</div>

**Description:** The execution arm of ODD. It implements exactly one delegation card from `odd-orchestrator` per unit, inside the card's `Allowed edit surfaces`, following the existing coding style and the TDD mode and exact runner given in the card. It exists in both runtimes: in Claude (`model: sonnet`, `maxTurns: 40`, `tools:`) and in Opencode (`mode: subagent`, name taken from the filename, permissions).

**Key responsibilities:**
- Implement only the task in the card, reading the spec, `Docs:` pages and `Reuse:` references first, and run the full gate (build + tests + lint/typecheck as applicable) once per meaningful unit.
- When TDD is on, write a failing test first (observed RED), implement until it passes (GREEN), then refactor without changing behavior; when off, implement directly and still run the focused checks that help diagnose.
- Report back in the mandatory format: `Files changed`, `Commands run`, `TDD evidence`, `Status` and `Left undone / flags`.

**Rules:**
- Never decide scope, never create or edit `docs/odd/**` or `docs/documentation/` (the documenter owns it), and never invoke other subagents.
- Change files only with `Edit`/`Write` — never via `sed -i`, `echo >` or `tee` — and never fabricate a test result or a passing status.

### Task Execution Examples

#### First Interaction

```text
Spec: docs/odd/tasks/password-reset.md, T2
Task: Add the signed reset-token endpoint that invalidates all existing sessions
      once a new password is set, reusing the session helper from Reuse below.
Allowed edit surfaces: src/auth/**
Docs: docs/documentation/backend/features/sessions.md
Reuse: src/auth/session.py:42 — invalidate_sessions(user_id)
Skills: none
TDD: on | source: config | runner: scripts/odd-test.sh
Risk: item 1
Context: Tokens expire after 15 minutes; see Context from the searcher report.
```
