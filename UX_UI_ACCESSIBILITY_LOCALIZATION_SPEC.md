# AFTER ZERO — UX, UI, Accessibility & Localization Specification

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: derived from GDD sections 14–19 with each section's own Approved/Proposed status preserved, the approved MVP 0.1 scope, D-012, D-013 and the approved P0 technical architecture. Proposed GDD details are not promoted by this reference.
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


**Proposed full-product HUD baseline:**
- A compact four-state group for Health, Hunger, Thirst and Fatigue; values are readable at a glance, with detailed values available on inspection rather than permanent numeric labels.
- Exposure has no permanent bar; show a contextual warning at its approved warning threshold and stronger feedback when consequences begin.
- Zombie Infection status/timer appears only after a validated bite opens a case and only to the extent the player has reliable information; stage/deadline warnings follow the Survival state machine.
- Weapon/action state, ammo and condition appear contextually while equipped/aiming/reloading; do not keep a permanent combat dashboard.
- No permanent community stock, relationship or world-simulation dashboard during exploration.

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

The exact capacity calculation and overload effects remain system-design/balance work. The interface should present:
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

**Proposed full-product information hierarchy (not MVP scope):**

1. **Needs requiring attention:** show the affected community, the resource/service at risk, estimated days of coverage, and the next feasible response. Critical shortages and imminent failures appear first; stable resources remain summarized.
2. **Commitments and blocked work:** show only agreements, deliveries, recruitment/hosting requests or delegated tasks whose cost, delay, missing input, unavailable person, route risk or authority requirement needs a decision. Each entry states owner, current status, known consequence, expected time and the next available player action.
3. **People and capacity:** provide grouped counts for available, assigned, travelling, hosted and temporarily absent survivors. Show named individuals only when their identity, capability, request or condition changes a player decision. Display vacant/occupied sleeping capacity and guest capacity as a concise count; do not expose a per-person bed spreadsheet by default.
4. **Travel and support responsibility:** show origin/destination and travel status when relevant. A supplier handoff appears as pending until accepted; the current supplier remains visible until the handoff commits. Never present an uncommitted transfer as complete.
5. **Player authority:** distinguish routine autonomous actions from decisions reserved to the player or community governance. Confirmation names the concrete resource, obligation, risk and reversibility; do not ask the player to approve routine meals, ordinary assignments or every NPC action.

**Presentation constraints:**
- Default view is a short prioritized summary; detail is opened on demand and grouped by community or active issue.
- Use actionable language (for example, “water coverage is below the protected reserve; one delivery is delayed”) rather than unexplained simulation numbers.
- Days of coverage may be shown as a planning estimate with freshness/uncertainty where inputs are incomplete; do not imply exact future certainty.
- Do not reveal private beliefs, hidden relationship scores, undiscovered stock or information without a valid knowledge source.
- Coalesce repeated shortage/commitment alerts. A stable issue updates its existing entry rather than generating a notification every simulation tick.
- No full-product panel becomes a permanent exploration HUD element.

**Representative management acceptance scenarios:**
- A stable community has no urgent exception: the summary stays compact and routine work proceeds without player approval.
- Food or water falls toward the protected reserve: the panel identifies the affected community, coverage, known cause and feasible responses without listing every stock item.
- A recruitment or guest request lacks a vacant slot or reserve: the request is shown as blocked with the specific unmet condition; no capacity is silently created.
- A traveller's supplier handoff is pending: the UI continues to show the previous supplier as responsible until acceptance is confirmed.
- A delegated task is delayed or blocked: the player sees the responsible owner, known blocker, expected delay and only the decisions they can actually make.

These are proposed interaction contracts for the full game. They do not authorize a new simulation mechanic, change the approved three-community structure or expand MVP 0.1.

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

### 9.5 Input switching

- Detect meaningful recent input rather than a single incidental mouse movement.
- Update prompts without changing the selected item or focused control.
- Avoid rapid glyph flicker when devices send background noise.
- Provide an option to prefer a device if automatic switching proves disruptive.


### 9.6 Proposed default bindings — full product

Bindings are defaults, not hard locks. Every gameplay and UI action must be rebindable, with conflict detection and a safe reset.

| Action | Keyboard / mouse default | Controller default |
|---|---|---|
| Move | WASD | Left stick |
| Aim / direct target | Mouse movement | Right stick |
| Rotate camera | Middle-mouse drag | Right-stick horizontal input when not targeting |
| Zoom camera | Mouse wheel | Right-stick vertical input / configurable zoom modifier |
| Primary attack / fire | Left mouse | RT |
| Aim / guard | Right mouse | LT |
| Interact / confirm | E | A |
| Evade / cancel | Space | B |
| Fast movement | Left Shift (hold/toggle option) | Left-stick click (hold/toggle option) |
| Stealth movement | Left Ctrl (hold/toggle option) | D-pad Down (toggle) |
| Reload / contextual weapon action | R | X |
| Weapon cycle | Mouse wheel while weapon-focused / configurable key | Y or bumpers |
| Inventory | Tab | Menu panel / View |
| Map | M | View |
| Journal / objectives | J | Menu panel |
| Pause / settings | Esc | Menu / Start |

- The same physical input may have a context action only when the prompt clearly shows the active command; no essential action depends on an undiscoverable chord.
- Controller aim assistance has Off / Low / Standard presets and never overrides deliberate direction.
- Automatic input-device switching updates glyphs only; it must not move focus, change selected inventory, or execute an action.
- Camera rotation and aiming remain distinct semantic actions even when a controller shares the right stick by context.

