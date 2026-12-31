# AFTER ZERO — Audio, Music & Soundscape Bible

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: approved GDD, DECISIONS.md, MVP.md and relevant proposed system specifications.
- Scope: full-product audio identity, music direction, sound design, implementation contracts, accessibility, licensing, production and QA.
- MVP boundary: this document does **not** expand MVP 0.1.
- Important distinction: audible presentation and gameplay hearing are related but separate systems. A sound asset or mix decision must never become the source of gameplay truth.

## 1. Purpose and audio identity

Audio is a primary carrier of atmosphere, spatial awareness, threat readability, emotional pacing and world identity in AFTER ZERO. The soundscape should make the world feel inhabited and physically coherent even when the player is alone.

The approved direction is cinematic, expressive music combined with a recognizable independent identity for environment, infected, survivors, interactions and combat. Music should respond to exploration, danger and important moments without running continuously. Silence, distance, weather and ordinary environmental sound are active parts of the experience.

The audio identity should communicate:
- a damaged but recognizable human world;
- vulnerability and uncertainty rather than constant spectacle;
- the physical presence of infected through movement, breath-like vocalization and contact sounds, without supernatural or monstrous fantasy cues;
- the emotional value of human connection and the possibility of rebuilding;
- danger through causal, learnable sound events rather than arbitrary stingers;
- a changing world whose spaces, materials, weather and activity have distinct acoustic character.

This document is a production and integration framework. It does not select a final composer, studio, voice cast, middleware, audio library, exact musical genre, or final asset roster.

## 2. Authority, canon and proposal boundaries

### 2.1 Approved direction retained

The following are controlling product requirements:
- Music has a cinematic and prominent role, but must be context-sensitive and not continuous by default.
- Silence and environmental sound are important parts of pacing and atmosphere.
- Environment, infected, survivors, interactions, combat and events need distinct and recognizable audio identities.
- All audio assets must have clear commercial-use rights.
- Walking and fast-movement footsteps vary by surface; the approved movement mode changes intensity. Run-specific footstep coverage remains conditional on separate approval of a Run capability.
- Stealth movement reduces footstep noise substantially and reduces movement speed; it does not make the survivor literally silent.
- Survivor fatigue and injury do not directly change footstep loudness. Footstep sound is driven primarily by movement type and surface to keep stealth predictable.
- Vehicle movement can sound different on different surfaces; engine sound remains a major stimulus.
- Moving vehicle engine sound can attract nearby zombies; response depends on vehicle type and engine loudness.
- An active vehicle alarm can attract many zombies from farther away. After it stops, attracted zombies search around the last heard location for a limited period.
- Breaking glass can attract nearby zombies according to sound strength.
- Gunshot attraction depends on weapon and loudness; response is gradual and instinctive.
- Thunder is environmental ambience and does not cause significant targeted zombie attraction.
- Strong wind masks other sounds and reduces zombie hearing range/accuracy, but does not eliminate hearing.
- Heavy rain can reduce visual detection and its noise can also reduce hearing range/accuracy; it does not eliminate hearing.
- Fog reduces sight, not hearing.
- The GDD defines additional context-specific sound/perception rules. The Zombie AI and Vehicle design documents refine system ownership but remain Proposed where not canonized.

### 2.2 Proposed in this document

All exact sound event names, asset categories, loudness bands, mix values, attenuation curves, music states, transition timings, voice direction, sample rates, channel counts, middleware decisions, memory budgets and production schedules are proposals.

No numerical sound range, decibel value or exact music cue is established as canon here. Gameplay hearing parameters must be tuned and approved within the authoritative zombie-perception design process.

## 3. Audio pillars

1. **Causal clarity:** Important sounds have a recognizable source and a consistent relationship to the world.
2. **Spatial credibility:** Distance, occlusion, environment and direction help the player understand where sound originates.
3. **Threat readability:** Critical threats are distinguishable without making the player omniscient.
4. **Emotional restraint:** Music supports meaningful moments; it does not instruct the player how to feel every second.
5. **Material identity:** Surfaces, structures and objects sound different where the distinction adds useful information.
6. **Human presence:** Survivor voices and everyday activity communicate character, community and loss.
7. **Silence as composition:** Quiet moments are deliberately designed, not treated as missing content.
8. **Accessibility:** Important gameplay information should not rely only on hearing.
9. **Performance discipline:** Audio voice count, streaming, decoding and mixing must fit the low-end target machine.
10. **Rights integrity:** Every shipped asset has documented commercial rights and provenance.

## 4. Non-goals

- Continuous music across every gameplay state.
- A full acoustic ray-tracing simulation of the entire city.
- Realistic propagation of every sound wave through every room and material.
- Hundreds of simultaneous unique zombie vocalizations.
- Procedural voice generation as a requirement.
- Licensed commercial music or recognizable imitation of existing artists.
- Using loudness alone as a substitute for clear encounter design.
- Gameplay hearing based on the final mixed master signal.
- New zombie senses such as smell, supernatural tracking or hearing through impossible barriers.
- A large VO recording program before narrative scope and casting are approved.
- Expanding MVP 0.1.

## 5. Audio system architecture and ownership

### 5.1 Logical layers

