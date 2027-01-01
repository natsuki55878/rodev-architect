# Environment VFX and Audio

Load for atmosphere, weather, ambient particles, non-combat feedback, sound placement, and audio mixing.

This reference intentionally covers environmental and non-combat presentation only.

## Visual effects

- Choose the player's visual takeaway first: mood, location, time of day, weather, or a clear non-combat interaction response.
- Use Lighting, Atmosphere, Clouds, post-processing, local lights, and carefully layered particles to establish the environment.
- Parent ParticleEmitters to an Attachment or BasePart. Prefer Attachments when the emission origin must be precise.
- Use short, purposeful bursts for one-off feedback and conservative rates/lifetimes for continuous ambience.
- Keep particle counts, texture sizes, transparency, and update work appropriate for mobile devices.
- Make cosmetic effects client-side where possible. The server should send only the minimal authoritative event needed to trigger presentation.
- Avoid effects that obscure navigation, UI, accessibility cues, or important gameplay information.

## Audio

- Decide whether audio is positional or global. Parent positional audio to a 3D object/Attachment; use the appropriate global audio path for music and non-positional ambience.
- Roblox's newer modular Audio objects provide more control. Check current Creator Docs before choosing legacy Sound/SoundGroup patterns for a new system.
- Use distance/rolloff, volume balance, reverb, and filtering intentionally. Avoid sudden loudness spikes and overlapping loops.
- Provide volume controls and respect player settings.
- Check asset permissions and audio moderation/availability before relying on an asset ID.

## Performance and verification

- Profile on low graphics settings and mobile devices.
- Bound the number of active emitters and sounds. Stop and clean up temporary effects.
- Confirm effects do not replicate unnecessary moving Instances or create high-frequency remote traffic.
- Test positional audio from several distances and inside/outside enclosed spaces.

## Current Roblox references

- [Lighting and environment effects](https://create.roblox.com/docs/environment)
- [Atmosphere](https://create.roblox.com/docs/environment/atmosphere)
- [ParticleEmitter API](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- [Audio objects](https://create.roblox.com/docs/audio/objects)
- [Sound](https://create.roblox.com/docs/sound)
