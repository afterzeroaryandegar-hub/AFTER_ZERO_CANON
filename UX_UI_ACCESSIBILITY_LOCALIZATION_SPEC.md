# AFTER ZERO — UX, UI, Accessibility & Localization Specification

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: derived from approved GDD sections 14–19, MVP 0.1, D-012, D-013 and the approved P0 technical architecture.
- Scope: full-product UX direction with an explicit MVP 0.1 implementation boundary.
- This document specifies interaction and presentation behavior. It does not approve new gameplay systems, change product identity, or expand MVP scope.

## 1. Purpose and governing principles

This specification converts the approved product-level UX direction into implementable information architecture, interaction contracts, accessibility requirements, localization rules and validation criteria.

The interface must:
1. Keep the player oriented and informed without covering the world unnecessarily.
2. Present information at the moment and level of detail required by the current activity.
3. Keep gameplay rules in gameplay systems; UI presents state and issues commands.
4. Support keyboard/mouse and common game controllers without making either a second-class input method.
5. Make critical information available through more than one sensory channel where practical.
6. Support scalable text, configurable interface size, subtitles, remapping, warning controls and visual/audio comfort options.
7. Be localization-ready from the first production UI, including Persian right-to-left layout.
8. Remain readable at the target machine's practical resolutions and low graphics settings.
9. Avoid turning community management and survival into a dense spreadsheet or continuous micro-management task.
10. Preserve the distinction between approved product behavior, proposed interaction details and implementation evidence.

### 1.1 Authority and precedence

When requirements conflict, use this order:
1. Approved product decisions in GDD.md and DECISIONS.md.
2. Approved MVP 0.1 scope and acceptance criteria in MVP.md.
3. Approved technical architecture for MVP/P0.
4. This proposed specification for details not already decided.
5. Prototype evidence and usability findings, which may motivate a proposed revision but cannot silently rewrite approved product decisions.

A proposal in this document is not approved merely because it is detailed. Any change to product identity, core rules or MVP scope requires Product Owner approval.

## 2. Scope boundaries

### 2.1 Full-product UX scope

The long-term product may require:
- contextual gameplay HUD;
- interaction prompts and feedback;
- inventory and item inspection;
- map, journal and objective information;
- character and survivor status;
- safehouse and community management;
- faction, trade and expedition interfaces;
- settings, accessibility and input configuration;
- save/load and session flow;
- subtitles, dialogue and narrative presentation;
- localization and RTL layout.

The presence of a category here does not authorize its implementation in MVP 0.1.

### 2.2 MVP 0.1 interface scope

MVP includes only:
- essential HUD for Health, Hunger and Thirst;
- interaction prompt needed for doors, loot containers and Safehouse;
- basic inventory presentation and item consumption;
- Pause interface;
- minimum feedback for damage, threat and interaction;
- essential environment and threat audio;
- keyboard/mouse input, with the architecture kept compatible with controller support.

The full map, journal, faction panels, survivor management, trading screens, advanced accessibility suite, dialogue browser and full settings taxonomy are not MVP acceptance requirements unless specifically needed to complete the approved vertical slice. Do not add them as scope expansion.

## 3. UX model and player activity contexts

The UI is organized around activity contexts rather than permanently visible application panels.

### 3.1 Contexts

| Context | Primary player intent | UI density |
|---|---|---|
| Explore | Move, observe, navigate, identify danger | Minimal |
| Interact | Understand target and available action | Local/contextual |
| Scavenge | Inspect and collect useful resources | Focused panel |
| Combat / evade | Read immediate threat and player condition | Minimal, high priority |
| Safehouse | Rest, recover and manage the immediate shelter loop | Focused |
| Plan / manage | Review map, journal or community information in the full product | Structured, information-rich |
| Pause / settings | Suspend play and change configuration | Full-screen or modal |

Only Explore, Interact, Scavenge, Combat/Evade, Safehouse and Pause are relevant to MVP 0.1. Other contexts are future-product design targets.

### 3.2 Context transition rules

