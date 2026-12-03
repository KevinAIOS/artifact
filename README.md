# Artifact

**Artifact = Name + Reference: a way for any human or AI to point at the same piece of work.**

[中文说明](README.zh-CN.md) · [Read the essay](docs/artifact-intro.en.md) · [中文全文](docs/artifact-intro.zh-CN.md)

![The same post, in two kinds of systems](docs/images/main-figure-en.png)

Agent systems have a log, but no tables. Everything an agent produces sits in a conversation, ordered by time: a draft is "the second line of the third reply," and feedback refers to whatever came right before it. When the session ends, nothing points back to the work. Artifact gives each piece of work a stable identity, so agents, people, and real-world signals can all point to the same object.

This repo is an agent skill for Claude Code and Codex, plus a small CLI and an MCP server.

## Quick start

```bash
git clone https://github.com/KevinAIOS/artifact.git
cd artifact && bash scripts/install.sh
export PATH="$HOME/.local/bin:$PATH"
```

Restart Claude Code or Codex. Then paste this into your agent:

```text
Read through this project's history: chat logs, files, commits, whatever you can access.
List the things in it that deserve to be managed on their own, as Artifacts.
For each one, give a name, a stable reference (path, URL, ID, or an art:// placeholder),
and a suggested class. Don't create anything yet. Show me the list first.
```

## What an Artifact is

- **Name + Reference, and nothing else required.** The name is what people and models call it. The reference is how you get back to that exact thing later: a path, a URL, an ID, a span of text, or an `art://` placeholder.
- **Real or virtual.** A real Artifact has content you can resolve. A virtual one points at something a model can't produce, like an account or a person, and gets bound to a real address later.
- **Before, during, or after the work.** An object can get an identity before it exists, be filed while it's being made, or be recognized afterwards from logs and files. There is no register-before-you-work rule.
- **Open properties.** Classes and signals are the two most common, but the protocol requires neither. Attach status, owner, version, cost, or whatever your domain needs. A class is a property of an Artifact, not the Artifact itself.
- **No runtime.** It's an object abstraction, not an execution engine. It sits on files, databases, MCP, and logs you already have.

The full argument is in the essay: [English](docs/artifact-intro.en.md) · [中文](docs/artifact-intro.zh-CN.md).

## Tools

| Tool | What it does |
|------|--------------|
| `upsert_artifact` | Create or update Name + Reference together (omit the reference to get `art://<uuid>`) |
| `resolve_artifact` | Find an Artifact by reference, name, or id |
| `attach_ontology` | Attach or change a property (class, signal, anything) |
| `query_artifacts` | Search by name, reference, or property |
| `list_classes` | Short list of class names, for per-turn injection |

Only the class-name list is meant to sit in context every turn. Specific objects are queried when needed.

## CLI

```text
artifact [--store PATH] [--project] upsert  --name NAME [--reference REF]
artifact [--store PATH] [--project] resolve --reference REF | --name NAME | --id ID
artifact [--store PATH] [--project] attach  --reference REF --key KEY --value VALUE
artifact [--store PATH] [--project] query   [--name N] [--reference R] [--class C] [--key K] [--value V]
artifact [--store PATH] [--project] classes [--inject] [--plain]
artifact hook-standing [--prefix DIR] [--path FILE] [--dry-run]
```

Example:

```bash
artifact --project upsert --name "launch post" --reference art://launch-post
artifact --project attach --reference art://launch-post --key class --value post
artifact --project classes --inject
```

### Where data is stored

1. `--store PATH`
2. `ARTIFACT_STORE`
3. `./.artifact/store.json`, if it exists or you pass `--project` / set `ARTIFACT_PROJECT=1`
4. `~/.artifact/store.json`

A store is a single JSON file. No server or database required.

## MCP

```bash
ARTIFACT_PROJECT=1 python3 mcp/server.py
# or
ARTIFACT_STORE=/path/to/store.json python3 mcp/server.py
```

Stdlib only. Speaks Content-Length framed JSON-RPC and newline-delimited JSON. Exposes the five tools above.

## What the installer does

- Copies the skill to `~/.claude/skills/artifact` and `~/.agents/skills/artifact`, the package to `~/.local/share/artifact-skill`, and the `artifact` CLI to `~/.local/bin`.
- With `--write-snippets`, adds a marker-guarded snippet to `~/.claude/CLAUDE.md` and `~/.agents/AGENTS.md` that injects the class list each turn.
- Nothing else. It does not touch your existing `CLAUDE.md` or `AGENTS.md` unless you ask. Add `--hook-standing` (or run `artifact hook-standing` later) to write an optional task-tracking convention into them: each piece of work becomes an Artifact of class `task`. It's marker-guarded and repeat-safe.

Surface notes: [Claude Code](harness/claude-code.md) · [Codex](harness/codex.md)

## Repo layout

```
SKILL.md                         skill body the agent reads
references/product-layer.md      class / signal recipes, loaded on demand
references/task-declaration.md   the task-tracking convention
scripts/install.sh               local installer
scripts/artifact_cli.py          CLI
scripts/harness_inject.py        per-turn class list
scripts/hook_standing.py         writes the convention into standing files
mcp/server.py                    MCP stdio server
harness/                         per-surface notes
store/schema.json                empty store
docs/                            the essay (EN / 中文) and figures
```

## Status

Early but working: CLI, MCP server, project stores, and installer hooks run end to end. Pulling live signals from platforms is left to the agent and your own tools. Automatic per-turn injection depends on the host harness.

## License

MIT
