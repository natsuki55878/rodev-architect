# Collectible Prototype

A tiny, non-persistent prototype to verify the skill's basic server/client split and UI path.

## Setup

1. Open a disposable Roblox Studio place, not a live production place.
2. Create a Script named `Collectible.server.lua` in `ServerScriptService` and paste the server example.
3. Create a LocalScript named `CollectibleUI.client.lua` in `StarterPlayer/StarterPlayerScripts` and paste the client example.
4. Save a version before pressing Play.

The server script creates a simple collectible Part, a ProximityPrompt, and a server-owned `leaderstats.Coins` value. The client script displays the replicated value in a small HUD. This prototype intentionally does not persist data.

## Manual test

- Start Play with one player. Confirm the HUD appears and shows 0.
- Walk to the collectible and activate the prompt. Confirm the server awards exactly 1 and the HUD updates.
- Try activating again while the collectible is hidden. Confirm no extra reward.
- Wait for the collectible to return and collect it again. Confirm the count becomes 2.
- Start a two-player local server. Confirm only one player claims each shared spawn cycle.
- Walk away and attempt activation from outside the prompt range. Confirm no reward.
- Stop Play and inspect Output for errors.

## Limitations

This is a learning prototype, not production economy code. It has no persistence, analytics, anti-abuse telemetry, purchase flow, or per-player collectible instances. The server-side distance check is defense-in-depth; keep all reward rules server-owned.
