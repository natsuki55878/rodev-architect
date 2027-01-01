# Scripting and Luau

Load for gameplay logic, services, networking, debugging, code review, and testing.

## Project inspection

- Inspect the DataModel, script class, full source, dependencies, attributes, tags, and call sites before editing.
- Confirm the target is a Script, LocalScript, or ModuleScript and place it in the correct server/client container.
- Match the project's Luau type-checking mode. Prefer `--!strict` for new reusable modules when practical.
- Use current Creator Docs and API reference for class members, enums, security behaviour, and deprecations.

## Authority and networking

- The server owns currency, inventory, progression, purchases, rewards, checkpoints, ownership, and other consequential state.
- Treat every client argument as untrusted. Validate type, finite numeric range, distance, permissions, cooldown, ownership, and current game state on the server.
- Rate-limit client requests. Never let a client choose its own reward, price, damage, save key, or authority.
- Use RemoteEvents for one-way communication. Use RemoteFunctions only when a synchronous response is genuinely needed.
- Keep secrets and server-only logic out of replicated containers. Never commit API keys, tokens, cookies, or private credentials.

## Luau quality

- Prefer local variables, explicit types at module boundaries, clear names, and small functions.
- Prefer event-driven logic and task library APIs over busy loops and legacy scheduling functions.
- Avoid per-frame work unless it is necessary; disconnect event connections when their owner is no longer relevant.
- Use bounded waits and explicit failure handling. Do not hide broken paths behind indefinite waits.
- Handle nil instances, respawns, simultaneous players, duplicate events, and player departure.
- Avoid unnecessary `pcall`; use it around operations that can genuinely fail, such as DataStore calls or external boundaries.

## External tools

- [Rojo](https://github.com/rojo-rbx/rojo) and [Selene](https://github.com/Kampfkarren/selene) are optional installed tools, not source folders to vendor.
- Install them using their official instructions or the team's approved tool manager, pin versions in the project toolchain manifest, and check the installed version before relying on a command.
- Keep Rojo project mappings and Selene configuration in the game repository. Do not copy either tool's implementation into this skill.

## Script review gate

Before running any script, inspect the complete script and its dependencies. Reject or isolate code that:
- uses unexplained `loadstring`, dynamic code downloads, obfuscation, or opaque asset/module IDs;
- sends data to unknown endpoints, collects credentials, or adds telemetry without approval;
- deletes, overwrites, publishes, purchases, or mutates live assets without explicit approval;
- assumes client input is trusted or exposes server-only state;
- contains unbounded loops, uncontrolled instance creation, or unbounded network traffic.

Run reviewed scripts only in a disposable test place or a clearly identified development copy. Save a version before substantial edits. Never test player persistence against production data.

## Verification sequence

1. Static/type check with the project's installed Luau tooling.
2. Lint with Selene if installed and configured.
3. Run in Studio with one player, then multiple players when concurrency matters.
4. Inspect Output, server/client logs, instance state, and cleanup after respawn/leave.
5. Record what was not tested. A lint pass is not a runtime pass or a security proof.

## Current Roblox references

- [Luau type checking](https://create.roblox.com/docs/luau/type-checking)
- [Remote events and callbacks](https://create.roblox.com/docs/scripting/events/remote)
- [RemoteEvent API](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent)
