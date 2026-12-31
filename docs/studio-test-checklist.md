# Roblox Studio gameplay test checklist

**Status:** Not yet run. Keep every Actual result field blank until a person performs the test in Roblox Studio.

Record the Studio version, test date, tester, and place version before testing. Use a separate unpublished test place and at least two test players where specified.

## Tycoon

| Test | Steps | Expected result | Actual result |
| --- | --- | --- | --- |
| Shared cell sizing | Add templates with different footprints to `ServerStorage/TycoonItems`; generate and run the tycoon system. Purchase the smaller and larger items. | Every item uses the same grid-cell spacing based on the largest template. Items do not overlap. | |
| Vertical placement | Include a tall model and a short model. Purchase both. | Each item's bounding-box bottom rests on the plot top; neither sinks into nor floats above the plot. | |
| Minimum plot size | Use a plot smaller than the largest template footprint plus 8 studs in X and Z, then try a valid plot at or above that minimum. | The undersized plot is rejected with the required minimum dimensions in the warning. The valid plot accepts at least one item. | |
| Multi-item capacity and boundaries | Use several templates and a plot sized for multiple cells. Purchase until full. | Items remain within the assigned plot, do not overlap, and a full plot rejects further purchases. | |
| Separate player plots | Start a two-player Studio test and make each player purchase an item. | Each player receives a different plot and their items remain on that plot. | |

## Coins

| Test | Steps | Expected result | Actual result |
| --- | --- | --- | --- |
| Normal pickup | Create `leaderstats/Coins`, tag an anchored test Part with `Coin`, and touch it. | Coins increase by the configured value and the coin is removed. | |
| Duplicate touch | Have multiple body parts touch the same coin at nearly the same time. | The coin awards only once. | |
| Dead character | Set a test character's Humanoid health to zero and bring it into contact with a fresh coin. | No reward is granted to the dead character. | |
| Tag removal | Remove the `Coin` tag from a live coin, then touch it. | The removed tag no longer triggers a reward; its touch connection is disconnected. | |

## Vehicles

| Test | Steps | Expected result | Actual result |
| --- | --- | --- | --- |
| Normal spawn | Use a vehicle model with a PrimaryPart and a low profile. Trigger the spawn prompt. | The vehicle spawns with its bottom just above the spawn surface and does not intersect the ground. | |
| Tall vehicle | Repeat with a substantially taller vehicle model. | The vehicle's bottom remains just above the spawn surface; the fixed-height sinking issue does not occur. | |
| Blocked spawn | Block every candidate spawn position with anchored Parts, then trigger the prompt. | No vehicle spawns and the server warns that no clear position is available. | |
| Existing vehicle overlap | Use a two-player Studio test and spawn vehicles close together. | The overlap check rejects occupied candidate positions; spawned vehicles do not overlap. | |
| External deletion | Delete a player's spawned vehicle from Explorer during Play, then trigger the prompt again. | The player can spawn a replacement; the destroyed vehicle is no longer retained in the active record. | |

## Obby

| Test | Steps | Expected result | Actual result |
| --- | --- | --- | --- |
| Sequential checkpoints | Create numbered checkpoint Parts 1 and 2; touch 1, then 2. | The player's Stage advances to 1 and then 2. | |
| Out-of-order checkpoint | Reset Stage, then touch checkpoint 2 before checkpoint 1. | Stage does not skip ahead. | |
| Respawn | Reach checkpoint 2, reset the character. | The character respawns at checkpoint 2. | |

## Test record

- Studio version:
- Test date:
- Tester:
- Test place version / commit:
- Notes / bugs found:
