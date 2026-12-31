---
name: roblox-animation
description: Design and implement Roblox character animation, keyframe sequences, emotes, locomotion, and cinematic cutscenes.
---

# Roblox Animation and Cutscenes

Use for character motion, animation assets, combat actions, emotes, locomotion, camera choreography, dialogue timing, and cutscenes.

## Animation workflow

1. Identify rig type, joints, animation priority, loop behaviour, target action, and intended runtime context.
2. Inspect the rig and existing animation setup before editing.
3. Break an action into readable beats: anticipation, action, contact or peak, follow-through, recovery.
4. Define key poses and timing before generating detailed curves.
5. Check joint axes, pose continuity, root motion, foot contact, support, and loop seams.
6. Preview the animation in Studio and verify blending with idle, walk, and other relevant tracks.

## Cutscene workflow

- Write a shot list with duration, camera position, movement, focal target, dialogue, and transition.
- Maintain screen direction and eyelines across cuts.
- Keep camera movement smooth and provide a skip path where appropriate.
- Save and restore the player's camera state and input behaviour after the cutscene.
- Design framing for mobile screens and different aspect ratios.
- Keep gameplay state and reward decisions on the server; camera presentation is client-side.

## Verification

Check missing keys, invalid rig references, abrupt joint changes, foot sliding, floor penetration, poor timing, loop discontinuities, camera clipping, and failure to restore camera state.

Do not claim an animation is polished solely because its data passes validation. Visual review and playtesting remain necessary.
