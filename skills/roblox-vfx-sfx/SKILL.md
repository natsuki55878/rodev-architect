---
name: roblox-vfx-sfx
description: Plan, implement, inspect, and verify Roblox visual and sound effects, including particles, beams, trails, lighting, camera feedback, ambience, and UI sounds.
---

# Roblox VFX and SFX

Use this skill when the task involves visual effects, particles, trails, beams, impact feedback, ambience, sound effects, or effect libraries.

## Workflow

1. Clarify the intended player-facing effect, trigger, duration, style, and target device performance.
2. Inspect existing effect assets, attachments, emitters, sounds, and conventions before creating replacements.
3. Design a reusable effect definition: components, attachment points, timing, colors, scale, sound, and cleanup.
4. Separate server-authoritative triggers from client-side presentation. The server validates gameplay events; clients render effects where appropriate.
5. Prefer pooled/reusable instances for frequent effects. Bound particle counts, lifetime, sound concurrency, and remote frequency.
6. Preview in Studio and test with representative camera distance and device constraints.
7. Report which assets were actually loaded and played. Never claim a sound is usable based only on a catalogue search.

## VFX guidance

- Use ParticleEmitter, Attachment, Beam, Trail, Highlight, Light, and TweenService where appropriate.
- Configure emission rate, burst count, lifetime, speed, spread, drag, size, transparency, color, and orientation deliberately.
- Use attachments and local offsets for stable placement.
- Avoid unbounded emitters, excessive transparent parts, and per-frame creation/destruction.
- Keep an effect's gameplay meaning clear: visual feedback must not be treated as authoritative hit confirmation.

## SFX guidance

- Define sound role, asset provenance, volume range, rolloff, playback speed, loop behaviour, and concurrency.
- Verify candidate assets in the target Studio session when possible. Asset search results do not prove permission, availability, or successful playback.
- Respect Creator Store terms and asset ownership/permission requirements.
- Do not invent asset IDs or imply an upload occurred when it did not.

## Output

Provide an effect breakdown, exact instance placement, trigger path, client/server responsibility, performance budget, and verification status. If no Studio tool is available, provide a manual build plan.
