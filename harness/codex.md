# Codex

Uses the same `scripts/install.sh` as Claude Code:

1. Copies the skill to `~/.agents/skills/artifact/`
2. Installs `~/.local/bin/artifact`
3. `--write-snippets` refreshes the marker block in `~/.agents/AGENTS.md`; `--hook-standing` also writes the optional task-declaration convention (`artifact hook-standing`)

## Class list

```bash
artifact classes --inject
artifact --project classes --inject
```

## Store

Same as the README: `ARTIFACT_STORE` → project `.artifact/store.json` → `~/.artifact/store.json`.

## Smoke test

```bash
bash scripts/install.sh --write-snippets
export PATH="$HOME/.local/bin:$PATH"
artifact --project upsert --name smoke --reference art://smoke
# then restart Codex
```
