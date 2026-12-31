# Performance review checklist

## Server
- Avoid expensive work for every player every frame.
- Cache stable references.
- Use event-driven updates.
- Batch persistence sensibly and handle DataStore failures.
- Validate remotes and rate-limit spam.

## Client
- Avoid large amounts of unnecessary UI and effects.
- Stop animations and disconnect connections when no longer needed.
- Avoid repeated full-tree searches in frequent callbacks.
- Keep visual effects proportional to gameplay value.

## Physics and world
- Reduce unnecessary unanchored assemblies.
- Avoid excessive constraints and collision checks.
- Use collision groups intentionally.
- Profile before making speculative optimizations.

A performance review should identify evidence, likely impact, and a safe proposed fix. Do not claim a bottleneck without measurement or a clear code-level reason.
