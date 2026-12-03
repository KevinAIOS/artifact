---
name: artifact
description: Manage durable work objects as Artifacts (Name+Reference), attach open ontology such as class and signal, create or update before, during, or after work, and query by properties. Use when the user mentions artifact, ontology, class, signal, task declaration, 类, 信号, 任务申报, registering or scanning work objects, binding real-world feedback, or persistent object management across chat history.
---

# Artifact

A pluggable capability: turn things in the work world that deserve to be managed on their own into **Artifacts**, then attach properties (ontology) that can evolve. There is no rule that work must be registered before it starts.

Loading strategy (same as Skills and MCP: never stuff the whole package into every turn):
- **Always present (harness, every turn):** this skill's name and description, the four tool schemas, and a code-maintained **short list of class names** (names only, no instances).
- **Read this file once triggered:** the core definition, tool contract, and when to use it (advisory, not mandatory).
- **Read on demand:** [references/product-layer.md](references/product-layer.md) (value framing, class and signal recipes, signals one-shot).

## Install

When the user says "install the artifact skill," run the installer so the files, CLI, and tools are registered. Don't just ask the model to re-read files every turn.

- Package root: this directory.
- Local install: `bash scripts/install.sh` (defaults to `--user`).
- Optional task convention: `bash scripts/install.sh --hook-standing`, or later `artifact hook-standing`, writes the task-declaration convention into existing agent.md / AGENTS.md / CLAUDE.md. Off by default. Don't ask the user to edit each agent file by hand.
- Per surface: [README.md](README.md); Claude Code → [harness/claude-code.md](harness/claude-code.md); Codex → [harness/codex.md](harness/codex.md).
- Tool entry points: the `artifact` CLI (`scripts/artifact_cli.py`) or `mcp/server.py` (stdio JSON-RPC).
- Class list injection: `artifact classes --inject` (or `python3 scripts/harness_inject.py --format prompt`), called by the harness every turn. Don't let the model maintain this list itself.
- Store: `ARTIFACT_STORE` → existing `./.artifact/store.json` or `--project` → otherwise `~/.artifact/store.json`.

## Core

### Definition

- **Artifact** = a work object that can be identified and managed on its own. The core is only **Name + Reference**.
- **Name**: what people or AI call it.
- **Reference**: whatever lets you get back to the same object later (path, URL, id, content range, query, or an `art://…` placeholder). One rule for choosing it: **prefer the form least likely to drift and easiest to re-resolve.** The model picks the form per object; no single format is required.
- **Real / virtual**: an object with resolvable content or an external location is real. Things that can't or needn't be generated as text, like an account or a contact, start as virtual (Name + `art://` placeholder) and get bound to a real address later. Real/virtual is independent of before/during/after.
- **Ontology**: extensible properties and relations attached to an Artifact (class, signal, traits…). Fields are not fixed; attach new properties when needed. A class is a property, not the thing itself; the Artifact is always the thing.
- Create Name and Reference **together**. Never create a Name and fill the Reference in later, leaving something that can't be pointed at.

### Tools (four)

Implemented by this package's CLI / MCP server. Semantics:

1. `upsert_artifact`: create or update Name + Reference (real or virtual).
2. `resolve_artifact`: find by reference.
3. `attach_ontology`: attach or change a property (e.g. class, signal; keys and values are open).
4. `query_artifacts`: search by property, name, or reference.

Not done: putting the full Artifact list into context by default; enforcing a workflow; treating a class as the thing itself. `link_artifacts` (semantic edges between objects) comes later.

### Class name list (code, not model)

- The harness or code maintains a short list of which classes exist in the current project and injects it every agent-loop turn.
- **Don't** have the model maintain this list or rescan everything each turn to rebuild it.
- The list holds class names only. For instances or signal details, call `query_artifacts` when needed.

## When to use (advisory, not mandatory)

The user can redefine any of this in natural language at any time. These are suggestions, not required steps.

- **Create**: as soon as you know an object is worth managing on its own, `upsert_artifact` (a virtual placeholder is fine); complete the Reference during or after generation.
- **Maintain**: rename, change the reference, `attach_ontology`.
- **Use**: `resolve` / `query` before acting; don't stuff the whole object graph into the prompt.
- **After the fact**: scan history or traces for high-value objects, then create or attach; real or virtual; either propose first and confirm, or create directly if the user's tone says so. The user's instruction in the current turn wins.
- **During the work**: if you know something should be managed on its own, create a placeholder first; attaching after it's written is also fine (e.g. small objects like a headline).

If the user hasn't said which properties they care about, you may start with the common ones, class and signal (see the product layer). Searching and editing still go through the four tools above.

## Task declaration (optional)

A piece of work that can state its own goal and result maps to an Artifact of class `task`; reuse the same reference across windows. Status is one of: in progress / blocked / paused / done. At start, block, pause, and completion, and whenever the task materially changes, the agent doing the work queries and then updates at that moment, not afterwards. Window run state is only a cross-check: never mark a task done or invent a reason from it. Full convention: [references/task-declaration.md](references/task-declaration.md).

To write this convention into standing briefs, run `artifact hook-standing` (or install with `--hook-standing`). It's marker-guarded and repeat-safe. Don't ask the user to edit each agent.md by hand.

## Not done

- No requirement to register before working.
- Class and signal are not the only legal ontology.
- Don't load the full product layer or all Artifacts every turn.
