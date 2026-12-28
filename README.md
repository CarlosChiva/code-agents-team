# 📝 code-agents-team - Agent Configuration

This repository contains the full configuration of a team of specialized agents for the automated management of software‑development projects.

## What is this project?

`code-agents-team` is a collaborative system of autonomous agents designed to manage development projects following a structured workflow within the OpenCode and Claude Code tools. Each agent has a specific role and responsibility, working under a single orchestrator to transform user requirements into functional code while maintaining high standards of quality and security.

The team lives in `agents/opencode-agents/` for Opencode utilization and is mirrored in `agents/claude-agents/` for Claude Code use. All 6 agents exist in both runtimes.

## 🏢 Agent Team

This system consists of 6 unique agents — 1 orchestrator and 5 subagents — delivered as 12 files: 6 for Opencode and 6 for Claude Code.

The bodies of all 6 agents are essentially the same across runtimes; only the frontmatter differs. Claude Code files declare `name`, `model`, `maxTurns` and `tools`, while Opencode files declare `mode` and `permissions`, and take their name from the filename.

<div align="center">

![Team Agent Configuration](images/team-image.png)

</div>

> Note: this image predates the current ODD team and does not depict the agents listed below.

### Orchestrator

### 1. 🎭 odd-orchestrator — Default Orchestrator
The single point of contact with the user and the only orchestrator. It applies a proportional protocol to every request: authorize, explore starting from `docs/documentation/index.md`, resolve named uncertainty, classify the work as SMALL or LARGE against a closed 6-item high-risk list, track LARGE work in `docs/odd/tasks/<feature-name>.md` plus its `.log.md`, implement unit by unit, and close. It never edits source code except for direct execution of simple tasks meeting all direct-execution criteria; all other code changes go to `odd-coder`, task artifacts only go in `docs/odd/`, and `docs/documentation/` is written only by `odd-documenter`. In Opencode it is the `primary` agent; in Claude Code it uses the `sonnet` model.

### Subagents

### 2. 📚 odd-context-searcher — Context Gathering Subagent
Read-only context-gathering subagent. It receives a precise question from `odd-orchestrator`, always starts from `docs/documentation/index.md`, follows the frontend/backend indexes to the feature pages and then to the source code, and returns a structured, bounded report with doc pages and `path:line` references for `Docs:`/`Reuse:` in delegation cards. The orchestrator calls it mandatorily once for new features and otherwise only for broad exploration. It never writes or edits anything. In Claude Code it uses the `haiku` model with `maxTurns: 20`.

### 3. 🌐 odd-web-searcher — Atomic Web Search Subagent
Minimal, single-purpose subagent: exactly one search per call, using ONLY the tool named in its input (explicit anti-fallback — if that tool is unavailable it stops and reports, never substitutes another), and returning only the 3 most relevant results with brief paraphrased summaries. The orchestrator uses it only for a named uncertainty, starting with one call and never more than 4 for a single uncertainty. In Claude Code it uses the `haiku` model with `maxTurns: 8`.

### 4. ⚡ odd-coder — Technical Executor
The execution arm of ODD. It implements exactly one delegation card from `odd-orchestrator` per unit, staying inside the card's allowed edit surfaces, following the `Docs:` design rules and `Reuse:` references, and applying the TDD mode, source and exact test runner given in the card (full gate once per meaningful unit). It never decides scope, never edits `docs/odd/**` or `docs/documentation/`, and never invokes other subagents. In Claude Code it uses the `sonnet` model with `maxTurns: 40`.

### 5. 🛡️ odd-coder-reviewer — Conditional Quality Gate
The conditional quality gate, invoked by `odd-orchestrator` ONLY for high-risk units or when closing a large feature — never for routine tasks. It never writes or edits code; it reads the change, optionally runs read-only verification, and returns **APPROVED** or **REJECTED** with specific, technical blocking issues. A REJECTED verdict goes back to the same `odd-coder`, for at most 2 rejection cycles per unit. In Claude Code it uses the `sonnet` model with `maxTurns: 25`.

### 6. 📝 odd-documenter — Documentation Subagent
Invoked by `odd-orchestrator` only at close, and only when a verified change altered something the documentation describes. It operates in exactly one mode, `update-by-changes`, making the smallest coherent update to the `docs/documentation/` tree (organized by functionality, split into frontend and backend). It writes ONLY inside `docs/documentation/` and never deletes documentation files — removed pages are marked `Removed` instead. In Claude Code it uses the `haiku` model with `maxTurns: 25`.

---

## 🚀 Installation

This project provides a ready‑to‑use configuration for the agents. Simply copy the files to the appropriate configuration directory.

### Agents Installation Steps

