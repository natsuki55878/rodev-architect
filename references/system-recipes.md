# Reusable Roblox system recipes

This guide is an architecture checklist for common game systems. Start with the smallest working slice, then add persistence, UI, and polish after the core behaviour is verified.

## Coin pickup

**Recommended ownership**
- Server: coin value, eligibility, award, duplicate-collection prevention, and removal.
- Client: optional sparkle, sound, floating text, and HUD animation.
- Workspace: coin instances tagged with `Coin` using CollectionService.
- Player data: a server-created `leaderstats/Coins` IntValue for a simple prototype.

**Build sequence**
1. Create one coin Part and set its `CoinValue` attribute to a positive integer.
2. Tag it `Coin`.
3. Add a Script to ServerScriptService to connect coin touch events.
4. Validate the touching character resolves to a current Player.
5. Read and validate the coin value on the server.
6. Award once, then remove the coin.
7. Test two players touching the same coin at nearly the same time.

See [the coin pickup example](../examples/coin-pickup/CoinPickup.server.lua). It is a prototype pattern, not a complete saved-economy system.

## Inventory

**Recommended ownership**
- Server: item definitions, quantities, capacity, ownership, and all mutations.
- Client: inventory display, selection requests, and visual feedback.
- ReplicatedStorage: only non-secret item display metadata that clients need.
- ServerStorage or ServerScriptService: authoritative item definitions and inventory logic.

**Build sequence**
1. Define a server-owned item catalogue with stable string IDs.
2. Decide whether capacity means unique item slots or total item count.
3. Implement server-only Add, Remove, and Get operations.
4. Validate item IDs and integer quantities against the catalogue.
5. Make failed operations return a clear result without partially mutating data.
6. Add a RemoteEvent only for client requests; the server must re-check every request.
7. Add DataStore persistence only after in-memory behaviour is correct.

Do not let the client send a new inventory table and ask the server to accept it.

## Quest progression

**Recommended ownership**
- Server: quest definitions, active state, progress, completion, and rewards.
- Client: quest journal, progress bars, notifications, and dialogue presentation.
- SharedStorage: safe display text and icons if needed.

**Build sequence**
1. Give each quest a stable ID and explicit objective type.
2. Define prerequisites and whether a quest can repeat.
3. Update progress only from trusted server gameplay events.
4. Clamp progress to the objective target.
5. Make completion idempotent so rewards cannot be granted twice.
6. Save compact quest state, not Instances or UI objects.
7. Test leaving, rejoining, repeated events, and prerequisite changes.

## Combat

**Recommended ownership**
- Client: input, camera, animation requests, and immediate non-authoritative effects.
- Server: attack eligibility, cooldown, range, line-of-sight policy, target validation, damage, and defeat state.

**Build sequence**
1. Define attack states and legal transitions.
2. Let the client request an attack, never declare a hit or damage amount.
3. Check character state, equipped weapon, cooldown, and target on the server.
4. Derive damage from server-owned configuration.
5. Rate-limit requests and reject malformed arguments.
6. Add hit feedback after the server confirms the result.
7. Test latency, repeated requests, respawns, and multiple attackers.

## General system boundaries

- Keep authoritative state on the server.
- Keep presentation and input on the client.
- Keep reusable logic in ModuleScripts with a clear execution boundary.
- Avoid making every system depend on one giant manager.
- Add persistence only after the in-memory rules are stable.
- Document exact instance paths and script classes in every implementation plan.
- Treat every example as a starting point that must be adapted and tested in the target place.
