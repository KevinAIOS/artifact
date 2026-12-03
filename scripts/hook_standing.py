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
## 任务申报（Artifact）

工作以任务为中心。一项能独立说明目标和结果的工作，对应一个 class 为「任务」的 Artifact；换聊天、换工具也复用同一个 reference。

在开始、阻塞、暂停、完成时，必须当时用 artifact skill 先 query 再 upsert／attach，不要事后补记。任务出现实质变动（目标、状态、阻塞事由、暂停原因、结果、下一步）时，同样当时更新。并记下：
- status：进行中 / 阻塞 / 暂停 / 完成（只用这四个）
- 一句话描述、结果、下一步；阻塞写清事由，暂停写清原因
- sources：当前聊天或工具；详细讨论留在原处，不写进任务

窗口运行状态（在跑／等输入／空闲）只做核对，不得据此把任务标完成，也不得发明阻塞事由。
不要另找一个 agent 事后读聊天，代填完成或发明事由。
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
