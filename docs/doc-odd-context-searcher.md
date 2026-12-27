### ODD Context Searcher (odd-context-searcher.md)

<div align="center">

</div>

**Description:** A strictly read-only context-gathering subagent. `odd-orchestrator` gives it a precise question and it returns a structured report — documentation, design rules and patterns, relevant code with `path:line` references, matching skills and docs drift — without proposing changes or writing anything. It always starts from `docs/documentation/index.md`. It exists in both runtimes: in Claude (`model: haiku`, `maxTurns: 20`, `tools:`) and in Opencode (`mode: subagent`, name taken from the filename, permissions); the body defines only this read-only normal procedure.

**Key responsibilities:**
- Answer a precise question only: indexes first, then the relevant route/module and feature pages, then only the code those pages point to.
- Respect hard budgets: at most 15 tool calls total (at most 10 `Read`), read ranges of at most ~120 lines, and cap every command output with `| head -40`.
- Return a report under ~500 words, with exact doc pages and `path:line` references the orchestrator can copy into delegation cards, and flag docs drift instead of fixing it.

**Rules:**
- Never modify files or run a mutating command; never invent file paths, line numbers, APIs or stack details it has not actually read or verified.
- Never load all skills: inventory by frontmatter only, and never execute skill scripts.

### Task Execution Examples

#### First Interaction

```text
Backend: where do user sessions get created and invalidated, and which existing
helpers or patterns must a new password-reset flow reuse? Start from the index
terms "session" and "auth".
```
