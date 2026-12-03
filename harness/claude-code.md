# Claude Code

## Install

```bash
bash scripts/install.sh --write-snippets
export PATH="$HOME/.local/bin:$PATH"
```

The installer copies the skill to `~/.claude/skills/artifact/`, installs `~/.local/bin/artifact`, initializes `~/.artifact/store.json`, and refreshes the `# BEGIN ARTIFACT SKILL` block in `~/.claude/CLAUDE.md`.

## Per-turn class list

**Maintained by code; don't let the model build the list itself.** At the start of a turn:

```bash
artifact classes --inject
# or, inside a project:
artifact --project classes --inject
```

The snippet already says this. If Claude Code has no automatic hook for it, follow the CLAUDE.md note: run it first and paste the output into context (a weak hook).

Optional: `artifact hook-standing` (or install with `--hook-standing`) writes the task-declaration convention into existing `CLAUDE.md` / `agent.md`.

## Store

1. `ARTIFACT_STORE`
2. `./.artifact/store.json` (if it exists, or with `--project`)
3. `~/.artifact/store.json`

## Tools

- CLI: `artifact upsert|resolve|attach|query|classes`
- MCP: `python3 ~/.local/share/artifact-skill/mcp/server.py`

## Smoke test

```bash
cd /path/to/repo
artifact --project upsert --name smoke --reference art://smoke
artifact --project attach --reference art://smoke --key class --value example
artifact --project classes --inject
# then restart Claude Code
```
