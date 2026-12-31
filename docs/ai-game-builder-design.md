# Hybrid AI Game Builder: Design Proposal

**Status:** Design only  
**Implementation gate:** Paused until PR #9 is tested and its required validation is complete.  
**Initial target:** A small, repeatable obby-building workflow.

## 1. Product principle

The model should supply creative decisions. The application should own reliability.

The model proposes a structured plan containing the requested theme, layout, difficulty, text, colours, style, and approved changes. The application validates that plan and constructs the experience from tested components, templates, constraints, and known-safe operations.

The builder must not treat model output as trusted executable code.

## 2. Responsibility split

### Creative model layer

- Interpret the developer's natural-language request.
- Propose a theme and visual direction.
- Propose a layout and progression.
- Set intended difficulty and descriptive content.
- Suggest text, colours, and style.
- Return requested modifications as structured data.

### Reliable application layer

- Validate the plan against a versioned schema.
- Enforce allowed component types, bounds, and safety constraints.
- Build from reviewed obby pieces and templates.
- Own deterministic placement and assembly rules.
- Keep authoritative gameplay decisions on the server.
- Preview modifications and require developer approval.
- Run available checks and report their actual results.

## 3. Proposed pipeline

1. Capture the developer's request and constraints.
2. Ask the selected model for a structured plan.
3. Run a model setup test and validate the returned schema.
4. Reject malformed, unsupported, or out-of-bounds plan elements.
5. Produce a human-readable preview and change summary.
6. Obtain explicit approval before applying changes.
7. Assemble the experience using tested templates and components.
8. Run automated checks and available Studio/Rustudio tests.
9. Report passed, failed, skipped, and unverified checks.

The application should use bounded retries for invalid plans. A failed model setup test must be reported clearly. Do not silently substitute a different model or claim compatibility without evidence.

## 4. First obby UI and scripts

The first scope is deliberately limited:

| Feature | Initial implementation |
| --- | --- |
| Stage counter | Tested UI and script template |
| Timer | Server-authoritative elapsed time |
| Completion screen | Tested "You finished!" UI template |

The server owns stage progression, finish validation, and timing. Client scripts display server-provided state and must not decide whether a player has completed the obby.

Use scale-based UI layouts. Check at least representative phone and desktop viewport sizes. Avoid adding unrelated UI systems to the first release.

## 5. Change approval

Before applying a model-proposed change to an existing project, show:

- What will change
- Which objects, scripts, or systems are affected
- Any assumptions or constraints
- Validation that will run
- Known risks or unsupported requests

Wait for explicit developer approval. After applying the change, rerun relevant checks and summarize the result. Do not silently overwrite existing work.

## 6. Model comparison plan

Compare a stronger candidate model and a weaker candidate model using the same set of obby requests. Run each request multiple times per model under documented settings.

Measure:

| Metric | Meaning |
| --- | --- |
| Valid-plan rate | Share of outputs that pass schema and constraint validation |
| Successful-build rate | Share that the application can assemble without build errors |
| Playable-result rate | Share that pass the defined playability checklist |
| Cost | Model and execution cost per attempt and per successful result |
| Time | Time from request to validated result |

Keep prompts, request set, application version, templates, and evaluation criteria consistent. Report sample size and failures. Do not claim weaker-model support until results demonstrate it.

## 7. Failure handling and safeguards

- Invalid schema: reject the plan and return actionable validation errors.
- Unsupported feature: explain the limitation; do not invent an implementation.
- Out-of-bounds placement: reject or request a corrected plan within explicit limits.
- Model timeout or setup failure: report it clearly.
- Build failure: stop the affected operation, preserve existing project state, and report the failure.
- Test failure: do not label the build as validated.
- Unavailable Studio integration: distinguish repository checks from live gameplay verification.
- Repeated repair failure: stop after a bounded retry count and surface the unresolved issue.

## 8. Release gates

The builder remains paused until PR #9 has been tested as required. After that:

1. Agree on the architecture and structured-plan schema.
2. Define the allowed obby component catalogue and bounds.
3. Implement a model setup/plan validation proof of concept.
4. Test deterministic assembly using templates.
5. Add the stage counter, timer, and completion screen.
6. Test phone and desktop layouts.
7. Run the documented model comparison.
8. Publish results with clear limits and reproducible instructions.

## 9. Success criteria

The first version is successful only when:

- Valid plans are accepted and invalid plans are rejected with useful errors.
- The same validated plan produces repeatable application-side output.
- Server-owned stage, finish, and timing logic cannot be decided by the client.
- The first three UI/gameplay features work in the documented test environment.
- Phone and desktop layouts pass the defined viewport checks.
- Changes require approval before application.
- Model support claims are backed by recorded comparison results.
- Test reports distinguish executed, failed, skipped, and unverified checks.

## 10. Non-goals for the first version

- Arbitrary model-generated scripts executed directly in a live place.
- Full game generation across every genre.
- A guarantee of zero bugs.
- Claims that every model is supported.
- Silent edits to existing projects.
- Treating Python repository checks as proof of Roblox gameplay correctness.
