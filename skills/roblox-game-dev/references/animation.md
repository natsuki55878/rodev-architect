# Animation, Cutscenes, and Motion Review

Load for character animation, rigged props, cutscenes, animation markers, and motion critique.

## Build and play animations

- Confirm the rig type, joint names, avatar scale, ownership, and animation permissions before creating or reusing an asset.
- Prefer the Roblox Animation Editor for normal authoring. Generate or manipulate KeyframeSequences programmatically only when the task genuinely requires it.
- Use `Animator:LoadAnimation()`; legacy `AnimationController:LoadAnimation()` is deprecated.
- The Animator must be in Workspace before calling `LoadAnimation()`.
- The Animator should be created on the server and replicated. For a player's character, locally started tracks can replicate when the Animator is correctly server-created. For non-player models, load and start tracks on the server when replication is required.
- Set AnimationTrack priority, loop behaviour, speed, and fade times intentionally. Avoid loading duplicate tracks repeatedly.
- Use named keyframe markers for timed cues and listen through `GetMarkerReachedSignal()`. Disconnect listeners and stop tracks when their owner is removed.

## Cutscene workflow

1. Write a beat sheet: purpose, emotional change, shot order, duration, and skip behaviour.
2. Plan camera framing, subject blocking, transitions, and player-control handoff.
3. Author animation and camera timing in small passes.
4. Use markers for synchronized non-combat events such as dialogue, environmental cues, or UI changes.
5. Restore camera type, subject, input state, and character control on completion, skip, respawn, or error.
6. Test with different frame rates, respawns, and multiplayer observers.

## Motion review

Give evidence-based notes, not vague reactions. Review:
- silhouette and readability at gameplay camera distance;
- timing, spacing, easing, anticipation, and follow-through;
- balance, foot contact, ground penetration, and joint continuity;
- consistency of scale and motion between key poses;
- loop closure and transitions into/out of idle or locomotion;
- camera composition, clipping, and event timing.

For each finding, identify the timestamp or pose, explain the visible issue, suggest one concrete adjustment, and re-review the result. Do not invent problems that are not visible in the supplied evidence.

## Current Roblox references

- [Use animations](https://create.roblox.com/docs/animation/using)
- [Animator API](https://create.roblox.com/docs/reference/engine/classes/Animator)
- [AnimationTrack API](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)
- [KeyframeSequence API](https://create.roblox.com/docs/reference/engine/classes/KeyframeSequence)
- [Keyframe API](https://create.roblox.com/docs/reference/engine/classes/Keyframe)