- Opening a focused panel must not accidentally trigger a nearby world interaction.
- Closing a panel returns the player to the prior gameplay context without changing world state unless a confirmed command did so.
- A panel must clearly communicate whether gameplay time is paused, slowed or continuing. For MVP, Pause suspends gameplay progression according to the approved session architecture.
- UI transitions must not hide a newly actionable threat without a clear reason.
- The active input device may change at any time; prompts and glyphs update without resetting focus or losing the current selection.
- When a controller disconnects, the interface must not silently execute an action. It should retain safe focus and allow keyboard/mouse recovery.

## 4. Information architecture

### 4.1 Global structure

The proposed top-level information hierarchy is:

- **In-world layer:** world-space interaction affordances and contextual feedback.
- **Gameplay HUD:** immediate player condition, interaction prompt and high-priority alerts.
- **Focused activity panels:** inventory, loot, Safehouse and future management panels.
- **Meta layer:** pause, settings, accessibility, input mapping and save/session actions.
- **Narrative layer:** dialogue, journal and objectives, introduced beyond MVP as content requires.

Do not expose every system as a permanent top-level menu item. A panel should exist because it supports a recurring player task, not because a subsystem exists in the design documentation.

### 4.2 Navigation model

- The player should be able to return to active gameplay with one predictable cancel/back action from ordinary panels.
- Panel navigation must have a visible hierarchy and stable back behavior.
- Nested panels should be shallow. Avoid more than three navigation levels for common tasks.
- Destructive or irreversible actions require a clear confirmation step and explicit consequence wording.
- The same command must not have different consequences solely because the player opened the same panel from a different entry point.
- A closed panel must restore sensible focus to its opener or the nearest valid control.

### 4.3 Focus and selection

- Exactly one control is the primary keyboard/controller focus target at a time.
- Focus must be visually distinct from hover, selection and disabled states.
- Focus order follows visual reading order and task priority.
- No essential action may be available only through hover.
- When content changes dynamically, focus must remain on the same logical item where possible; otherwise move to a predictable nearby item and announce the change through supported feedback.
- Mouse users may point directly, but keyboard/controller users must be able to reach every actionable control.

## 5. Gameplay HUD

### 5.1 HUD principles

- The default HUD is restrained and world-first.
- Persistent indicators are limited to information needed for immediate decisions.
- Detailed values are available on demand where appropriate; do not force constant monitoring of every simulation variable.
- HUD elements must not overlap the player, nearby interactables or critical threat silhouettes.
- The HUD must adapt to supported aspect ratios and UI scale without clipping.

### 5.2 MVP HUD

MVP HUD contains:
- Health state;
- Hunger state;
- Thirst state;
- contextual interaction prompt;
- brief, prioritized feedback for damage and relevant threat events.

Health, Hunger and Thirst must use readable iconography plus text or another unambiguous non-color cue. Exact bars, numeric values, thresholds, warning colors and layout remain tuning decisions to be tested; this document does not invent gameplay thresholds.

Fatigue, Exposure, Infection timers and advanced medical state are not MVP HUD requirements. The GDD's full-product needs do not override MVP.md.

### 5.3 Full-product HUD candidates

Potential future indicators include:
- fatigue and environmental exposure when they materially affect immediate decisions;
- active infection stage and treatment urgency, only when the player has reliable knowledge of that state;
- current weapon/action state;
- contextual objective or navigation cues;
- urgent community or world alerts.

Each candidate must pass a necessity test: does it change an immediate decision, and can it be communicated more effectively in a contextual panel? If not, keep it out of the persistent HUD.

**Recommended full-product HUD baseline — Proposed:**
- Persistent: health state, current action/weapon state when relevant, contextual interaction prompt, and only the highest-priority current alert.
- Contextual/on-demand: Hunger, Thirst, Fatigue, Exposure, infection stage, detailed injury and medical information in the survival/character panel; surface a concise warning only when a threshold changes the immediate decision.
- No permanent minimap, full-screen status dashboard, or continuously visible meter for every survival variable.
- Community alerts appear only when they require a timely player decision; routine status remains in the community panel.
- Map and journal are opened manually. The map displays known information and freshness, not automatic omniscient GPS or hidden-resource markers.