The audio architecture should separate:

1. **Gameplay event producers:** player movement, weapon, interaction, vehicle, environment, zombie and narrative systems.
2. **Gameplay stimulus interface:** sends validated sound stimuli to zombie perception and other gameplay listeners.
3. **Audio presentation router:** selects sound assets, variants, spatialization and mix categories.
4. **World audio emitters:** spatial sound instances attached to valid world sources.
5. **Music director:** selects and transitions between approved musical states.
6. **Mix and bus control:** applies category volume, ducking and platform-safe limits.
7. **Accessibility presentation:** subtitles or visual cues for selected events, subject to fairness rules.
8. **Audio settings persistence:** stores player preferences separately from gameplay save state.

These are logical responsibilities. They do not mandate one node per responsibility or a specific middleware.

### 5.2 Single event, separate outputs

A gameplay action may create:
- a **gameplay stimulus**, used by zombie hearing or another simulation system;
- an **audio presentation event**, used to play a sound;
- an optional **UI/accessibility cue**, used to communicate a permitted summary.

These outputs must share a stable event identity and causal data, but they are not interchangeable.

Rules:
- A sound asset finishing playback does not determine when a zombie stops investigating.
- Muting effects must not disable gameplay hearing.
- Lowering music must not change zombie perception.
- A missing or failed audio asset must not prevent a gameplay stimulus from being emitted.
- A gameplay stimulus must not be duplicated because two presentation layers play the same sound.
- UI notifications must not create phantom sound stimuli.
- Gameplay stimulus strength is authored in gameplay data and is independent of player volume settings.
- A presentation variation may change timbre or mix but not silently change the stimulus identity or strength.

### 5.3 Ownership table

| Domain | Authoritative owner | Audio responsibility |
|---|---|---|
| Player movement | Player movement system | Requests footstep and movement presentation; emits approved movement stimulus |
| Weapon actions | Combat/weapon system | Requests mechanical and report sounds; emits shot stimulus |
| Glass and breakables | World/interactable system | Requests break sound; emits one validated break stimulus |
| Vehicle engine/alarm | Vehicle system | Requests engine/alarm presentation; emits corresponding stimuli |
| Weather | Environment system | Supplies wind/rain/thunder ambience and sound masking context |
| Zombie hearing | Zombie perception | Consumes gameplay stimuli and environmental masking; does not inspect audio waveform |
| Zombie vocalization | Zombie actor/behavior | Requests vocal presentation based on state |
| Dialogue | Narrative/conversation | Supplies line, speaker and subtitle timing |
| Music state | Music director | Chooses score state from authorized game context |
| User settings | Preferences system | Supplies category volume and accessibility preferences |
| Save/load | Save coordinator | Persists only appropriate settings/gameplay data through separate owners |

## 6. Sound event contract

### 6.1 Proposed event record

A gameplay sound stimulus may contain:
- stable event ID;
- source entity ID, if applicable;
- source world position;
- event class;
- gameplay strength band;
- timestamp from authoritative simulation time;
- optional directionality/cone profile;
- optional occlusion/material context;
- event lifetime or decay profile reference;
- deduplication key.

This is a proposed logical schema, not a finalized serialized format.

### 6.2 Event classes

Proposed broad classes:
- human movement;
- human vocalization;
- weapon report;
- impact and collision;
- glass/structure break;
- vehicle engine;
- vehicle alarm/horn;
- environmental weather;
- machinery and powered equipment;
- interaction and object handling;
- infected vocalization and movement.

Only classes explicitly consumed by gameplay hearing should create stimuli. Cosmetic UI sounds, menu navigation and soundtrack cues do not create world stimuli.

### 6.3 Event lifecycle

1. The authoritative gameplay system validates that an action occurred.
2. It emits one event with a stable identity and gameplay-relevant parameters.
3. The gameplay-stimulus interface routes the validated event and source/environment context to Zombie/AI; it does not determine audibility or select eligible listeners.
4. Zombie/AI perception applies hearing thresholds, distance/occlusion, environmental masking and listener eligibility, then emits an observation only when the stimulus is audible. Investigation and memory remain Zombie/AI-owned.
5. Audio presentation independently chooses and plays an appropriate asset.
6. Optional accessibility presentation may show a cue if allowed by design and settings.
7. The event expires according to gameplay lifetime rules; the audio tail may continue or end independently.

### 6.4 Deduplication and event spam

- One physical action creates one gameplay event.
- Continuous sources such as an engine use bounded updates or a persistent source state rather than emitting an unbounded event every frame.
- Repeated footsteps use controlled cadence and surface selection.
- A breakable object cannot emit repeated break events after it is already broken.
- Audio voice stealing or culling must never suppress gameplay stimuli.
- Reverb tails and layered sound assets do not create extra gameplay events.

## 7. Zombie hearing and stealth sound

### 7.1 Core rule

Zombie hearing consumes gameplay stimuli, not the final audio mix. The player may change audio volume or use headphones without changing simulation rules.

The zombie perception system owns hearing thresholds, distance/occlusion evaluation, masking and investigation behavior. This Audio Bible defines event production and content requirements only.

### 7.2 Footsteps

