# Credits and Source Record

This skill is an original, consolidated set of team instructions. It rephrases general workflows and links to primary documentation; it does not bundle upstream source code, plugins, models, textures, audio, or animation assets.

## Sources consulted and what was adapted

| Source | Material adapted | Changes made |
|---|---|---|
| 1nird/Map-and-Model | World blockout, map organization, model assembly and review concepts | Rewritten as a concise maps/models reference; added current Roblox streaming, package, and performance guidance. No assets or code copied. |
| 1nird/animations-cutscenes-skill | Animation planning, keyframe timing, cutscene beats, marker-based synchronization | Rewritten for general character motion and cutscenes; excluded combat-specific material; checked playback guidance against current Animator docs. No code/assets copied. |
| 1nird/rxz-animation-critic | Evidence-based animation review and iteration | Generalized critique to silhouette, timing, spacing, foot contact, continuity, loops, and camera framing. No code/assets copied. |
| Roblox/roblox-studio-agent-plugin | Studio inspection, script reading/search, controlled editing, and playtest workflow | Kept as tool-use guidance only; added an explicit review-before-run gate and honest test reporting. No plugin code copied. |
| gamedev-skills/awesome-gamedev-agent-skills | Router pattern and task-specific, just-in-time reference loading | Reduced to six Roblox disciplines and a short dispatcher. No upstream skill files copied. |
| MadStudioRoblox/ProfileStore | Player profile lifecycle, session ownership, and session-locking concepts | Added version checks and current DataStore guidance. ProfileStore remains an external dependency; no source code copied. |
| rojo-rbx/rojo | Filesystem/project sync as an optional development workflow | Documented as an installable external tool; no source code copied. |
| Kampfkarren/selene | Static linting as part of the verification sequence | Documented as an installable external tool; no source code copied. |
| dphfox/Fusion | Reactive UI as an optional architecture | Added version-aware adoption guidance; Fusion remains an external dependency; no source code copied. |
| Roblox Creator Hub | Current API, security, data, UI, environment, streaming, audio, and animation behaviour | Used as the authority when older examples or upstream notes differ. Links are in the relevant references. |

Some submitted effect-oriented material was not incorporated. The VFX/SFX reference is limited to environmental ambience, weather, particles, audio, and non-combat feedback. No combat effects, scripts, or assets were imported.

## Current-documentation conflict resolutions

- **Animation loading:** older patterns that call `AnimationController:LoadAnimation()` are outdated. Current Creator Docs mark it deprecated; use `Animator:LoadAnimation()`. The Animator must be in Workspace before loading, and the server should create the Animator so replication works.
- **Audio architecture:** older Sound/SoundGroup patterns remain documented, but current Creator Docs recommend the newer modular Audio objects for new systems. The reference keeps legacy notes only for compatibility.
- **Data concurrency:** use `UpdateAsync` for atomic read-modify-write cases that can race across servers. Its transform callback cannot yield. This is more precise than blanket advice to use `SetAsync` for all saves.
- **UI sizing:** use current `AutomaticSize`, layout, and constraint behaviour rather than fixed-pixel assumptions. Verify long text and multiple device sizes.

## License and notice retention

The upstream license and notice files available at the checked repository paths are preserved under `third_party/licenses/`. The original RoDev Architect repository license remains unchanged.

Preserved files:
- Roblox Studio Agent Plugin: MIT `LICENSE`.
- awesome-gamedev-agent-skills: Apache-2.0 `LICENSE` and `NOTICE`.
- ProfileStore: Apache-2.0 `LICENSE`.
- Rojo: MPL-2.0 `LICENSE.txt`.
- Selene: MPL-2.0 `LICENSE.md`.
- Fusion: MIT `LICENSE`.
- One excluded effect reference: MIT `LICENSE` retained for license-record completeness only; no code or assets used.

No root LICENSE or NOTICE file was found for the three 1nird references above at the checked `LICENSE`, `LICENSE.md`, and `NOTICE` paths. Their code and assets were not copied. Recheck upstream licensing before redistributing any of their materials.

## Original work and modifications

- Consolidated overlapping guidance into one skill with six lazy-loaded references.
- Added explicit inspect-before-edit and review-before-run requirements.
- Added server-authority, data safety, accessibility, mobile performance, and truthful verification rules.
- Reconciled API guidance with current Roblox Creator Hub documentation.
- Added a small collectible prototype for controlled Studio verification.
