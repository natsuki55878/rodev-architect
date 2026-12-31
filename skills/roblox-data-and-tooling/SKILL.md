---
name: roblox-data-and-tooling
description: Plan Roblox player data persistence and integrate project tooling such as Rojo, Selene, Fusion, and ProfileStore safely.
---

# Roblox Data and Tooling

Use this skill for player data, persistence architecture, source-controlled Roblox projects, static analysis, and framework-aware development.

## Player data

- Clarify what data is persistent, temporary, global, or derived.
- Keep DataStore access on the server.
- Use a session-aware player profile approach when concurrent servers could otherwise overwrite data.
- Handle failed loads, session conflicts, player departure, shutdown, retries, and schema migrations.
- Do not use a player-profile library as a global leaderboard or global-state database unless its documentation explicitly supports that use.
- Inspect the installed library version and current documentation before generating integration code.
- Never copy a library into the project from an unverified source.

## Toolchain detection

- Detect whether Rojo and Selene are installed and inspect project configuration before using them.
- Respect the existing Rojo project mapping. Never regenerate or overwrite a project file without reviewing it.
- Run Selene with the project's configuration when available. Treat diagnostics as static-analysis findings, not proof of runtime correctness.
- Detect whether Fusion is installed and identify its version/API before generating Fusion-based UI.
- If a tool is missing, offer manual Studio instructions rather than claiming it ran.

## Verification

Report exact commands, tool versions, exit status, and diagnostics when available. Separate lint results, type checks, Studio execution, and live gameplay tests.