Footstep presentation should reflect:
- movement mode (walk, fast, stealth movement);
- surface family;
- indoor/outdoor context where meaningful;
- footwear or equipment only if a later system justifies the added complexity.

Approved constraints:
- walking and fast movement have different sound intensity; Run-specific capability and audio remain conditional on separate approval;
- surfaces create recognizable differences;
- stealth movement substantially reduces footstep noise;
- stealth remains slower;
- fatigue and injury do not directly alter footstep loudness.

Footstep selection should avoid a mechanical metronome. Use bounded variation in timing and samples without changing gameplay stimulus cadence unpredictably.

### 7.3 Surface families

Proposed production families:
- hard indoor floor;
- concrete/asphalt;
- gravel/rubble;
- soil/dirt;
- grass/vegetation;
- metal/industrial surface;
- wood;
- shallow water/wet surface;
- snow or other seasonal surface when implemented.

This list is a content planning taxonomy, not a promise that every surface exists in MVP. Prioritize surfaces present in the authored MVP neighborhood.

### 7.4 Other human sounds

Potential sources:
- breathing and exertion;
- clothing and equipment movement;
- door handling;
- container search;
- climbing or vaulting where supported;
- pain and injury vocalization;
- dialogue and calls for help.

Only gameplay-approved sound events affect zombie hearing. Do not infer a new hearing mechanic from a decorative sound asset.

### 7.5 Environmental masking

Wind and heavy rain may reduce the effective audibility of other sounds according to approved environment/perception rules. Thunder remains ambience and is not a targeted lure. Fog changes sight, not hearing.

Masking must be represented in gameplay data, not simulated by lowering the player's master mix. The player-facing mix may communicate weather intensity, but simulation results must remain deterministic and testable.

## 8. Infected sound identity

Infected audio should reinforce the approved classic, instinctive, physically constrained zombie identity.

### 8.1 Vocal categories

Proposed categories:
- idle low-level vocalization;
- movement exertion;
- detection/alert reaction;
- pursuit vocalization;
- attack anticipation;
- attack/contact;
- injury response;
- fall, recovery and incapacitation;
- crowd ambience at distance.

Not every state requires a vocal cue. Silence or irregular breathing may be more effective than constant groaning.

### 8.2 Design rules

- Avoid supernatural, electronic, animal-monster or exaggerated fantasy sounds.
- Avoid identical loop repetition across nearby zombies.
- Use a limited set of recognizable variants with controlled pitch/time variation.
- Vocalization must reflect actor state and capability.
- Damaged or incapacitated zombies must not emit cues implying capabilities they no longer have.
- A vocal cue must not reveal hidden information beyond what a physically present source could communicate.
- Distant crowd audio should be spatially diffuse and bounded, not a wall of individually audible voices.

### 8.3 Zombie movement and contact

Infected movement audio must distinguish the approved slow shuffle/walk, detection turns, approach and more urgent but still slow-walk pursuit, collision, falling, recovery and impact. Zombies never run; do not author a zombie run, sprint or fast-pursuit footstep/locomotion cue. Exact variants must remain subordinate to the approved Zombie AI locomotion and animation states.

Do not use a sound to imply an attack hit before collision validation confirms contact.

## 9. Combat and weapon sound

### 9.1 Melee

Melee sound layers may include:
- weapon handling and movement;
- swing/air movement;
- impact against flesh, clothing, bone or hard object where supported;
- block/parry or defensive contact if implemented;
- weapon drop or environmental collision.

Impact sound must be selected from validated hit context. It must not claim a hit when the attack missed.

### 9.2 Firearms

Firearm presentation may include:
- handling and manipulation;
- trigger/mechanical action;
- muzzle report;
- environmental reflections;
- casing or object impacts where relevant;
- reload and empty-state feedback.

Weapon report is a gameplay stimulus whose strength depends on the approved weapon data and environment. The sound asset's perceived loudness after mixing is not the gameplay source of truth.

### 9.3 Combat mix

- Critical attack/contact sounds must remain distinguishable from decorative impacts.
- Avoid excessive low-frequency accumulation during repeated combat.
- Music ducking may support clarity but must not erase world awareness.
- Player volume settings cannot change combat balance or zombie hearing.
- Repeated hits should use bounded variation and voice limits.

## 10. World, interaction and environmental soundscape

### 10.1 City ambience

Use a small number of layered ambient beds and localized sources. The four existing map areas have distinct but restrained sound profiles:

| Map area | Ambient identity |
|---|---|
| Residential | Wind through streets, loose household objects, distant domestic traces and occasional structural creaks. |
| Central / Commercial | Open urban air, signage/shutters, distant hollow street reflections and sparse civic/commercial remnants. |
| Industrial / Services | Metal resonance, loose sheet material and distant mechanical hum only where a real source remains active. |
| Outskirts | Wind, vegetation, soil/road movement and ordinary wildlife only where the local environment supports it. |

These are sound profiles within the four existing areas, not new districts or additional geography. Weather and time-of-day alter ambience through a few coherent layers; do not create a unique ambient simulation for every building.

The world should be built from layered, context-sensitive ambience rather than a single continuous city loop.

