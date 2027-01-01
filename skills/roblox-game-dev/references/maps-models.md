# Maps, Terrain, and Models

Load for level design, greyboxing, props, model assembly, world organization, and environment performance.

## Build the space before decorating it

- Translate the gameplay loop into a blockout: spawn, routes, landmarks, interaction zones, boundaries, and return paths.
- Validate scale, sightlines, navigation, spawn safety, and camera clearance with simple geometry before adding detail.
- Keep a consistent naming and folder convention. Group reusable assemblies into Models and set pivots intentionally.
- Use meaningful collision, query, and touch settings. Decorative geometry should not accidentally block movement or interaction.
- Separate static environment content from dynamic gameplay objects where practical.
- Use tags/attributes for reusable classification instead of brittle name scans.

## Asset and model review

- Inspect every imported model's hierarchy, scripts, constraints, welds, collision, textures, mesh complexity, and external dependencies.
- Do not run scripts embedded in downloaded models or plugins before reviewing them.
- Confirm asset ownership, permitted use, and attribution requirements. Do not assume a public asset is free to redistribute.
- Prefer reusable Packages for team-shared assets when versioning and update behaviour are useful.
- Avoid unnecessary part counts, high-detail collision meshes, oversized textures, and invisible instances that still consume resources.

## Streaming and performance

- Check whether Workspace instance streaming is enabled and test code that assumes Workspace descendants are always present on clients.
- Avoid assuming distant models have streamed in. Use bounded waits and handle absent instances.
- Keep ReplicatedStorage limited to content clients need; store server-only or not-yet-needed content appropriately.
- Measure join time, memory, frame time, and network cost before optimizing.
- Test on lower-end mobile hardware or representative device emulation.

## Review checklist

- Can a new player understand where to go?
- Are paths, landmarks, and interaction distances readable?
- Do models have correct pivots and sensible collision?
- Does the environment remain navigable when content streams in/out?
- Are imported scripts and assets reviewed and credited?

## Current Roblox references

- [Instance streaming](https://create.roblox.com/docs/workspace/streaming)
- [Performance optimization](https://create.roblox.com/docs/performance-optimization/improve)
- [Packages](https://create.roblox.com/docs/projects/assets/packages)