### 5.4 Alerts and notifications

Alerts are classified by urgency:
- **Critical:** immediate threat to life or irreversible imminent consequence.
- **Important:** meaningful state change requiring timely attention.
- **Informational:** non-urgent confirmation or discovery.
- **Ambient:** optional world feedback, not a notification stack.

Rules:
- Critical alerts may interrupt low-priority UI but must not repeatedly obscure active play.
- Important alerts should be brief and dismissible or expire when no longer relevant.
- Informational feedback should be compact and should not accumulate indefinitely.
- Ambient feedback should prefer world/audio cues over text popups.
- Do not use color alone to distinguish urgency.
- Repeated equivalent alerts should be coalesced or rate-limited.
- The same event must not produce duplicate messages from both gameplay and UI layers.

## 6. Interaction and affordance design

### 6.1 Shared interaction contract

The approved technical architecture defines the MVP interaction contract:
- `can_interact(actor)`
- `get_interaction_prompt(actor)`
- `interact(actor)`

The UI reads eligibility and prompt information from the target through the interaction controller. It does not decide whether an interaction is valid and does not apply gameplay effects.

### 6.2 Prompt behavior

- Show a prompt only when a valid target is in range and eligible, or when a short explanation is needed for a nearby but unavailable action.
- The prompt names the action and target clearly; avoid generic labels such as “Use” when a more specific verb is known.
- Show the current input glyph and update it when the active device changes.
- If the action is unavailable, provide a concise reason when the reason is known and useful.
- Do not show a prompt through a blocking wall or when line-of-sight rules make the target unreachable.
- Prompt placement must avoid covering the target's important visual features.
- A prompt must not imply that the action has succeeded before the gameplay system confirms it.

### 6.3 Interaction feedback

Successful actions receive immediate confirmation through a suitable combination of animation, sound and concise UI feedback. Failed actions should distinguish:
- out of range;
- blocked or inaccessible;
- invalid state;
- missing required item or condition;
- action currently unavailable.

Only reasons supported by authoritative gameplay state may be displayed. Do not invent explanations in the presentation layer.

## 7. Inventory and scavenging UX

### 7.1 Inventory model

The approved product direction is weight and carry-capacity based, not a physical grid or slot puzzle. UI must not imply that spatial placement, Tetris-like packing or slot count is the governing capacity rule.

The Proposed baseline is 25 kg normal capacity (15 kg base +10 kg standard carry pack) and a clear Overloaded state above that threshold; the exact gameplay effects are defined in FULL_GAME_DESIGN_COMPLETION_BASELINE.md and remain subject to prototype validation. The interface should present:
- item identity;
- quantity;
- relevant category;
- weight or capacity contribution when available;
- condition or durability only for items where that state exists;
- available action(s), such as consume, equip or inspect, only when supported.

### 7.2 Item presentation

- Use consistent icon or image framing and readable item names.
- Item categories should support scanning but must not replace explicit names.
- Important differences (loaded/unloaded, damaged/usable, perishable/non-perishable) require text or symbols, not color alone.
- Sorting and filtering are proposed full-product affordances; MVP may use a small fixed list.
- Do not display hidden or unknown item properties as facts.
- Descriptions should explain function and meaningful trade-offs, not repeat the item name.

### 7.3 Scavenging flow

1. Identify the container or resource source.
2. Open a focused loot view or use the approved direct interaction flow.
3. Review available items and relevant capacity feedback.
4. Collect a selected item or supported set.
5. Confirm collection and any capacity restriction.
6. Return to the world without losing spatial orientation.

For MVP, simplify the flow to the minimum interaction that makes looting understandable and testable. Do not add sorting, filters, comparison matrices or bulk-management workflows unless required by usability evidence.

### 7.4 Consumption