Potential layers:
- low distant urban tone;
- wind through structures and vegetation;
- loose objects, signs and debris;
- distant machinery or alarms where justified;
- birds, insects or other surviving wildlife where consistent with world context;
- sparse human activity around inhabited locations;
- building interior room tone.

Ambience must not imply active people or threats where none exist. Any sound with gameplay significance requires an authoritative source and event contract.

### 10.2 Building acoustics

Proposed acoustic categories:
- open exterior;
- small residential interior;
- large interior/hall;
- industrial space;
- enclosed service corridor;
- sheltered/outdoor transition.

Use a modest number of authored acoustic zones or portal-like transitions where they create meaningful spatial feedback. Do not require full acoustic simulation for every room.

### 10.3 Doors, windows and containers

Provide distinct but economical sound families for:
- opening/closing doors;
- locked or blocked attempts;
- window movement and breakage;
- container opening and searching;
- item pickup and handling;
- safehouse interaction.

The event producer must know whether the action succeeded. A failed locked-door interaction should not play the successful open sound.

### 10.4 Weather

- Wind intensity should be audible and spatially coherent.
- Rain should respond to shelter and interior/exterior context.
- Thunder should be environmental and not become a zombie lure.
- Weather sound may mask other audio perceptually, while gameplay masking follows its own explicit rules.
- Do not create weather audio that implies a condition inconsistent with the authoritative environment state.

### 10.5 Day/night

Day/night ambience may change through wildlife, wind, distant activity and overall density. Avoid a simplistic rule where nighttime always uses louder or more threatening music. Environmental ambience must remain coherent with the actual world state.

## 11. Survivor voices, dialogue and human presence

### 11.1 Voice identity

Survivor voices should communicate individual identity, emotional state and physical circumstance without turning every NPC into a continuously vocal companion.

Potential categories:
- conversational dialogue;
- short acknowledgements;
- exertion and movement;
- pain and injury;
- fear, grief, relief and celebration;
- work and community activity;
- distant group ambience.

Voice design and casting remain future production decisions.

### 11.2 Dialogue presentation

- Dialogue system owns the line and speaker identity.
- Subtitle text is synchronized to the approved line data.
- VO playback failure must not block dialogue progression or expose internal errors.
- Dialogue may use silence and non-verbal pauses.
- The same line should not trigger duplicate subtitle or VO events.
- Player-facing text must be localized through stable keys.

### 11.3 Voice-over scope discipline

Do not assume every NPC line, dynamic event or procedural combination will receive bespoke voice acting. Use a production tier model:
- critical authored narrative lines;
- selected high-value character lines;
- reusable contextual barks;
- text-only or subtitle-only content where voice cost is unjustified.

The exact distribution requires narrative scope, budget and casting approval.

## 12. Music direction and adaptive score

### 12.1 Approved music intent

Music is cinematic and prominent when it has a meaningful role. It responds to exploration, danger, narrative moments and changes in the player's experience. It should not run continuously; environmental sound and silence are essential.

### 12.2 Proposed musical states

Potential score states:
- **Sparse exploration:** restrained, spacious material with room for environmental sound.
- **Discovery:** subtle emotional lift for meaningful locations or discoveries.
- **Threat tension:** restrained rhythmic or textural pressure when danger is credible.
- **Active encounter:** stronger pulse or harmonic tension, without overwhelming combat cues.
- **Shelter and recovery:** warmth and human-scale motifs, avoiding guaranteed safety sentiment.
- **Loss and remembrance:** sparse, characterful material that respects grief.
- **Community and rebuilding:** gradual development of human and hopeful motifs.
- **Narrative set piece:** authored cue tied to a validated narrative beat.

These are candidate states, not a final track list or required state machine.

### 12.3 Adaptive music rules

- Music director receives high-level context, not raw frame-by-frame gameplay noise.
- Use hysteresis or minimum dwell times to avoid rapid switching when threat state oscillates.
- Prefer musical transitions, stems or layered arrangements where they improve continuity and memory cost.
- A transition must not mask an immediate critical sound.
- Avoid restarting the same cue on every small state change.
- The score should not reveal unseen threats or hidden narrative facts.
- The player should retain a meaningful music volume control, including mute.
- Proposed default transition crossfade: approximately 2–4 seconds; shorten only for a major authored event where a rapid transition is narratively necessary.
- Silence is a valid state, not an error fallback.

### 12.4 Musical language

The final musical language is intentionally unresolved. The production team should develop original motifs and a coherent palette that supports:
- collapse and absence;
- ordinary human resilience;
- fragile safety;
- moral consequence and loss;
- community and future-building.

Do not copy, imitate too closely, or market the score as being by or like a named living artist or existing soundtrack. Any reference playlist is for internal mood discussion only and does not authorize derivative reproduction.

## 13. Mixing, spatialization and loudness

### 13.1 Bus taxonomy

Proposed top-level buses:
- Master;
- Music;
- Ambience;
- World SFX;
- Combat;
- Infected;
- Dialogue/VO;
- UI.

For player-facing controls, Combat and Infected are subgroups of the Effects/World SFX control, not additional required sliders. The player-facing settings remain Master, Music, Ambience, Effects, Dialogue and UI; the internal mix may retain Combat and Infected sub-buses.

