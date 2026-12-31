# Luau quality review checklist

Use this checklist during code review. These are review heuristics, not a Luau compiler or a substitute for Play testing.

## Correctness
- Check script class and execution location.
- Check every service and instance path.
- Check nil cases and replication timing.
- Check event connection lifetime and cleanup.
- Check respawn, removal, and repeated-event behaviour.
- Prefer explicit state transitions over loosely related booleans.

## Server authority
- Treat client arguments as untrusted.
- Validate type, range, ownership, distance, state, and cooldown on the server.
- Derive rewards, damage, prices, and inventory changes on the server.
- Make one-time actions idempotent.
- Rate-limit remotes where repeated calls could be costly or abusive.

## Luau style
- Use `local` for variables and functions unless global scope is intentional.
- Use descriptive names and narrow function responsibilities.
- Prefer `task.wait`, `task.spawn`, and `task.delay` over legacy scheduling functions.
- Avoid busy loops and unnecessary per-frame work.
- Use `--!strict` where the project is ready for strict type checking.
- Use typed function parameters and return values for reusable modules where practical.
- Avoid broad `pcall` wrappers that hide programming errors.

## Persistence
- Call DataStoreService from server scripts only.
- Handle failures and throttling.
- Use `UpdateAsync` when concurrent writes may conflict.
- Do not save on every tiny state change.
- Never treat a local test as proof that published experience persistence is configured.

## UI and accessibility
- Test touch, mouse, keyboard, and gamepad where relevant.
- Prefer `Activated` for cross-platform buttons.
- Use constraints and scale-based layout where appropriate.
- Check text clipping, safe areas, and different aspect ratios.

## Performance
- Measure before optimising.
- Prefer event-driven updates over polling.
- Cache stable references in frequently called code.
- Disconnect events when objects are removed.
- Watch remote frequency, physics object count, and expensive effects.

## Report format
For each finding, include:
- Severity: blocker, high, medium, or low.
- File and approximate line.
- Why it matters.
- A minimal suggested fix.
- Whether the finding is confirmed or heuristic.

Never describe a heuristic scan as proof that code is secure, correct, or performant.