- Consumption must be an explicit player command.
- Show the item and expected category of effect before confirmation when the consequence is not obvious.
- The UI requests consumption; the authoritative item/survival systems validate and apply it.
- A successful consumption removes or decrements the item only after the gameplay system confirms success.
- Failure must preserve the item and explain the known reason.

## 8. Map, journal and future management interfaces

These are full-product design targets, not MVP 0.1 commitments.

### 8.1 Map

The map should support orientation and planning without revealing information the player has not legitimately learned.

Potential layers:
- known streets and landmarks;
- explored / unexplored areas;
- player location and known safe routes;
- known threats and recently reported activity;
- known shelters, communities and discovered points of interest.

Rules:
- distinguish confirmed observation from rumor, stale report and unknown information;
- show the age or freshness of time-sensitive reports;
- do not reveal hidden faction control or resources without an information source;
- allow the player to filter layers and avoid excessive marker density;
- map markers must be keyboard/controller selectable and have text labels or descriptions.

### 8.2 Journal and objectives

- Separate active objectives, completed records, discovered notes and unverified rumors.
- Attribute claims to their source where possible.
- Do not present an NPC's belief as world truth.
- Preserve player-authored or discovered context without requiring the player to read long logs during active danger.
- Quest state and objective truth are owned by narrative/gameplay systems; the journal is a projection of that state.

### 8.3 Community and faction management

Future management UI should emphasize decisions and consequences rather than raw simulation metrics.

- Present urgent needs and actionable exceptions first.
- Group routine information and provide summaries.
- Show assignment, availability and outcome states clearly.
- Explain the known cost, risk and expected time of delegated tasks.
- Do not require the player to approve every routine NPC action.
- Respect the approved principle that survivors generally cooperate and disobedience is exceptional.
- Never expose internal AI scores as if they were meaningful player-facing facts.

### 8.4 Trade and economy

Future trade UI should:
- show what each party offers and requests;
- show quantity and known condition;
- communicate exchange balance without implying a universal currency unless one is approved;
- distinguish confirmed price/value from estimates or faction-specific claims;
- make final confirmation explicit;
- prevent accidental irreversible bulk exchange.

## 9. Input and control UX

### 9.1 Device support

The product direction requires keyboard/mouse and common controllers. MVP architecture should avoid assumptions that prevent later controller support, while MVP acceptance remains bounded by MVP.md.

### 9.2 Input abstraction

- Gameplay actions use semantic action names, not hard-coded physical keys in UI logic.
- UI navigation actions are distinct from gameplay actions.
- Context-sensitive prompts resolve the current binding for the active device.
- Rebinding must detect conflicts and explain whether the conflict is allowed, shared or blocking.
- A binding change takes effect predictably and can be reverted.
- The UI must provide a safe default reset path.

### 9.3 Keyboard and mouse

- Every essential action has a visible binding in the relevant context.
- Pointer interaction and keyboard focus must coexist without focus jumping unexpectedly.
- Mouse sensitivity and camera behavior are configurable where applicable.
- Avoid requiring precise rapid pointer movement for common survival actions.
- No essential action should require a simultaneous multi-key chord that is difficult to discover.

### 9.4 Controller

- Navigation must support directional focus movement and clear confirm/back semantics.
- Button glyphs must match the detected controller family where reliable identification is available; otherwise use a neutral generic glyph.
- Stick dead-zone and sensitivity options are proposed settings, subject to device testing.
- Disconnect/reconnect must not cause accidental confirmation or loss of the current task.
- Do not assume a specific controller vendor or platform certification in this document.

### 9.6 Default full-game control map — Proposed

Use the following as the initial PC control profile. Every gameplay action remains semantically bound and remappable; these are defaults for the first control prototype, not hard-coded implementation assumptions.