### 9.7 UI navigation and focus bindings — PROPOSED

Gameplay bindings in §9.6 are not the entire input contract. Menus, inventory, map, journal, settings and management panels use a consistent focus model so keyboard/mouse and controller users can complete every essential flow without pointer-only interaction.

| UI action | Keyboard / mouse default | Controller default | Required behavior |
|---|---|---|---|
| Move focus | Arrow keys; mouse hover may preview without stealing keyboard focus | D-pad or left stick | Stable directional focus; no unexpected focus jumps |
| Confirm / activate | Enter or left click | A / primary face button | Activates the focused control once; held input cannot repeat destructive actions |
| Back / close current layer | Esc; closes the topmost panel before pausing the game | B / secondary face button | Returns one layer; unsaved changes prompt before discard |
| Previous / next tab | Q / E while a tabbed panel is focused | LB / RB | Changes only the active panel tab; does not trigger gameplay actions |
| Scroll list / details | Mouse wheel or focused arrow navigation | Right stick vertical or D-pad | Preserves selected row and scroll position |
| Inspect / secondary action | Right click or context prompt | X / context face button | Shows details or opens the explicit secondary action; no hidden destructive action |
| Map zoom | Mouse wheel while map is focused | Triggers or right-stick vertical while map is focused | Zooms map only; does not rotate the world camera |
| Text entry | Keyboard text input | Platform/controller virtual keyboard when available | Clear focus, submit and cancel behavior; no gameplay action fires while text entry owns focus |
| Reset panel focus | Home / panel-specific default-focus command | View / panel-specific default-focus command | Returns to the documented first actionable control without committing a selection |

**Focus and conflict rules:**
- A focused UI panel owns its declared UI actions. The same physical key/button may have a different gameplay meaning only when the active context and visible prompt make the switch explicit.
- Opening a modal panel moves focus to its first safe actionable control; closing it restores the previous gameplay/UI focus target when still valid.
- Controller disconnect/reconnect preserves the selected item and current panel; reconnect never confirms or activates the focused control.
- Every essential UI action remains reachable without a mouse. Pointer hover alone never changes the selected inventory item or commits a trade/management decision.
- Destructive or irreversible actions require a distinct confirmation step; holding a button cannot repeat them.
- The binding table in §9.6 remains rebindable with conflict detection, safe reset and device-specific glyph substitution.

**Platform boundary:** this map completes the proposed PC keyboard/mouse and common-controller interaction contract. Touch-first Android controls remain a separate later-platform design task; do not treat the PC map as an Android touch specification.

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


**Selected Proposed launch settings:**
- UI scale: 80–140% in 10% steps; default 100%.
- Subtitle size: 90–150% in 10% steps; default 100%; background opacity 0–80%, default 60%.
- HUD opacity: 50–100% for non-critical elements; critical warnings remain fully legible.
- Camera shake: Off / Reduced / Standard; default Reduced.
- Motion blur: Off / On; default Off.
- Depth of field: Off / On; default Off during active gameplay.
- Flashing/lightning intensity: Standard / Reduced / Off; default Reduced.
- Controller vibration: Off / 25 / 50 / 75 / 100%; default 50%.
- Mouse sensitivity and camera sensitivity: independent sliders with a neutral default; camera smoothing can be reduced or disabled.
- Audio sliders: Master, Music, Ambience, World Effects, Dialogue/Voices and UI; default 100% Master with category levels at 100%.
- These settings change presentation/input comfort only. They do not alter zombie detection, stealth, damage, infection or survival rules.

### 10.5 Difficulty and gameplay integrity

Accessibility settings must not silently rewrite survival rules, zombie perception, damage, or simulation difficulty. If an option changes gameplay challenge rather than presentation or input accessibility, it must be identified as a separate gameplay setting and assessed against product design.

## 11. Audio, subtitles and feedback interface

AUDIO_MUSIC_SOUNDscape_BIBLE.md is the current detailed authority for proposed sound content, event/asset specifications and mixing strategy. AUDIO_MUSIC_SOUND_DESIGN_BIBLE.md is retained as a legacy overview/reference only. This document defines UX/UI-facing audio, subtitle and accessibility contracts; it does not own gameplay sound stimuli or sound-content production.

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

The exact Persian font, numeral convention and initial release language order remain production decisions and are not fixed here.


**Proposed initial language and calendar presentation:**
- Initial language set: English and Persian; English is the first-run default, and the player may switch at any time.
- English UI uses Gregorian dates and Western Arabic digits. Persian UI uses Solar Hijri dates and Persian digits.
- Both calendars are presentations of the same authoritative in-game time sequence. Changing language/calendar presentation must never change elapsed time, season, weather, events, simulation or save data.
- Persian layouts use full RTL shaping and bidi validation; maps, world directions and control glyphs retain their semantic orientation.
- Final font files remain a production/licensing selection; the Persian typeface must provide complete glyph shaping, and the Latin typeface must remain visually compatible.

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

These are delegated design/production tasks unless they conflict with approved decisions:
- exact HUD layout, typography, spacing and icon language;
- exact Health/Hunger/Thirst visualization and warning thresholds;
- final interaction prompt placement and animation;
- detailed inventory list layout and capacity presentation;
- final controller glyph set and device detection behavior;
- exact accessibility setting list and supported ranges;
- font selection and Persian numeral convention;
- initial release language order;
- final audio bus taxonomy and subtitle styling;
- full map, journal, community and faction navigation model;
- target resolution matrix and final UI scale presets.

No item above is a blocker to the current MVP definition unless prototype evidence shows that an approved MVP acceptance criterion cannot be met.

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
