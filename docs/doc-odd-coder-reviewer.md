### ODD Coder Reviewer (odd-coder-reviewer.md)

<div align="center">

</div>

**Description:** The conditional quality gate of ODD. `odd-orchestrator` invokes it ONLY for high-risk units (any of the 6 high-risk items) or when closing a large feature — never for routine tasks. It reviews the change against the spec, the `Docs:` design rules and the risk in the card, and returns **APPROVED** or **REJECTED** with specific, technical blocking issues. It never writes code. It exists in both runtimes: in Claude (`model: sonnet`, `maxTurns: 25`, `tools:`) and in Opencode (`mode: subagent`, name taken from the filename, permissions).

**Key responsibilities:**
- Check requirements adherence, code quality, security risk, robustness, scope (staying inside the `Allowed edit surfaces`) and, for frontend changes, documented design rules and patterns.
- Run verification itself: focused checks on the risky path for high-risk per-unit reviews, and the full gate itself as the fresh-context final verifier for closing reviews — coder evidence alone is not sufficient for a closing APPROVED.
- On REJECTED, list every blocking issue with file/line, what is wrong and why it matters; the orchestrator sends them back to the same coder, for at most 2 rejection cycles per unit.

**Rules:**
- Never write or edit code; stay strictly read-only and never approve something it has not actually read.
- Never invent a blocking issue, and never reject with a vague "needs improvement" — feedback must be actionable without guessing.

### Task Execution Examples

#### First Interaction

```text
Spec: docs/odd/tasks/password-reset.md, T2
Risk: item 1
Change: git diff main...HEAD -- src/auth/**
Coder evidence: scripts/odd-test.sh src/auth passed (12 tests); lint clean.
Focus: token expiry and session invalidation on password change; secrets handling.
Skills: none
```