The final bus structure may be simplified if the chosen engine workflow benefits from fewer categories. Every player-facing volume control must map clearly to the intended bus.

### 13.2 Spatialization

- World emitters use world position and bounded attenuation.
- UI sounds are non-spatial unless intentionally designed otherwise.
- Directional cues should remain interpretable at the approved camera perspective.
- Avoid exaggerated stereo panning that misrepresents a source's world position.
- Occlusion and low-pass effects should be selective and affordable.
- Do not require full per-source acoustic ray tracing.

### 13.3 Dynamic range and clarity

- Preserve contrast between quiet exploration and important events.
- Avoid extreme transient peaks that make repeated play uncomfortable.
- Use compression/limiting conservatively; do not flatten all sound into constant loudness.
- Critical cues must remain audible at reasonable listening levels, but no gameplay advantage should depend on extreme volume.
- Final loudness targets and platform compliance must be set during mastering for the actual distribution targets.

### 13.4 Ducking

Potential ducking relationships:
- dialogue may reduce music modestly;
- critical UI alerts may reduce non-critical music;
- combat may shift music intensity but should not suppress world cues;
- pause/menu may reduce or replace gameplay mix.

Ducking priorities and values remain tuning decisions. Avoid audible pumping and unnecessary cross-bus modulation.

## 14. Accessibility and player settings

The UX/UI specification owns the overall accessibility interface. Audio-specific proposals:
- master volume;
- independent music, ambience, effects, dialogue and UI volume where feasible;
- subtitles enabled by default, with an on/off preference;
- subtitle size and background opacity;
- speaker labels;
- optional visual indicators for selected critical sound events, where they do not reveal unfair information;
- reduced sudden-volume intensity where practical.

Rules:
- Muting or reducing an audio category never changes gameplay simulation.
- Critical information should not be audio-only where a fair visual equivalent is possible.
- Visual indicators must respect stealth, line of sight and knowledge rules.
- Subtitles must not reveal the location of an unseen enemy unless the game already provides that information.
- Audio settings are user preferences, not gameplay save state.
- Settings must persist safely across sessions and recover to defaults if corrupted.

## 15. Asset production standards and metadata

### 15.1 Asset metadata

Each audio asset should have a production record containing:
- stable asset ID;
- descriptive name and intended use;
- category and subcategory;
- source/recording or synthesis provenance;
- creator/performer and rights holder;
- license and commercial-use evidence;
- attribution requirement, if any;
- edit/derivative permissions;
- territory and duration restrictions, if any;
- source file and processed file references;
- technical format and import settings;
- loop points or one-shot designation;
- loudness/peak review status;
- localization or voice-language tags;
- approval status and revision history.

No asset with unknown rights may ship.

### 15.2 Technical format proposals

Exact settings must be validated against Godot 4.8 and the target hardware. Proposed production defaults:
- mono for point-source effects where spatialization is required;
- stereo for designed ambience and music where appropriate;
- compressed streaming for long music/ambience;
- short, frequently used effects imported with settings optimized for low latency and memory;
- consistent naming and folder taxonomy;
- no unnecessary high sample rate or bit depth where it creates cost without audible value.

These are guidelines, not final engine import settings.

### 15.3 Variation and reuse

- Use a compact number of high-quality variants before generating huge libraries.
- Random selection must avoid immediate repeats where possible.
- Pitch/time variation must preserve source plausibility and not create comical artifacts.
- Reuse should be intentional; the same sound should not be used for materially different actions if that confuses the player.
- Shared assets must be versioned and referenced through stable IDs.

### 15.4 Core gameplay event-to-audio asset manifest — PROPOSED

This manifest maps the minimum full-game audible event families to stable reusable audio asset IDs. It is a production contract, not an asset inventory: no recording, sample, soundtrack, voice or licensed file is claimed to exist. All entries remain UNASSIGNED_NOT_SHIP until §15.1 and §20 rights/provenance evidence is complete.