1. **Copy configuration files:**
   ```bash
   git clone https://github.com/CarlosChiva/code-agents-team.git
   cd code-agents-team/
   ```
2. Ask about which code cli are going to be installed agents, claude code or opencode.
   Depends on the code cli where agents are going to be installed, follow the step to install agents in the code cli that user want to install them.

3. **If agents are going installed into claude code:**
   ```bash
   cp -r agents/claude-agents/agents/* ~/.claude/agents/
   cp -r agents/claude-agents/hooks/* ~/.claude/hooks/
   ```

4. **If agents are going installed into opencode:**
   ```bash
   cp -r agents/opencode-agents/* ~/.config/opencode/agents/
   ```

### Destination Paths

| Operating System | Destination Path | Type of code cli |
|------------------|-------------------|-------------------|
| Linux/macOS      | `~/.config/opencode/agents/` | Opencode |
| Linux/macOS      | `~/.claude/agents/` | Claude code |

⚠️ **Important:** Review each Claude Code file's `model` (and provider, if your setup uses one) before using the agents. Opencode files instead declare `mode` and `permissions` in their frontmatter and take their name from the filename.

---

## 📂 Repository Structure

```
code-agents-team/
├── agents/
│   ├── opencode-agents/                  # 6 agents — Opencode
│   │   ├── odd-coder-reviewer.md
│   │   ├── odd-coder.md
│   │   ├── odd-context-searcher.md
│   │   ├── odd-documenter.md
│   │   ├── odd-orchestrator.md
│   │   └── odd-web-searcher.md
│   ├── claude-agents/                    # 6 agents — Claude Code
│   │   ├── odd-coder-reviewer.md
│   │   ├── odd-coder.md
│   │   ├── odd-context-searcher.md
│   │   ├── odd-documenter.md
│   │   ├── odd-orchestrator.md
│   │   └── odd-web-searcher.md
├── docs/
│   ├── doc-*.md                          # 14 legacy docs for the removed pre-ODD agents (not one per current agent)
│   ├── LOGS.md                           # legacy log for the removed pre-ODD team
│   └── documentation/                    # docs/documentation/ tree, written only by odd-documenter
├── images/                               # screenshots folder (team-image.png predates the current ODD team)
└── README.md
```

## 🔗 Main Workflow using odd-orchestrator

The user only ever talks to **odd-orchestrator** (the single point of contact), which runs the same protocol on every request:

```
                               USER
                                ↓
                   odd-orchestrator
        1. Authorize → 2. Explore → 3. Resolve uncertainty (optional)
                                ↓
        4. Classify SMALL / LARGE (+ 6-item high-risk list)
                                ↓
        5. Track LARGE work in docs/odd/tasks/<feature-name>.md + .log.md
                                ↓
        6. Implement unit by unit ──→ odd-coder (one delegation card per unit)
                                │         (odd-coder-reviewer only for high-risk
                                │          units or closing a large feature)
                                ↓
        7. Close ──→ odd-documenter (update-by-changes, when documented state changed)
```

- **1. Authorize** — read-only by default; only a request that clearly authorizes changes may edit code. Questions and investigations create no task artifacts.
- **2. Explore** — always start from `docs/documentation/index.md`, follow the area indexes to route/module and feature pages, and check the code before relying on a doc claim. New features mandatorily delegate once to `odd-context-searcher` (read-only, starts from the same index) before classifying.
- **3. Resolve uncertainty (optional)** — only for a named, real uncertainty. Delegates to `odd-web-searcher` (one search per call, named tool only, at most 4 calls, 3 results per call).
- **4. Classify** — SMALL when understood, contained-risk and resumable from the request plus `git diff` alone; LARGE otherwise. High-risk is a closed list of 6: (1) authentication, authorization or secrets handling, (2) data migrations or destructive operations on stored data, (3) public API contracts or serialization formats, (4) payments, billing or money calculations, (5) concurrency, locking or transactions, (6) security-sensitive parsing, validation or input sanitization.
- **5. Track** — SMALL work has no durable artifact. LARGE work is tracked in `docs/odd/tasks/<feature-name>.md` and `docs/odd/tasks/<feature-name>.log.md` before any code is written.
- **6. Implement unit by unit** — each unit goes to `odd-coder` with a delegation card (allowed edit surfaces, `Docs:`/`Reuse:`, TDD mode/source/runner, risk). Simple tasks meeting ALL direct-execution criteria are done by the orchestrator itself; everything else is delegated. `odd-coder-reviewer` is invoked only for high-risk units or closing a large feature: **REJECTED** goes back to the same `odd-coder`, at most 2 cycles per unit.
- **7. Close** — `odd-documenter` is invoked only at close, in `update-by-changes` mode, when the change altered documented state; it writes only `docs/documentation/` and never deletes docs.
