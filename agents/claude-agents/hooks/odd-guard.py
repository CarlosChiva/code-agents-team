#!/usr/bin/env python3
"""Guard hook de los agentes ODD (PreToolUse).

Uso: odd-guard.py <perfil>. Las reglas reproducen los `permissions` originales,
en el mismo orden: gana la ULTIMA regla que coincide.
"""
import json
import os
import re
import sys

# >>> RULES (generadas a partir de los permisos originales)
RULES = {
 "odd-orchestrator": {
  "shell": [
   [
    "*",
    "ask"
   ],
   [
    "git status*",
    "allow"
   ],
   [
    "git diff*",
    "allow"
   ],
   [
    "git log*",
    "allow"
   ],
   [
    "git show*",
    "allow"
   ],
   [
    "git blame*",
    "allow"
   ],
   [
    "git branch*",
    "allow"
   ],
   [
    "git grep*",
    "allow"
   ],
   [
    "git ls-files*",
    "allow"
   ],
   [
    "grep*",
    "allow"
   ],
   [
    "rg*",
    "allow"
   ],
   [
    "wc*",
    "allow"
   ],
   [
    "head*",
    "allow"
   ],
   [
    "tail*",
    "allow"
   ],
   [
    "ls*",
    "allow"
   ],
   [
    "cat*",
    "allow"
   ],
   [
    "npm test*",
    "allow"
   ],
   [
    "npm run *",
    "allow"
   ],
   [
    "pnpm test*",
    "allow"
   ],
   [
    "pnpm run *",
    "allow"
   ],
   [
    "yarn test*",
    "allow"
   ],
   [
    "yarn run *",
    "allow"
   ],
   [
    "go test*",
    "allow"
   ],
   [
    "go build*",
    "allow"
   ],
   [
    "go vet*",
    "allow"
   ],
   [
    "pytest*",
    "allow"
   ],
   [
    "scripts/odd-test.sh*",
    "allow"
   ],
   [
    "find*",
    "allow"
   ],
   [
    "doc*",
    "deny"
   ],
   [
    "doc outline*",
    "allow"
   ],
   [
    "doc search*",
    "allow"
   ],
   [
    "doc get*",
    "allow"
   ],
   [
    "doc links*",
    "allow"
   ],
   [
    "doc help*",
    "allow"
   ],
   [
    "doc new odd/*",
    "allow"
   ],
   [
    "doc section odd/*",
    "allow"
   ],
   [
    "doc section add odd/*",
    "allow"
   ],
   [
    "git push*",
    "deny"
   ],
   [
    "git reset --hard*",
    "deny"
   ],
   [
    "rm -rf*",
    "deny"
   ],
   [
    "doc *odd/..*",
    "deny"
   ]
  ],
  "edit": [
   [
    "*",
    "deny"
   ],
   [
    "*",
    "ask"
   ],
   [
    "docs/odd/**",
    "allow"
   ]
  ],
  "auto": [
   "Skill"
  ],
  "auto_prefix": [
   "mcp__ai-memory__",
   "mcp__plugin_claude-mem_mcp-search__"
  ]
 },
 "odd-coder": {
  "shell": [
   [
    "*",
    "ask"
   ],
   [
    "git status*",
    "allow"
   ],
   [
    "git diff*",
    "allow"
   ],
   [
    "git log*",
    "allow"
   ],
   [
    "git show*",
    "allow"
   ],
   [
    "git blame*",
    "allow"
   ],
   [
    "git add*",
    "allow"
   ],
   [
    "npm *",
    "allow"
   ],
   [
    "pnpm *",
    "allow"
   ],
   [
    "yarn *",
    "allow"
   ],
   [
    "go test*",
    "allow"
   ],
   [
    "pytest*",
    "allow"
   ],
   [
    "git grep*",
    "allow"
   ],
   [
    "git ls-files*",
    "allow"
   ],
   [
    "grep*",
    "allow"
   ],
   [
    "rg*",
    "allow"
   ],
   [
    "wc*",
    "allow"
   ],
   [
    "head*",
    "allow"
   ],
   [
    "tail*",
    "allow"
   ],
   [
    "ls*",
    "allow"
   ],
   [
    "cat*",
    "allow"
   ],
   [
    "scripts/odd-test.sh*",
    "allow"
   ],
   [
    "go build*",
    "allow"
   ],
   [
    "go vet*",
    "allow"
   ],
   [
    "find*",
    "allow"
   ],
   [
    "doc*",
    "deny"
   ],
   [
    "doc outline*",
    "allow"
   ],
   [
    "doc search*",
    "allow"
   ],
   [
    "doc get*",
    "allow"
   ],
   [
    "doc links*",
    "allow"
   ],
   [
    "doc help*",
    "allow"
   ],
   [
    "git push*",
    "deny"
   ],
   [
    "git reset --hard*",
    "deny"
   ],
   [
    "git commit*",
    "ask"
   ],
   [
    "rm -rf*",
    "deny"
   ],
   [
    "npm publish*",
    "deny"
   ],
   [
    "pnpm publish*",
    "deny"
   ],
   [
    "yarn publish*",
    "deny"
   ]
  ],
  "edit": [
   [
    "*",
    "allow"
   ],
   [
    "docs/odd/**",
    "deny"
   ],
   [
    "docs/documentation/**",
    "deny"
   ],
   [
    "docs/LESSONS_LEARNED.md",
    "deny"
   ]
  ],
  "auto": [
   "Skill"
  ],
  "auto_prefix": []
 },
 "odd-coder-reviewer": {
  "shell": [
   [
    "*",
    "deny"
   ],
   [
    "uv run *",
    "allow"
   ],
   [
    "git status*",
    "allow"
   ],
   [
    "git grep*",
    "allow"
   ],
   [
    "git ls-files*",
    "allow"
   ],
   [
    "grep*",
    "allow"
   ],
   [
    "rg*",
    "allow"
   ],
   [
    "wc*",
    "allow"
   ],
   [
    "head*",
    "allow"
   ],
   [
    "tail*",
    "allow"
   ],
   [
    "ls*",
    "allow"
   ],
   [
    "cat*",
    "allow"
   ],
   [
    "scripts/odd-test.sh*",
    "allow"
   ],
   [
    "git diff*",
    "allow"
   ],
   [
    "git log*",
    "allow"
   ],
   [
    "git show*",
    "allow"
   ],
   [
    "git blame*",
    "allow"
   ],
   [
    "npm test*",
    "allow"
   ],
   [
    "npm run lint*",
    "allow"
   ],
   [
    "pnpm test*",
    "allow"
   ],
   [
    "go test*",
    "allow"
   ],
   [
    "pytest*",
    "allow"
   ],
   [
    "npm run test*",
    "allow"
   ],
   [
    "npm run typecheck*",
    "allow"
   ],
   [
    "npm run build*",
    "allow"
   ],
   [
    "pnpm run test*",
    "allow"
   ],
   [
    "pnpm lint*",
    "allow"
   ],
   [
    "pnpm run lint*",
    "allow"
   ],
   [
    "pnpm run typecheck*",
    "allow"
   ],
   [
    "pnpm run build*",
    "allow"
   ],
   [
    "yarn test*",
    "allow"
   ],
   [
    "yarn run test*",
    "allow"
   ],
   [
    "yarn run lint*",
    "allow"
   ],
   [
    "yarn run typecheck*",
    "allow"
   ],
   [
    "yarn run build*",
    "allow"
   ],
   [
    "npx tsc*",
    "allow"
   ],
   [
    "go build*",
    "allow"
   ],
   [
    "go vet*",
    "allow"
   ],
   [
    "find*",
    "allow"
   ],
   [
    "doc*",
    "deny"
   ],
   [
    "doc outline*",
    "allow"
   ],
   [
    "doc search*",
    "allow"
   ],
   [
    "doc get*",
    "allow"
   ],
   [
    "doc links*",
    "allow"
   ],
   [
    "doc help*",
    "allow"
   ]
  ],
  "edit": [
   [
    "*",
    "deny"
   ]
  ],
  "auto": [
   "Skill"
  ],
  "auto_prefix": []
 },
 "odd-context-searcher": {
  "shell": [
   [
    "*",
    "deny"
   ],
   [
    "git grep*",
    "allow"
   ],
   [
    "git ls-files*",
    "allow"
   ],
   [
    "grep*",
    "allow"
   ],
   [
    "rg*",
    "allow"
   ],
   [
    "wc*",
    "allow"
   ],
   [
    "head*",
    "allow"
   ],
   [
    "tail*",
    "allow"
   ],
   [
    "ls*",
    "allow"
   ],
   [
    "cat*",
    "allow"
   ],
   [
    "git log*",
    "allow"
   ],
   [
    "git show*",
    "allow"
   ],
   [
    "git blame*",
    "allow"
   ],
   [
    "find*",
    "allow"
   ],
   [
    "doc*",
    "deny"
   ],
   [
    "doc outline*",
    "allow"
   ],
   [
    "doc search*",
    "allow"
   ],
   [
    "doc get*",
    "allow"
   ],
   [
    "doc links*",
    "allow"
   ],
   [
    "doc help*",
    "allow"
   ]
  ],
  "edit": [
   [
    "*",
    "deny"
   ]
  ],
  "auto": [
   "Skill"
  ],
  "auto_prefix": []
 },
 "odd-documenter": {
  "shell": [
   [
    "*",
    "deny"
   ],
   [
    "grep*",
    "allow"
   ],
   [
    "rg*",
    "allow"
   ],
   [
    "wc*",
    "allow"
   ],
   [
    "head*",
    "allow"
   ],
   [
    "tail*",
    "allow"
   ],
   [
    "ls*",
    "allow"
   ],
   [
    "cat*",
    "allow"
   ],
   [
    "git grep*",
    "allow"
   ],
   [
    "find*",
    "allow"
   ],
   [
    "doc init*",
    "deny"
   ],
   [
    "doc new*",
    "deny"
   ],
   [
    "doc section*",
    "deny"
   ],
   [
    "doc meta*",
    "deny"
   ],
   [
    "doc link add*",
    "deny"
   ],
   [
    "doc update*",
    "deny"
   ],
   [
    "doc outline*",
    "allow"
   ],
   [
    "doc search*",
    "allow"
   ],
   [
    "doc get*",
    "allow"
   ],
   [
    "doc links*",
    "allow"
   ],
   [
    "doc help*",
    "allow"
   ],
   [
    "doc check",
    "allow"
   ],
   [
    "doc new documentation/*",
    "allow"
   ],
   [
    "doc section documentation/*",
    "allow"
   ],
   [
    "doc section add documentation/*",
    "allow"
   ],
   [
    "doc meta documentation/*",
    "allow"
   ],
   [
    "doc *--root*",
    "deny"
   ],
   [
    "doc *documentation/..*",
    "deny"
   ]
  ],
  "edit": [
   [
    "*",
    "deny"
   ],
   [
    "docs/documentation/**",
    "allow"
   ]
  ],
  "auto": [],
  "auto_prefix": []
 },
 "odd-web-searcher": {
  "shell": [
   [
    "*",
    "deny"
   ]
  ],
  "edit": [
   [
    "*",
    "deny"
   ]
  ],
  "auto": [
   "WebSearch",
   "WebFetch"
  ],
  "auto_prefix": []
 }
}
# <<< RULES

