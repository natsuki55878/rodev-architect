# Roblox Studio desktop workflows

This guide covers manual workflows and connected desktop integrations.

## Inspect before editing

1. Open Explorer and locate the relevant service or object.
2. Confirm the exact instance name and class.
3. Open the script and inspect existing logic before changing it.
4. Check View > Output for existing errors.
5. Identify whether the requested behaviour belongs on the server or client.

## Common script locations

| Purpose | Typical location | Class |
|---|---|---|
| Server game rules | `ServerScriptService` | Script |
| Shared remotes/modules | `ReplicatedStorage` | RemoteEvent / ModuleScript |
| Client input and camera | `StarterPlayer/StarterPlayerScripts` | LocalScript |
| Character-specific client logic | `StarterPlayer/StarterCharacterScripts` | LocalScript |
| UI behaviour | `StarterGui` | LocalScript |
| Server-only assets | `ServerStorage` | Models / folders / modules |

These are conventions, not mandatory layouts. Inspect the project before deciding where code belongs.

## Verify a change

1. Save the place or use the project's normal source-control workflow.
2. Open Output and clear or note earlier messages so new errors are distinguishable.
3. Start Play mode.
4. Exercise the feature, including expected failure cases.
5. Test a second player when networking or shared state is involved.
6. Stop Play mode and inspect Output again.
7. Record any untested cases honestly.

## Mobile and desktop UI

Use Studio's device emulation to inspect a narrow phone layout and a wide desktop layout. Check text legibility, safe-area spacing, button reachability, and touch activation. Do not rely on hover-only interactions.

## No connected integration

If no desktop automation is available, give the user exact Explorer paths, object classes, full code, and the next test step. Do not claim that you changed the user's local Studio project.
