---
name: roblox-worldbuilding
description: Plan Roblox maps, greyboxes, props, models, terrain, and textures with spatial validation and asset provenance checks.
---

# Roblox Worldbuilding

Use this skill for level layouts, map generation, prop placement, terrain, 3D models, and texture workflows.

## Workflow

1. Identify the game loop, player scale, traversal abilities, camera, target devices, and intended map mood.
2. Inspect the existing place and asset conventions before changing the world.
3. Create a structured layout specification with zones, landmarks, paths, spawn points, hazards, vertical changes, and sightlines.
4. Greybox first. Validate traversal, spawn safety, visibility, and playable boundaries before adding detail.
5. Add models and textures only after checking source, permissions, scale, collision, pivot, and performance.
6. Verify the result in Studio using real movement and camera views when possible.

## Spatial checks

- Check spawn-to-objective paths, jump reach, slope and stair traversal, collision clearance, and fall recovery.
- Consider mobile camera framing and device memory.
- Use raycasts or measured movement where available. Label unmeasured estimates as estimates.
- Avoid decorative detail before the core route is playable.

## Asset pipeline

- Distinguish editable source models from exported meshes.
- Check triangle/mesh complexity, texture resolution, collision fidelity, pivots, and LOD strategy.
- Never claim an external mesh or texture generation service succeeded without an observed result.
- Do not redistribute third-party assets or extracted effect/texture packs without permission.

## Output

Produce a map specification, hierarchy proposal, build sequence, validation checklist, and explicit asset/licence notes. If a spatial check cannot be performed, state the limitation.
