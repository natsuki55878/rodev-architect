# Player Data and Persistence

Load for saving, player profiles, inventories, progression, migrations, or session conflicts.

## Start with the actual requirement

- Decide what must persist, what is temporary, and what is globally shared.
- Keep DataStore access on the server. Use MemoryStore for short-lived, frequently updated ephemeral data rather than treating a DataStore as a live cache.
- Use a separate published test experience for persistence tests. Studio API access can reach the same data as a live experience; never casually test against production keys.

## DataStoreService

- Wrap network-backed DataStore operations in `pcall` and handle failures explicitly.
- Prefer `UpdateAsync` when multiple servers may update the same key or when a read-modify-write must be atomic. Its transform callback must not yield.
- Keep transform callbacks deterministic and limited to transforming the current value. Do not call `task.wait`, perform remote calls, or mutate unrelated state inside them.
- Use `SetAsync` only when last-writer-wins behaviour is acceptable.
- Design for throttling, transient errors, unknown write outcomes, retries, and player departure during a save.
- Version the schema. Validate loaded data, apply safe defaults, and write explicit migrations for older versions.
- Do not save on every tiny change. Batch meaningful updates and respect request budgets.

## ProfileStore

ProfileStore is an optional external dependency, not code to copy into this skill.

- Install it from the [maintained ProfileStore repository](https://github.com/MadStudioRoblox/ProfileStore) or its official Roblox distribution; pin the version and inspect the exact API before integration.
- It is designed around player profiles and session ownership/locking. It is not a global leaderboard or a general high-frequency shared-state database.
- Follow the installed version's documented lifecycle: start a session, handle session-start failure, reconcile defaults where appropriate, respond to session end, and end the session when the player leaves.
- Do not assume an older ProfileService API is interchangeable with ProfileStore.
- Keep all profile mutation on the server. Validate every value before it enters persistent state.

## Test checklist

- New player receives a valid default schema.
- Returning player loads the expected schema and migration.
- Corrupt or incomplete data is handled without crashing.
- A simulated DataStore failure does not silently reset progress.
- Two sessions cannot overwrite each other's newer data.
- Player departure and server shutdown release sessions safely.
- Tests use a separate data namespace/experience, never production player records.

## Current Roblox references

- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
- [Player data and purchasing architecture](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
- [UpdateAsync API](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore)
- [Data store errors and limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)