| Action | Keyboard / mouse default | Controller default |
|---|---|---|
| Move | WASD | Left stick |
| Aim / facing | Mouse pointer | Right stick while aim modifier is held; otherwise camera control |
| Primary attack / use equipped tool | Left mouse button | Right trigger |
| Aim / guard / precision interaction | Right mouse button | Left trigger |
| Contextual interact / enter / exit / talk | E | A |
| Scavenge / open focused container | F | X |
| Evade / dodge | Space | B |
| Sprint | Left Shift | Left-stick click |
| Crouch / quiet movement | Left Ctrl | Left bumper |
| Reload | R | Right bumper |
| Rotate camera | Middle-mouse drag; Z/C for discrete left/right steps | Right stick when aim modifier is not held |
| Zoom camera | Mouse wheel | D-pad up/down |
| Inventory / equipment | Tab | Y |
| Map (full game) | M | View / Back |
| Journal / objectives (full game) | J | View / Back, with a context list |
| Pause / settings | Esc | Menu / Start |

**Input rules**
- The same semantic action may have context-specific behavior, but must not silently perform two irreversible actions from one press.
- E and F remain distinct: E addresses the current world interaction; F opens/searches a valid container or scavenge target.
- The primary attack input must never trigger an attack while a UI control has focus.
- Controller aim modifier changes right-stick behavior predictably; releasing it restores camera rotation without changing the selected target unexpectedly.
- No jump, weapon wheel, dedicated prone state, manual transmission or multi-key combat chord is required by the current design.
- Device switching updates glyphs only; it must not change the current target, inventory selection or focused UI element.
- These defaults must pass remapping, controller disconnect/reconnect, left-handed accessibility and combat-interruption tests before release.

### 9.5 Input switching

- Detect meaningful recent input rather than a single incidental mouse movement.
- Update prompts without changing the selected item or focused control.
- Avoid rapid glyph flicker when devices send background noise.
- Provide an option to prefer a device if automatic switching proves disruptive.

## 10. Accessibility and comfort

Accessibility options are a product requirement at the category level. The exact inventory of settings is proposed and should be prioritized through usability testing.

### 10.1 Text and interface

Proposed options:
- UI scale with a practical range of presets;
- subtitle size and background opacity;
- high-contrast focus and interaction prompts;
- reduced visual clutter where possible;
- text background or outline controls;
- adjustable HUD opacity/visibility for non-critical elements.

Requirements:
- text must remain legible at the target laptop's practical display resolution;
- critical information must not depend on tiny text;
- UI scaling must not crop buttons, prompts or essential values;
- long localized strings must wrap or reflow safely.

### 10.2 Color and visual clarity

- Never communicate health, urgency, rarity, faction or interaction state by color alone.
- Pair color with labels, shapes, icons, patterns or text.
- Avoid relying exclusively on red/green distinction.
- Provide contrast sufficient to distinguish text and interactive states against variable world backgrounds.
- Avoid rapid flashing as the only warning method.
- Any optional screen effects must have a reduced-intensity or off setting when practical.

### 10.3 Audio accessibility

Proposed controls:
- master volume;
- separate music, ambience, effects, dialogue and UI levels where those buses exist;
- subtitle enablement and speaker identification;
- visual cue for selected critical audio events when gameplay fairness permits;
- reduced dynamic range or alert intensity option where technically feasible.

Critical gameplay information should not be exclusively audio-dependent. Visual cues must not reveal information that the player would not otherwise be entitled to know; accessibility does not justify changing stealth or perception rules without an explicit design decision.

### 10.4 Motion and sensory comfort

Evaluate:
- camera smoothing and sensitivity;
- screen shake intensity;
- motion blur, depth-of-field and other post-processing toggles;
- flashing/lightning intensity where configurable;
- audio peak and sudden-volume behavior.

Do not promise a comfort setting until it is implemented and tested. The default presentation must remain consistent with the approved art and camera direction.

### 10.5 Difficulty and gameplay integrity

Accessibility settings must not silently rewrite survival rules, zombie perception, damage, or simulation difficulty. If an option changes gameplay challenge rather than presentation or input accessibility, it must be identified as a separate gameplay setting and assessed against product design.

## 11. Audio, subtitles and feedback interface