| Proposed audio asset ID | Source event / authoritative owner | Gameplay stimulus? | Playback contract | Variation / fallback |
|---|---|---|---|---|
| sfx.footstep.concrete.v1 | Footstep cadence / Player or NPC locomotion + surface resolver | Yes; strength comes from gameplay surface profile, not clip volume | Short one-shot, cadence controlled by locomotion state | 3–5 variants; generic muted step if surface tag unavailable |
| sfx.footstep.asphalt.v1 | Footstep cadence / surface resolver | Yes, using asphalt profile | Short one-shot | 3–5 variants; fallback to concrete |
| sfx.footstep.wood.v1 | Footstep cadence / surface resolver | Yes, using interior wood profile | Short one-shot | 3–5 variants; fallback to generic interior |
| sfx.footstep.metal.v1 | Footstep cadence / surface resolver | Yes, using metal profile | Short one-shot with bounded resonance | 2–3 variants; fallback to concrete if metal tag unavailable |
| sfx.footstep.gravel_soil.v1 | Footstep cadence / surface resolver | Yes, using gravel/soil profile | Short one-shot | 3–5 variants; fallback to outdoor generic |
| sfx.human.exertion.v1 | Validated exertion / Character action | Only if the action class emits a declared human-vocal stimulus | Sparse one-shot, cooldown by actor/action | Shared voice pool; silent fallback if no voice asset |
| sfx.human.pain.v1 | Health/Combat hit result | Yes only for declared vocalization events; not every damage tick | One-shot with actor/category cooldown | Broad severity variants; nonverbal fallback |
| sfx.door.open_close.v1 | Portal state transition / Building-Access | Yes only when authored physical action is audible | One-shot per accepted state transition | Door material/size variants; generic mechanism fallback |
| sfx.door.locked_blocked.v1 | Failed physical interaction / Building-Access | Yes only if a physical impact/handle action occurred; UI rejection alone is not a world stimulus | Short one-shot, deduplicated | Quiet mechanical fallback |
| sfx.container.open_close.v1 | Container state transition / Inventory-World interaction | Yes when physical movement is audible | One-shot | Small/large container variants; generic fallback |
| sfx.glass.break.v1 | Committed break event / World-Building | Yes, one event per committed break | One-shot with short bounded tail | Small/large break variants; no repeat on already-broken object |
| sfx.item.pickup_drop.v1 | Committed custody action / Inventory | Usually no; only emit stimulus for an explicitly audible physical handling action | Short one-shot after commit | Material class variants; quiet UI-only fallback |
| sfx.melee.swing.v1 | Validated melee action start / Combat | No by default; only emit if Combat declares an audible air-swing stimulus | Short one-shot | Quick/committed action variants |
| sfx.melee.impact.v1 | Validated hit result / Combat | Yes where the hit/contact event emits sound | One-shot after hit validation | Material/target class variants; no sound-driven damage |
| sfx.firearm.report.v1 | Validated firearm discharge / Combat | Yes; gameplay strength/direction are emitted by Combat stimulus independently | One-shot with authored tail; spatialized | Compact/long role variants; never substitute music cue |
| sfx.firearm.reload.v1 | Accepted reload action / Weapon-Inventory | Yes only for declared audible reload actions | One-shot or short sequence | Shared compatible handling variants; no ammo mutation from sound |
| sfx.zombie.vocal.idle.v1 | Zombie AI vocalization state | Yes only when AI emits a hearing stimulus | Sparse one-shot; actor and category cooldown | Small variant set; silence is valid |
| sfx.zombie.vocal.detection.v1 | Zombie AI detection/search transition | Yes only when the authored vocal action emits a stimulus | One-shot | Shared family variants; no guaranteed global alert |
| sfx.zombie.vocal.attack.v1 | Zombie AI attack state | Yes when attack vocalization is emitted | One-shot aligned to AI state, not hit outcome | Anticipation/contact variants; no false hit confirmation |
| sfx.zombie.vocal.damage.v1 | Validated zombie hit reaction / Health+Zombie AI | Only if the reaction event is audible under its profile | One-shot with actor cooldown | Broad damage-class variants; no extra damage event |
| sfx.zombie.vocal.neutralized.v1 | Validated terminal zombie state | Optional stimulus only when the terminal event is authored as audible | One-shot | Silence is valid; no repeat on restore |
| sfx.vehicle.engine.start_stop.v1 | Vehicle operational state / Vehicle | Yes for audible start/stop event | One-shot | Shared engine family with archetype mix variants |
| sfx.vehicle.engine.loop.v1 | Vehicle running state / Vehicle | Yes as one persistent bounded source state, not per-frame event spam | Loop with distance/occlusion and priority rules | Three archetype mix profiles; stop/release on state change |

Vehicle §4.0.4 owns Proposed gameplay stimulus-strength bands by archetype/event. This Audio Bible owns asset source, playback, mix, attenuation presentation and rights; playback gain, mute, compression or variant must never alter the gameplay stimulus.
| sfx.vehicle.horn_alarm.v1 | Accepted horn/alarm action / Vehicle | Yes; bounded persistent event with cooldown | One-shot or bounded short loop | One generic horn family; no alarm system expansion |
| amb.weather.rain.v1 | Environment weather state | Yes only as environmental masking context under the gameplay hearing model | Layered loop with intensity tiers | Low-cost loop fallback; weather state remains authoritative |
| amb.weather.storm.v1 | Environment weather state | Yes only through declared wind/rain masking parameters | Layered loop; no arbitrary per-frame event | Reduced layer fallback |
| amb.weather.snow_wind.v1 | Environment weather state | Yes only through declared masking parameters | Loop with low/high intensity tiers | Wind-only fallback |
| amb.interior.acoustic.small.v1 | Authored acoustic zone / World-Building | No separate stimulus | Lightweight send/zone profile, not a unique looping voice | Neutral dry-room fallback |
| ui.feedback.confirm_back_error.v1 | UI state / UI | No | Short non-spatial UI cue; respects UI volume | Silent fallback; never heard by zombies |
| music.state.transition.v1 | Narrative/Threat/Session state transition | No | Adaptive score transition using approved 2–4 s proposed crossfade where appropriate | Silence/ambience fallback; never creates gameplay stimulus |

