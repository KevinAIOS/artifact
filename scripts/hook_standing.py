#!/usr/bin/env python3
"""Idempotently hook the task-declaration block into standing agent files."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

BEGIN = "# BEGIN ARTIFACT TASK DECLARATION"
END = "# END ARTIFACT TASK DECLARATION"

BLOCK = f"""{BEGIN}
## Task declaration (Artifact)

Work is organized around tasks. A piece of work that can state its own goal and result maps to an Artifact of class `task`; reuse the same reference across chats and tools.

At start, block, pause, and completion, use the artifact skill at that moment: query first, then upsert / attach. Don't fill it in afterwards. When the task materially changes (goal, status, reason for a block or pause, result, next step), update it then too. Record:
- status: in progress / blocked / paused / done (only these four)
- a one-line description, the result, the next step; for a block or pause, the reason
- sources: the current chat or tool; keep detailed discussion where it happened, not in the task

Window run state (running / waiting for input / idle) is only a cross-check. Never mark a task done or invent a blocking reason from it.
Don't have another agent read the chat afterwards to fill in completion or invent reasons.
{END}
"""


def upsert_block(path: Path, *, create: bool) -> str:
    if not path.exists():
        if not create:
            return "skip"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(BLOCK.rstrip() + "\n", encoding="utf-8")
        return "created"
    text = path.read_text(encoding="utf-8")
    b = text.find(BEGIN)
    e = text.find(END)
    if b >= 0 and e >= 0 and e > b:
        e2 = e + len(END)
        updated = text[:b].rstrip() + "\n\n" + BLOCK.rstrip() + "\n" + text[e2:].lstrip("\n")
        action = "refreshed"
    else:
        updated = (text.rstrip() + "\n\n" + BLOCK.rstrip() + "\n") if text.strip() else (BLOCK.rstrip() + "\n")
        action = "appended"
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        return action
    return "unchanged"


def discover(prefix: Path, cwd: Path, extras: list[Path]) -> list[tuple[Path, bool]]:
    """Return (path, create_if_missing). Existing standing files are updated; a few well-known paths may be created."""
    seen: set[Path] = set()
    out: list[tuple[Path, bool]] = []

    def add(p: Path, create: bool = False) -> None:
        try:
            p = p.expanduser().resolve()
        except OSError:
            p = p.expanduser()
        if p in seen:
            return
        seen.add(p)
        out.append((p, create))

    for raw in extras:
        add(Path(raw), True)

    env_paths = os.environ.get("ARTIFACT_STANDING_PATHS", "")
    for raw in env_paths.split(os.pathsep):
        raw = raw.strip()
        if raw:
            add(Path(raw), True)

    # Common local harness standing files (update if present).
    for p in (
        prefix / ".claude" / "CLAUDE.md",
        prefix / ".agents" / "AGENTS.md",
        prefix / ".codex" / "AGENTS.md",
        cwd / "AGENTS.md",
        cwd / "CLAUDE.md",
        cwd / "agent.md",
        cwd / "AGENTS.MD",
    ):
        add(p, False)

    # Shared agent briefs (server-side multi-agent setups), if configured.
    agent_data_candidates = []
    env_ad = os.environ.get("AGENT_DATA")
    if env_ad:
        agent_data_candidates.append(Path(env_ad))
    agent_data_candidates.extend(
        [
            prefix / "agent-data",
        ]
    )
    seen_ad: set[Path] = set()
    for ad in agent_data_candidates:
        try:
            ad = ad.expanduser().resolve()
        except OSError:
            continue
        if not ad.is_dir() or ad in seen_ad:
            continue
        seen_ad.add(ad)
        add(ad / "ops" / "agent.md", (ad / "ops").is_dir())
        agents_root = ad / "agents"
        if agents_root.is_dir():
            for child in sorted(agents_root.iterdir()):
                if child.is_dir():
                    add(child / "agent.md", False)

    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="artifact hook-standing",
        description="Write the task-declaration block into standing agent files (idempotent).",
    )
    parser.add_argument("--prefix", default=str(Path.home()), help="Home-like prefix (default: $HOME)")
    parser.add_argument("--path", action="append", default=[], help="Extra standing file to write (repeatable)")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    prefix = Path(args.prefix)
    cwd = Path.cwd()
    extras = [Path(p) for p in args.path]
    targets = discover(prefix, cwd, extras)

    results = []
    for path, create in targets:
        if args.dry_run:
            exists = path.exists()
            if exists or create:
                results.append(("would-write" if exists or create else "skip", path))
                print(f"would-write: {path}" + ("" if exists else " (create)"))
            else:
                print(f"skip: {path}")
            continue
        if not path.exists() and not create:
            continue
        action = upsert_block(path, create=create)
        if action == "skip":
            continue
        results.append((action, path))
        print(f"{action}: {path}")

    if not results:
        print("no standing files found; pass --path FILE or create agent.md / AGENTS.md first", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