SEVERITY = {"allow": 0, "ask": 1, "deny": 2}


def parse(cmd):
    """Divide una linea de shell en comandos simples. Devuelve (comandos, inseguro)."""
    cmds, words, word = [], [], None
    unsafe, heredocs = False, []
    i, n, quote = 0, len(cmd), None

    def end_word():
        nonlocal word
        if word is not None:
            words.append(word)
            word = None

    def end_cmd():
        nonlocal words
        end_word()
        if words:
            cmds.append(" ".join(words))
            words = []

    while i < n:
        c = cmd[i]
        if quote == "'":
            if c == "'":
                quote = None
            else:
                word += c
            i += 1
            continue
        if c == "\\":
            nxt = cmd[i + 1] if i + 1 < n else ""
            if nxt != "\n":
                word = (word or "") + nxt
            i += 2
            continue
        if c == "`" or cmd.startswith("$(", i):
            unsafe = True
        if quote == '"':
            if c == '"':
                quote = None
            else:
                word += c
            i += 1
            continue
        if c in "'\"":
            if word and word.endswith("$"):
                unsafe = True
            quote = c
            word = word or ""
            i += 1
            continue
        if c == "#" and word is None:
            while i < n and cmd[i] != "\n":
                i += 1
            continue
        if c in " \t":
            end_word()
            i += 1
            continue
        # redirecciones inofensivas
        m = re.compile(r"(2>&1|[12&]?>\s*/dev/null)(?=$|[\s;|&])").match(cmd, i)
        if m and (word is None or c == ">"):
            end_word()
            i = m.end()
            continue
        if cmd.startswith("<<", i) and not cmd.startswith("<<<", i):
            m = re.compile(r"<<(-?)[ \t]*(['\"])([A-Za-z_]\w*)\2").match(cmd, i)
            if m:  # heredoc entrecomillado: el cuerpo es texto literal
                end_word()
                heredocs.append((m.group(3), m.group(1) == "-"))
                i = m.end()
                continue
            unsafe = True
        if c in "<>(){}":
            if c in "{}" and (word is not None or cmd.startswith("{}", i)):
                word = (word or "") + c
                i += 1
                continue
            unsafe = True
            end_word()
            i += 1
            continue
        if c == "\n":
            end_cmd()
            i += 1
            for delim, dash in heredocs:
                while i < n:
                    j = cmd.find("\n", i)
                    j = n if j < 0 else j
                    line, i = cmd[i:j], j + 1
                    if (line.lstrip("\t") if dash else line) == delim:
                        break
            heredocs = []
            continue
        if c in ";|&":
            end_cmd()
            i += 1
            continue
        word = (word or "") + c
        i += 1
    if quote:
        unsafe = True
    end_cmd()
    return cmds, unsafe