The Audio Bible will own detailed sound content, asset specifications and mixing strategy. This document defines UI-facing contracts only.

- UI sounds must be distinguishable from world threat sounds.
- Repeated UI sounds should not become a constant alert stream.
- Important audio cues should have consistent meaning.
- Volume settings must affect the intended audio category and persist across sessions.
- Subtitles should identify speakers when known and distinguish dialogue from non-verbal cues.
- Subtitle timing should follow spoken content closely without flashing word-by-word unless a future accessibility decision explicitly supports it.
- Do not subtitle every ambient sound by default; provide a clear setting for relevant accessibility cues.
- Audio events are emitted by authoritative gameplay/narrative systems; UI does not synthesize gameplay truth.

## 12. Localization architecture

### 12.1 General rules

- All player-facing strings must be externalized from gameplay code.
- Use stable localization keys; do not use translated text as an identifier.
- Keep source text, context, translator notes and variable placeholders together in localization data.
- Avoid concatenating fragments to construct sentences; use complete translatable templates.
- Use plural-aware formatting where supported.
- Format numbers, dates, units and key names according to locale.
- Preserve named entities and established terminology consistently.
- Missing translations must fall back to a defined source language and must never display raw internal keys in production.

### 12.2 Persian and RTL

Persian support requires explicit RTL validation, not merely setting a right-to-left flag.

Requirements:
- text direction and alignment follow the localized string/context;
- mixed Persian/Latin text, numbers, punctuation and identifiers are tested;
- UI layouts mirror only where semantic reading direction requires it; world maps, directional controls and universally understood icons must not be mirrored blindly;
- keyboard shortcuts and file/path-like strings remain readable;
- font fallback supports Persian glyph coverage and correct shaping;
- numerals and date formatting follow an explicit locale policy;
- punctuation, brackets and inline Latin terms are tested for bidirectional reordering;
- subtitles, dialogue panels, inventory labels, settings and tooltips are all included in RTL QA.

**Proposed localization defaults:** English is the authoritative source language; English and Persian are the initial supported languages, with Persian treated as a first-class localization rather than a later add-on. On first launch, select a supported operating-system locale; if it is neither English nor Persian, default to English while keeping language selection available. Persian uses Persian numerals in player-facing prose and labels; English uses Latin numerals. Stable IDs, debug labels, file paths and technical identifiers remain ASCII in every locale. The exact Persian font and fallback chain are asset/integration choices, but must support complete glyph coverage, shaping, punctuation and mixed-script bidirectional layout.

### 12.3 Text expansion and layout

- Layouts must tolerate translation expansion and contraction.
- Avoid fixed-width text containers where a flexible layout is practical.
- Long labels should wrap, resize or use a deliberate truncation pattern with access to the full text.
- Critical actions must never be truncated to the point of ambiguity.
- Test minimum and maximum supported UI scales for each target aspect ratio.

### 12.4 Localization QA

For every supported language:
- verify key coverage and fallback behavior;
- check clipping, overlap and unintended truncation;
- review terminology consistency;
- test subtitles and variable substitution;
- test RTL and mixed-direction strings where applicable;
- inspect fonts, glyphs and line breaks;
- validate that translated text does not change the meaning of gameplay instructions.

## 13. Visual system and reusable components

A small reusable UI component library is preferred over one-off styling.

Candidate component families:
- status indicator;
- action prompt;
- notification/alert;
- item row/card;
- quantity and capacity display;
- tab/navigation item;
- confirmation dialog;
- tooltip/help text;
- subtitle line;
- focus/selection frame.

Each component should define:
- semantic purpose;
- default, hover, focus, pressed, disabled and error states as relevant;
- minimum readable size;
- localization behavior;
- input-device behavior;
- accessibility label or equivalent;
- ownership of displayed data and command callbacks.

Do not create a large design system before repeated use is demonstrated. Reuse should reduce inconsistency, not create abstraction overhead.

## 14. UI data ownership and technical integration

### 14.1 Presentation-only rule

