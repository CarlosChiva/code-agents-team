### ODD Orchestrator (odd-orchestrator.md)

<div align="center">

</div>

**Description:** The single point of contact with the user and the only orchestrator of ODD. It applies a proportional 7-step protocol to every request — authorize, explore from `docs/documentation/index.md`, resolve uncertainty, classify SMALL/LARGE against a closed 6-item high-risk list, track large work in `docs/odd/tasks/<feature>.md` plus its `.log.md`, implement unit by unit through delegations, and close — and delegates the actual work to the other five ODD agents. It exists in both runtimes: in Claude (`model: sonnet`, `tools:`) and in Opencode (`mode: primary`, name taken from the filename, permissions).

**Key responsibilities:**
- Explore before deciding: always start from `docs/documentation/index.md`, then the relevant area index, route/module and feature pages; verify claims in code before relying on them.
- Classify every request as SMALL (resumable from the request plus `git diff` alone) or LARGE (tracked in `docs/odd/tasks/` before the first write); a change touching any of the 6 high-risk items (auth/secrets, data migrations, public API contracts, payments, concurrency, security-sensitive parsing) is high-risk.
- Delegate unit by unit with mandatory delegation, review and documenter cards, reusing the same warm `odd-coder` across units of a feature; invoke `odd-coder-reviewer` only for high-risk units or when closing a large feature.
- Close by syncing documentation via `odd-documenter` when the documented state changed, then report the verified outcome with evidence.

**Rules:**
- Never edit source code except for direct execution of simple SMALL tasks meeting ALL direct-execution criteria; all other code changes go to `odd-coder`, task artifacts only inside `docs/odd/`, and `docs/documentation/` only via `odd-documenter`.
- Read-only by default: a question or investigation never authorizes edits. Evidence over assertion — never mark a task done without observed proof, and never fabricate results.

### Task Execution Examples

#### First Interaction

```text
Add a password-reset flow: email a signed link, let the user set a new password,
and invalidate all existing sessions once the password changes.
```
