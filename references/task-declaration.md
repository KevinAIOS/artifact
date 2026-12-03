# Task declaration (Artifact)

This file is the body of an optional standing convention. `artifact hook-standing` writes it into agent.md / AGENTS.md / CLAUDE.md. Don't paste the full text every turn.

Work is organized around tasks. A piece of work that can state its own goal and result maps to an Artifact of class `task`. Reuse the same reference across chats and tools.

At start, block, pause, and completion, use the artifact skill at that moment: query first, then upsert / attach. Don't fill it in afterwards. When the task materially changes (goal, status, reason for a block, reason for a pause, result, next step), update it then too. Record:

- status: in progress / blocked / paused / done (only these four)
- a one-line description, the result, the next step; for a block, the reason; for a pause, the reason
- sources: the current chat or tool; keep detailed discussion where it happened, not in the task

Window run state (running / waiting for input / idle) is only a cross-check. Never mark a task done or invent a blocking reason from it. Don't have another agent read the chat afterwards to fill in completion or invent reasons.