def matches(pattern, command):
    # "cmd*" o "cmd *": el comando, solo o seguido de argumentos (o ":" en scripts npm)
    if pattern == "*":
        return True
    if pattern.count("*") == 1 and pattern.endswith("*"):
        head = pattern[:-1]
        if head.endswith("/"):
            return command.startswith(head)
        head = head.rstrip()
        return command == head or command.startswith((head + " ", head + ":"))
    regex = ".*".join(re.escape(p) for p in pattern.split("*"))
    return re.fullmatch(regex, command, re.S) is not None


def evaluate(rules, command):
    effect = "ask"
    for pattern, eff in rules:
        if matches(pattern, command):
            effect = eff
    return effect


# Opciones que convierten un comando de solo lectura en escritura o ejecucion
RISKY = [
    r"^find\b.*\s-(exec|execdir|ok|okdir|delete|fprint\w*|fls)\b",
    r"^rg\b.*\s--pre\b",
    r"^git (diff|log|show)\b.*\s--output\b",
    r"^git grep\b.*\s(-O|--open-files-in-pager)",
]


def check_bash(rules, command):
    if not rules:
        return "deny", "este agente no puede usar la shell"
    default = dict(rules).get("*", "ask")
    cmds, unsafe = parse(command)
    worst, why = "allow", ""
    for c in cmds or [""]:
        eff = evaluate(rules, c)
        if eff == "allow" and any(re.search(r, c) for r in RISKY):
            eff = default
        if SEVERITY[eff] > SEVERITY[worst]:
            worst, why = eff, c
    if unsafe and SEVERITY[default] > SEVERITY[worst]:
        worst, why = default, "redireccion, sustitucion o subshell"
    return worst, why