**Cross-event rules**
- Gameplay source event identity and audio asset identity are separate. One validated gameplay event may select one audio asset/variant; multiple layers or reverb tails do not create more gameplay events.
- The gameplay stimulus is computed from authoritative event class, source, position, strength band, directionality, environment and lifetime. It is never computed from playback gain, mute, selected variant, voice priority or audio compression.
- Audio presentation may be culled, voice-stolen, muted or replaced by silence without changing zombie perception, event state, inventory, damage or world truth.
- Every continuous source (vehicle engine, weather ambience, machinery where supported) has one bounded source state and update cadence; it must not emit a new gameplay event every frame.
- Asset variants must not change gameplay stimulus strength unless the authoritative gameplay profile explicitly selects a different event class. A louder recording is not a stronger in-world stimulus.
- Priority classes are UI, local interaction, actor action, threat-critical, ambience and music. Voice caps and ducking are implementation-tuned under §16; no audio priority may suppress a gameplay event.
- Each row's asset source, creator/rights holder, commercial-use license, attribution/derivative terms, source file, processed file, format/import settings, loudness review, owner, revision and approval must be populated before release. Until then status is UNASSIGNED_NOT_SHIP.

**Production boundary:** this manifest completes the proposed minimum event-to-asset mapping and fallback behavior. It does not claim any licensed inventory, recording, soundtrack, voice performance, mix, import or performance measurement has been delivered.

## 16. Performance and memory budget

Audio must be profiled on the target machine: Windows 10, Intel Core i3-1005G1, approximately 4 GB RAM and Intel UHD Graphics.

Proposed controls:
- cap simultaneous voices by category and priority;
- reduce distant ambience detail;
- limit concurrent zombie vocalizations and repeated impacts;
- stream long-form music and ambience;
- avoid unnecessary real-time effects and convolution;
- use authored acoustic zones rather than global complex propagation;
- prevent repeated resource loading and decoding during encounters;
- release or reuse finished voices cleanly;
- ensure audio degradation does not affect gameplay event delivery.

The exact voice cap, memory ceiling, CPU budget and streaming thresholds must be established through profiling. No performance claim is made by this design document.

### 16.1 Voice priority proposal

Priority should generally favor:
1. critical immediate gameplay cues;
2. player actions and nearby threats;
3. dialogue in the active conversation;
4. nearby world interactions;
5. local ambience;
6. distant ambience and low-priority variation.

Priority must not allow cosmetic audio to suppress gameplay stimuli, because those are separate systems.

## 17. Persistence and determinism

- Audio preferences persist in the settings/preferences layer.
- Gameplay save files do not need to serialize transient audio voice playback positions unless a future authored sequence explicitly requires it.
- Persistent world sources (for example, an active alarm) are restored from authoritative world state; presentation resumes from that state after load.
- Loading must not replay one-shot events that occurred before the save snapshot.
- A persistent source should not emit duplicate gameplay stimuli merely because its audio emitter was recreated.
- Music state after load is reconstructed from current game context, not blindly restored from an obsolete track pointer.
- Deterministic gameplay stimulus tests must not depend on audio playback timing or device output.

### 17.1 Gameplay stimulus versus presentation persistence — PROPOSED

Audio owns mix, playback, emitter presentation, accessibility settings and audio asset provenance. It does not own durable world-source truth, zombie perception memory or gameplay event application. A persistent alarm, impact source or other world emitter is reconstructed from its World/Building owner state after load; Audio must not persist a duplicate source lifecycle.

When an authored sound is also a gameplay stimulus, the stimulus is a separate uniquely identified event with source, event type, location/reference, emission time and bounded validity/expiry basis. The source owner emits it once; the perception/AI owner consumes it idempotently. Audio playback start, voice stealing, device output, emitter recreation, volume/mix changes or music reconstruction cannot emit, refresh, duplicate or extend that gameplay stimulus. A one-shot event already included in the save snapshot is not replayed as a new stimulus on restore.

Audio preferences remain in Preferences; transient voice positions and playback cursors remain presentation state unless a future authored sequence explicitly requires otherwise. This is an ownership clarification, not a new MVP audio feature or a new persistent gameplay event family.

## 18. MVP 0.1 audio boundary

MVP requires essential environment and threat sounds only. The proposed minimum audio slice:
- basic footsteps on the surfaces present in the MVP neighborhood;
- a small set of player movement and interaction sounds;
- essential door/container feedback;
- one readable zombie movement/vocalization set;
- basic zombie attack/contact feedback;
- limited ambient bed for the neighborhood;
- essential combat/impact sounds for the implemented defense method;
- simple volume control if included in the implemented pause/settings flow.

MVP does not require:
- a complete adaptive cinematic score;
- a full survivor voice system;
- a large weapon audio library;
- vehicle sounds or alarms;
- full weather soundscape;
- a comprehensive acoustic zone system;
- full localization voice-over;
- a large accessibility audio cue catalogue.

Do not implement an unneeded full music director during P0. P0 explicitly excludes audio content and production HUD. The MVP scope remains controlled by MVP.md and D-012.

## 19. Production pipeline

