---
name: roblox-game-dev
description: Plan, build, review, and test Roblox experiences with Luau, Roblox Studio, and compatible external tools. Load only the task-specific reference needed.
---

# Roblox Game Dev

A focused, team-wide Roblox development skill. Inspect the existing place and conventions before proposing changes. Make the smallest reversible change that meets the request.

## Route by task

Load only the reference(s) needed for the current task:

- Luau scripts, services, remotes, debugging, code review, or tests: [references/scripting.md](references/scripting.md)
- Player profiles, saving, migrations, session locking, or ProfileStore: [references/data.md](references/data.md)
- ScreenGui, input, responsive layouts, reactive state, or Fusion: [references/ui.md](references/ui.md)
- Terrain, greyboxing, maps, props, models, packages, or streaming: [references/maps-models.md](references/maps-models.md)
- Environment effects, particles, ambience, spatial audio, or sound mixing: [references/vfx-sfx.md](references/vfx-sfx.md)
- Character motion, animation assets, cutscenes, timing, markers, or animation review: [references/animation.md](references/animation.md)

For cross-discipline work, load only the two or three references directly involved. Do not load every reference by default.

## Non-negotiable workflow

1. **Inspect:** identify the open place, relevant instances, script paths, project conventions, installed tool versions, and current errors. Never assume a path exists.
2. **Plan:** state the intended behaviour, exact instance/script locations, client/server split, risks, and test plan.
3. **Review before running:** read every script that will be executed or changed. Check its purpose, permissions, network access, dynamic code loading, destructive actions, secrets, and side effects. Do not run obfuscated or unexplained code. Ask before publishing, deleting, overwriting, or accessing live player data.
4. **Implement:** preserve unrelated content, keep server authority for important state, validate untrusted input, and avoid unnecessary dependencies.
5. **Verify:** run static checks first, then a small isolated Studio playtest when available. Inspect Output and the changed DataModel.
6. **Report:** separate edits, tool-call success, static checks, and observed gameplay results. Never claim a runtime test passed unless it was actually observed.

## Tool and dependency policy

- Roblox Studio and Rustudio are editing/test environments, not proof that a feature works. Discover the connected tools and their current schemas before use.
- Rojo, Selene, ProfileStore, and Fusion are **external tools/dependencies to install and version-check**. Do not vendor, copy, or recreate their source code in this skill.
- Use a project's existing framework when possible. Do not introduce a dependency solely because it appears in a reference.
- Use official Roblox Creator documentation when APIs, replication behaviour, limits, or deprecations are uncertain. Current engine documentation overrides older examples and upstream skill notes.
- Treat marketplace assets, downloaded projects, scripts, plugins, and generated code as untrusted until inspected. Do not execute setup scripts before reviewing them.

## Definition of done

A change is complete only when its scope is clear, code has been reviewed, the relevant checks have been attempted, and remaining limitations are stated. For a prototype, test at least one happy path and the most important failure/edge path. If Studio or a required tool is unavailable, record that as a blocked test rather than inventing a pass.