UI is a presentation and command layer:
- reads authoritative state through typed interfaces or signals;
- formats state for display;
- sends explicit player commands;
- displays success/failure only after the owning system responds;
- never owns health, inventory, interaction, quest, faction or save rules.

### 14.2 State and lifecycle

- UI subscribes to explicit typed signals and disconnects cleanly when its owner exits.
- Avoid global singleton dependencies in the MVP architecture.
- Avoid polling every frame for values that change only on events.
- Use bounded refresh rates for genuinely continuous presentation.
- Do not retain stale references to world entities after scene teardown.
- When a target disappears or becomes invalid, close or safely update its contextual panel.

### 14.3 Save/load boundary

Settings persistence and gameplay save persistence are separate concerns.
- User preferences (input bindings, audio levels, UI scale, language and accessibility options) belong to a configuration/preferences store.
- Gameplay state belongs to the versioned save system defined by the technical architecture.
- UI must not write gameplay state directly into save files.
- On load, UI is refreshed from restored authoritative state; it is not itself a source of truth.
- If a saved setting is unknown or invalid, fall back safely and report only a useful user-facing message.

### 14.4 Performance

- Avoid expensive layout rebuilds every frame.
- Virtualize or paginate large future lists rather than instantiating unbounded UI nodes.
- Avoid excessive animated panels, blur layers and transparent full-screen surfaces.
- Cache localized formatting where appropriate, while invalidating it when language or relevant state changes.
- Profile UI on the target machine with representative world rendering active.
- UI must not cause avoidable frame spikes when opening inventory, alerts or settings.

## 15. Error prevention and recovery

- Confirm destructive actions with clear consequence wording.
- Prefer undo/reversal for low-cost reversible actions where feasible.
- Preserve user selections when returning from a nested view.
- Never silently discard unsaved settings changes.
- If a command fails, keep the relevant panel open and preserve the user's context.
- If data is unavailable, display an honest unavailable/unknown state rather than fabricated values.
- Error messages should explain what happened and the next safe action, without exposing stack traces or internal identifiers.
- Save/load errors must be owned by SaveCoordinator and surfaced through a consistent error presentation.

## 16. UX telemetry and privacy

The game is single-player and fully offline. No network telemetry, analytics service, account system or cloud dependency is introduced by this specification.

For development and QA, local test instrumentation may record anonymized interaction timings or error counts only when explicitly enabled for a test build and stored locally. It must not collect personal data or become a runtime dependency. Production analytics policy, if ever considered, requires a separate privacy review and product decision.

## 17. MVP 0.1 acceptance and verification

The following checks are proposed UX acceptance criteria for the approved MVP scope. They do not add new gameplay features.

### 17.1 Functional checks
1. HUD displays Health, Hunger and Thirst from authoritative gameplay state.
2. HUD updates after state changes without requiring a scene reload.
3. Interaction prompt appears only for a valid current target and displays the correct action.
4. Prompt glyph corresponds to the active configured input.
5. Door, loot container and Safehouse interactions do not execute through UI-owned gameplay rules.
6. Inventory shows collected items and quantities correctly.
7. Consumption changes inventory and survival state only after the gameplay system confirms success.
8. Pause behavior is consistent with the session lifecycle and does not allow unintended world-time progression.
9. Invalid or unavailable actions provide understandable feedback and do not mutate state.
10. Closing a panel returns control to gameplay without unintended interaction.

### 17.2 Input and usability checks
- All MVP actions can be discovered through in-context prompts or a concise control reference.
- Focus is visible when navigating UI without a mouse.
- No essential action is hover-only.
- Input switching does not lose current focus or selection.
- UI remains legible at the target machine's supported window size and configured scale.
- No critical information relies on color alone.

### 17.3 Localization checks
- All MVP strings are externalized.
- Missing keys use a safe fallback and never expose raw key names.
- Test strings containing Persian, Latin terms, numbers and punctuation render without clipping or broken shaping.
- RTL test coverage includes HUD, prompts, inventory, pause and settings elements that exist in the build.