Proposed pipeline:
1. **Brief:** define gameplay purpose, emotional purpose, source and required variants.
2. **Prototype:** use temporary audio only to validate timing, readability and mix role.
3. **Design:** specify source, duration, loop behavior, distance, priority and gameplay stimulus if any.
4. **Create/source:** record, synthesize or license the asset with documented rights.
5. **Edit:** remove noise, create variants, normalize workflow and mark loop points.
6. **Integrate:** connect to stable event IDs and the correct audio bus.
7. **Mix:** test in isolation and in representative gameplay.
8. **Accessibility review:** subtitles/visual alternatives and volume control.
9. **Performance review:** voice count, decode, memory and CPU.
10. **Rights review:** verify license and attribution.
11. **Approve:** record asset revision and evidence before inclusion in a release build.

Temporary assets must be clearly marked and excluded from release manifests.

## 20. Licensing, provenance and legal review

- Every shipped music and sound asset must have documented commercial-use rights.
- Free-to-download does not automatically mean commercially usable.
- Verify whether attribution, modification, redistribution, territory, platform or duration restrictions apply.
- Record source URLs and license text snapshots in the internal asset register.
- For commissioned work, written agreements must define ownership or license scope, commercial use, derivative rights, editing, credits, delivery formats and permitted distribution.
- Do not assume a marketplace license covers all intended uses; check the actual terms.
- Do not include copyrighted game/movie music, unlicensed samples, recognizable melodies or unauthorized voice likenesses.
- AI-generated audio, if considered, requires a separate provenance and rights review; no legal conclusion is implied here.
- The project must be able to identify and replace any asset whose rights become disputed.

## 21. QA and validation

### 21.1 Functional audio tests
- Every gameplay event produces at most one corresponding stimulus.
- Muting audio does not change zombie hearing or gameplay outcomes.
- Missing audio assets do not block gameplay.
- Repeated events are rate-limited and do not create runaway voices.
- Audio emitters stop or update correctly when their source is destroyed, unloaded or changes state.
- A successful action plays success feedback; a failed action does not play a false success cue.
- Persistent alarms and engines resume from authoritative state after load without duplicate event emission.
- Audio settings persist independently from gameplay saves.

### 21.2 Perception integration tests
- Footstep stimulus varies by approved movement mode and surface.
- Stealth movement reduces stimulus strength as specified by the authoritative gameplay rules.
- Fatigue/injury do not independently alter footstep stimulus strength.
- Vehicle engine and alarm stimuli are emitted by vehicle state, not by the final mixed sound.
- Glass break and gunshot events are emitted once per validated action.
- Thunder does not create targeted attraction.
- Wind and heavy rain masking are tested in the perception system, not inferred from the audio output level.
- Fog affects visual perception only, unless another approved rule says otherwise.

### 21.3 Mix and usability tests
- Critical sounds remain distinguishable during combat and music playback.
- Repeated zombie voices do not sound like a synchronized loop.
- Interior/exterior transitions are coherent.
- Music transitions do not rapidly oscillate when threat state changes.
- Muting each category affects only that category.
- Subtitles and visual cues do not reveal hidden information unfairly.
- The experience remains understandable at conservative listening volume.

### 21.4 Performance tests
Record:
- machine and OS;
- Godot build and audio driver;
- output device and channel layout;
- simultaneous voice count;
- music/ambience streaming state;
- CPU and memory observations;
- frame time with audio enabled and disabled;
- reproducible encounter and scene conditions.

Test representative dense encounters and sustained sessions on the target laptop. No audio performance acceptance should rely solely on an empty scene.

## 22. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Gameplay hearing coupled to mix volume | Exploits and accessibility regression | Separate stimulus and presentation layers |
| Music masks critical threats | Unfair encounter outcomes | Priority mix, ducking and playtests |
| Constant soundtrack | Fatigue and loss of atmosphere | Contextual score and deliberate silence |
| Repetitive zombie voices | Artificial crowd impression | Bounded variants, cadence control and voice caps |
| Too many simultaneous emitters | CPU/memory spikes | Category caps, distance culling and profiling |
| Unclear licensing | Release/legal risk | Asset register and rights gate |
| Accessibility cues reveal hidden threats | Breaks stealth/fairness | Knowledge and perception review per cue |
| Weather sound contradicts simulation | Loss of trust | One authoritative environment state |
| Overbuilt audio tech in MVP | Schedule and performance cost | MVP 0.1 boundary and minimal audio slice |

## 23. Open production decisions

Delegated details:
- final musical palette, motif language and cue roster;
- composer and recording/production workflow;
- exact sound event taxonomy and asset IDs;
- final bus structure and mix priorities;
- attenuation, occlusion and environmental zone settings;
- sample formats, import presets and voice caps;
- exact subtitle/visual sound cue policy;
- voice acting tiers, cast and language plan;
- audio middleware decision, if any;
- final memory/CPU budget and benchmark thresholds.

These decisions do not block the current MVP definition unless a required MVP audio cue cannot be delivered with a lightweight implementation.

## 24. Definition of completion

This bible is ready for production breakdown when:
- every gameplay-relevant sound event has an authoritative producer and consumer;
- audio stimulus and audio presentation are separated in code contracts;
- MVP audio assets are identified and licensed;
- music states and transition logic are mapped to real gameplay context before implementation;
- settings and accessibility behavior are testable;
- asset metadata and rights evidence are recorded;
- performance and QA protocols are executable on the target machine.

Document completion is not asset completion, implementation completion, mix approval, legal clearance or product acceptance.
