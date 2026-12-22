#!/usr/bin/env python3
"""PreToolUse security guard.

Denies dangerous actions BEFORE they run — even under
`--dangerously-skip-permissions`. This is a feedback *sensor* that fires before
the action instead of after.

Contract: exit code 2 blocks the tool call and shows stderr to the agent.
Any other exit (or a crash we swallow) lets the action through, so a buggy guard
never bricks the session.
"""
import json
import os
import re
import sys

# Schemas Claude may write to. Everything else is read-only.
# Override per machine with SANDBOX_SCHEMAS=SANDBOX,DEV,MY_SCHEMA
SANDBOX = [s.strip().upper() for s in os.environ.get("SANDBOX_SCHEMAS", "SANDBOX,DEV,SCRATCH").split(",") if s.strip()]

T = r"([\w$\"]+(?:\.[\w$\"]+)*)"  # a table name, optionally db.schema.table
WRITE_SQL = re.compile(
    r"\b(?:insert\s+(?:overwrite\s+)?into\s+" + T +
    r"|update\s+" + T + r"\s+set\b"
    r"|delete\s+from\s+" + T +
    r"|merge\s+into\s+" + T +
    r"|truncate\s+(?:table\s+)?(?:if\s+exists\s+)?" + T +
    r"|drop\s+(?:table|view|schema|database)\s+(?:if\s+exists\s+)?" + T +
    r"|create\s+(?:or\s+replace\s+)?(?:transient\s+|temporary\s+)?(?:table|view|schema)\s+(?:if\s+not\s+exists\s+)?" + T +
    r"|alter\s+(?:table|view|schema)\s+(?:if\s+exists\s+)?" + T +
    r"|copy\s+into\s+" + T + r")",
    re.IGNORECASE,
)


def all_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from all_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from all_strings(v)


def check_sql(text: str) -> None:
    """Block a SQL write unless its target sits in a sandbox schema."""
    for m in WRITE_SQL.finditer(text):
        target = next(g for g in m.groups() if g).replace('"', "").upper()
        parts = target.split(".")
        schema = parts[-2] if len(parts) >= 2 else ""
        if not any(schema.startswith(s) for s in SANDBOX):
            block(
                f"SQL write to '{target}' is outside a sandbox schema ({', '.join(SANDBOX)}). "
                "Production is read-only here. Write to your SANDBOX_ schema instead."
            )


def block(msg: str) -> None:
    print(f"[security_guard] BLOCKED: {msg}", file=sys.stderr)
    sys.exit(2)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)  # never break the session on a parse error

    tool = data.get("tool_name", "")
    ti = data.get("tool_input", {}) or {}

    # 1) Protect secrets — no reading or editing .env files
    path = ti.get("file_path") or ti.get("path") or ""
    if path and re.search(r"(^|/)\.env(\.|$)", path):
        block(f"access to secrets file '{path}' is not allowed.")

    # 2) Production is read-only: SQL writes only to sandbox schemas.
    #    Checks shell commands and MCP tool calls,
    #    such as the Snowflake server's query tool.
    if tool == "Bash" or tool.startswith("mcp__"):
        for s in all_strings(ti):
            check_sql(s)

    # 3) Dangerous shell commands
    if tool == "Bash":
        cmd = ti.get("command", "")
        danger = [
            r"\brm\s+-[a-z]*r[a-z]*f?\s+(/|~|\.|\*)",  # recursive delete of root/home/cwd/glob
            r"\bgit\s+push\b.*--force",                 # force push
            r"\bgit\s+reset\s+--hard\b",                # hard reset
            r":\(\)\s*\{\s*:\s*\|\s*:",                # fork bomb
            r"\bmkfs\b",
            r"\bdd\s+if=",                              # disk wipe
            r"\bcurl\b.*\|\s*(sudo\s+)?(ba)?sh\b",     # curl | sh
        ]
        for pat in danger:
            if re.search(pat, cmd):
                block(f"command matches a blocked pattern: {cmd!r}")
        # never read/copy a .env via the shell
        if re.search(r"\.env(\.|\s|$)", cmd) and re.search(
            r"\b(cat|less|more|head|tail|cp|scp|rsync|echo)\b", cmd
        ):
            block("reading or copying a .env file via the shell is not allowed.")

    sys.exit(0)


if __name__ == "__main__":
    main()