### 17.4 Performance checks
- Opening and closing MVP panels does not produce repeatable severe frame-time spikes.
- UI node count and refresh work remain bounded.
- UI profiling is performed with the representative MVP scene active, not in an empty scene only.
- Results are recorded separately from the overall 40 FPS minimum / 50 FPS preferred target; no performance claim is made without target-machine measurement.

## 18. Full-product validation plan

Before release, run:
- task-based usability tests for exploration, scavenging, combat feedback, shelter use and management;
- keyboard/mouse and controller navigation tests;
- device disconnect/reconnect tests;
- UI scale and supported resolution matrix;
- color-vision and contrast review;
- subtitle timing and audio mix review;
- Persian RTL and every supported locale review;
- long-session checks for notification accumulation, focus loss and stale panels;
- save/load tests for settings and gameplay state independently;
- performance profiling with representative list sizes and world activity.

Record test build, machine, resolution, input device, language, settings, reproducible steps, expected result, actual result and severity. A feature is not accepted solely because it appears visually correct in a screenshot.

## 19. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| HUD becomes a dense survival dashboard | Distracts from exploration and creates micro-management | Persistent HUD necessity review; contextual detail |
| UI duplicates gameplay rules | State divergence and exploit paths | Presentation-only architecture and typed command contracts |
| Keyboard-first layout blocks controller use | Inconsistent product support | Semantic input actions and controller focus model |
| RTL is treated as text alignment only | Broken Persian layout and punctuation | Dedicated bidi, font and layout QA |
| Color-only feedback | Critical information becomes inaccessible | Redundant text/icon/shape cues |
| Overbuilt management screens | UI scope and production cost expand early | Defer full management contexts beyond MVP |
| Large lists degrade low-end performance | Frame spikes and memory pressure | Pagination/virtualization and profiling |
| Notifications become noisy | Important alerts lose priority | Severity classes, coalescing and rate limits |
| Settings contaminate gameplay saves | Compatibility and restore defects | Separate preferences and save ownership |

## 20. Explicitly unresolved design details

The player-facing information hierarchy and full-product navigation model are defined in sections 4–11. The recommended full HUD is deliberately minimal; detailed survival and community information is on demand.

Remaining work is visual implementation and usability evidence, not unresolved product direction:
- Tune exact HUD positions, typography, spacing, icon language and warning animation in the camera-scale prototype.
- Tune list layout, weight/capacity presentation, controller glyph artwork and device switching.
- Select the final Persian font fallback after shaping, mixed-script and RTL rendering tests.
- Tune subtitle typography/timing and the exact accessibility control ranges.
- Set final target-resolution and UI-scale presets after testing on the supported display range.
- Integrate audio buses and visual feedback with actual gameplay events.
- Validate map/journal/community navigation with task-based usability sessions.

These are rendering, implementation and QA gates. The proposed initial languages remain English and Persian; accessibility defaults remain remappable controls, text/UI scaling, subtitles, independent audio levels, non-color-only cues and reduced camera motion.

## 21. MVP protection and change control

- This document does not add map, journal, dialogue, community management, trade, full settings, full accessibility or controller certification to MVP 0.1.
- MVP scope remains exactly as recorded in MVP.md and D-012.
- The UI must not introduce fatigue, exposure, infection or other systems into MVP simply because they appear in the full GDD.
- Any proposed scope change must identify cost, dependencies, performance impact and the affected approved decision before Product Owner review.
- Proposed details may be revised by the production team when evidence supports improvement, provided approved product rules and scope remain intact.

## 22. Definition of document completion

This specification is ready for production breakdown when:
- each MVP screen and interaction is mapped to an owning gameplay system;
- each displayed value has a named authoritative source;
- each command has a validation/response contract;
- input actions and focus behavior are documented;
- localization keys and RTL test strings exist for implemented screens;
- accessibility options are prioritized and testable;
- UI acceptance tests are linked to actual MVP build behavior.

Document completion is not implementation completion, usability validation or product acceptance.