def check_edit(rules, path, root):
    root = os.path.realpath(root)
    full = os.path.realpath(os.path.join(root, path))
    rel = os.path.relpath(full, root).replace(os.sep, "/")
    outside = rel == ".." or rel.startswith("../")
    effect = "ask"
    for pattern, eff in rules:
        if pattern == "*":
            effect = eff
        elif not outside and rel.startswith(pattern.rstrip("*")):
            effect = eff
        elif not outside and pattern.rstrip("*") == rel:
            effect = eff
    # Fuera del proyecto o sobre la propia configuracion: nunca automatico
    if effect == "allow" and (outside or rel.startswith(".claude/")):
        effect = "ask"
    return effect, rel


def reply(decision, reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason,
    }}))


def main():
    profile = sys.argv[1]
    cfg = RULES[profile]
    data = json.load(sys.stdin)
    # Los hooks del orquestador (sesion principal) no deben gobernar a los subagentes
    if profile == "odd-orchestrator" and data.get("agent_id"):
        return
    tool = data.get("tool_name", "")
    args = data.get("tool_input") or {}
    root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()

    if tool == "Bash":
        decision, why = check_bash(cfg["shell"], args.get("command", ""))
        reply(decision, f"{profile}: {why or 'comando permitido'}")
    elif tool in ("Edit", "Write", "NotebookEdit"):
        path = args.get("file_path") or args.get("notebook_path") or ""
        decision, rel = check_edit(cfg["edit"], path, root)
        reply(decision, f"{profile}: edicion de {rel}")
    elif tool in cfg["auto"] or any(tool.startswith(p) for p in cfg["auto_prefix"]):
        reply("allow", f"{profile}: {tool} permitido")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # ante cualquier fallo, bloquear
        print(f"odd-guard: {exc}", file=sys.stderr)
        sys.exit(2)
