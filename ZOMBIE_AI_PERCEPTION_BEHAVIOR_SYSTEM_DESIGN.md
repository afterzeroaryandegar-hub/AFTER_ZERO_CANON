# AFTER ZERO — Zombie AI, Perception & Behavior System Design

- Document status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Scope: Full-game zombie perception, locomotion, pursuit, search, attack, crowd pressure, damage response, and simulation fidelity.
- Product authority: `GDD.md`, `DECISIONS.md`, and `MVP.md` remain controlling.
- MVP boundary: This document does **not** expand MVP 0.1.
- Design principle: Zombies are instinctive, physically constrained threats. Their behavior must be readable, causal, fair, and affordable to simulate.

## 1. Purpose

This specification translates the approved zombie identity and encounter rules into a coherent design contract for design, engineering, animation, audio, level design, and QA.

The system must make zombies dangerous because they notice, approach, accumulate around stimuli, exploit accessible routes, and attack at close range—not because they plan, communicate, coordinate tactically, or possess supernatural awareness.

The design must support:
- Direct visual and auditory perception of physically present survivors.
- Occlusion and environmental cover that behave consistently.
- Gradual attraction to credible sound sources.
- Pursuit of the last credible observed/heard location after losing direct contact.
- Bounded search that ends when evidence becomes stale.
- Navigation constrained by actual traversable geometry and approved obstacle rules.
- Readable attack commitment, contact, recovery, and disengagement opportunities.
- Damage states that visibly and functionally affect movement and attack capability.
- Local crowd pressure without granting zombies group intelligence.
- Reduced-fidelity simulation at distance, with no arbitrary threat creation.
- A small, stable implementation footprint suitable for the approved technical baseline.

## 2. Controlling Approved Rules

The following are approved product constraints. This document may explain and operationalize them, but must not silently alter them.

### 2.1 Zombie identity
- One principal classic zombie archetype with limited grounded variation.
- Behavior remains instinctive and non-tactical.
- Zombies respond to sight and sound.
- They pursue the last credible place where they observed or heard a survivor.
- They do not understand screens, camera feeds, or reflected images as a living person.
- They do not deliberately open doors, operate handles, or actively smash obstacles.
- They normally traverse open, valid entrances and routes.
- Physical pressure from a sufficiently large accumulation may break selected weak barriers under conditions to be defined in detailed design.
- Damage can alter appearance, movement, balance, pursuit capability, and attack capability.
- Limited dismemberment can reduce capability; it is not a full anatomical simulation.
- Some fallen zombies may recover, some may only crawl, and some may be unable to recover, according to damage and remaining mobility.

### 2.2 Perception and stealth
- Visual detection depends on direct sight, visibility conditions, and actual obstruction.
- A complete opaque covering blocks sight; partial, thin, translucent, dirty, tinted, or perforated coverings may still permit detection depending on remaining visibility.
- Vegetation limits sight but does not make a survivor invisible.
- Crouching reduces long-distance visual detectability; it does not grant invisibility at close range or in a clear line of sight.
- Stealth movement reduces footstep noise substantially but is not silent.
- Stealth movement has no independent time limit and does not itself add fatigue; its principal cost is reduced movement speed.
- Footstep noise depends on movement type and ground surface, not directly on fatigue or injury.
- Vehicle movement and engine noise can attract zombies; an active vehicle alarm can attract many zombies from farther away.
- When an alarm stops, attracted zombies investigate its last audible location for a limited period, then return to ordinary behavior or disperse if no new stimulus occurs.

### 2.3 Search, damage, and encounter rules
- When direct contact is lost, zombies inspect the last location where they saw or heard the target and continue only while credible clues remain.
- Search duration and extent depend on stimulus type and environmental conditions; exact values are not approved here.
- Zombies must not track the player's live position through walls, distance, or expired clues.
- Combat must preserve stealth, retreat, and route changes as valid alternatives.
- MVP 0.1 includes one archetype, detection, pursuit, attack, a basic defense/combat method, and the ability to avoid detection and escape. It does not include the full-game ecosystem described here.

## 3. Design Principles and Non-Goals

### 3.1 Principles
1. **Causal perception:** Every detection and reorientation must be attributable to a stimulus the zombie could physically perceive.
2. **No omniscience:** A zombie knows only its current sensory evidence and bounded remembered clues.
3. **Readable escalation:** The player should be able to infer why danger is increasing from sight, sound, movement, and environment.
4. **Physical consistency:** Doors, walls, windows, cover, navigation, and collision must agree.
5. **Instinct over tactics:** Zombies can converge on stimuli, collide, crowd, and follow accessible paths, but do not flank, coordinate, plan, or deliberately outsmart the player.
6. **Bounded persistence:** Search and attraction persist long enough to create tension, not indefinitely.
7. **Damage matters:** Visible damage should correspond to a meaningful capability change, not cosmetic randomness alone.
8. **Performance-aware fidelity:** Detail scales with proximity and relevance; distant simulation must preserve causes and outcomes without running every actor continuously.

### 3.2 Non-goals
- Human-like tactical reasoning, squad coordination, communication, or shared target assignment.
- Supernatural senses, wall vision, smell tracking, heat vision, or detection through electronic images.
- Arbitrary spawning to maintain a desired crowd size.
- Unlimited pursuit or globally shared knowledge of the player's position.
- Universal destruction of all doors, walls, or environmental objects.
- Full rigid-body simulation of every zombie or limb.
- Large enemy class rosters, boss mutations, or special powers.
- A full regional zombie migration/ecology system in MVP 0.1.

## 4. System Architecture and Ownership

The implementation should separate sensory evidence, behavior selection, navigation, action execution, and damage capability. These are logical responsibilities; they do not mandate a specific node hierarchy or code architecture.

### 4.1 Perception layer
Produces time-stamped observations:
- Visual contact with a physically present survivor.
- Audible event with source position, event class, and strength band.
- Loss of a previously valid visual or auditory contact.
- Environmental visibility/occlusion changes relevant to an existing observation.

Perception reports evidence. It does not directly teleport a zombie, select an attack, or rewrite world state.

### 4.2 Memory and stimulus layer
Stores a bounded set of relevant clues:
- Stimulus identifier and type.
- Last credible source position or region.
- Observation time in authoritative game time.
- Confidence/quality band.
- Whether the clue remains actionable or has expired.
- Whether a newer clue supersedes it.

A zombie may retain a last-known location after losing contact. It must not retain a continuously updated player transform unless direct perception is currently valid.

### 4.3 Behavior layer
Chooses a high-level instinctive mode from valid evidence and current capability. It must not perform navigation or damage calculations itself.

### 4.4 Locomotion and navigation layer
Moves toward a valid destination using traversable paths, local obstacle avoidance, and collision constraints. Navigation failure must not be converted into wall penetration or teleportation.

### 4.5 Action and combat layer
Owns attack anticipation, active contact window, recovery, hit validation, and interruption. It emits validated contact events to the damage/infection systems.

### 4.6 Damage and capability layer
Owns health/damage state and the capability profile derived from damage. It communicates movement, balance, attack, and recovery constraints to behavior and locomotion.

### 4.7 World and persistence ownership
The active local zombie entity owns its exact state. Regional or distant summaries must not also advance the same zombie as a second authoritative actor. The world simulation design governs fidelity transitions and aggregate state.

## 5. Perception Model

### 5.1 Visual perception

Visual detection should be evaluated from the zombie's physical viewpoint using a limited field of view, effective distance, visibility conditions, and line-of-sight obstruction.

Candidate inputs:
- Relative direction and distance.
- Field-of-view inclusion.
- Clear line of sight or partial occlusion.
- Lighting and visibility conditions.
- A bright light source or sudden illumination may attract nearby zombies' attention toward its source, as defined by GDD.md. This is a bounded orientation/approach stimulus; it does not reveal a survivor's exact position or create a new sensory capability.
- Keep illumination's two roles distinct: it changes visual detection conditions, and a salient light source may independently attract attention.
- Target posture and movement.
- Environmental cover, including vegetation and building openings.
- Transparent, translucent, opaque, or perforated surfaces.
- Zombie damage or impairment that plausibly affects perception, if such effects are later validated.

No numeric field-of-view angle or visibility multiplier is canonized by this document. GDD.md section 19.3.1 already records Proposed starting ranges for day/night visual detection distance, hearing distance by stimulus class, last-stimulus memory, and initial search radius. Treat those ranges as proposal anchors for prototyping—not approved final values—and validate them together rather than replacing them with undocumented assumptions.

### 5.2 Direct sight and occlusion

The system must distinguish:
- **Clear view:** Direct visual contact can be established if other conditions permit.
- **Partial obstruction:** Detection quality is reduced or intermittent; the system may retain uncertainty rather than treating the target as fully visible or fully hidden.
- **Opaque obstruction:** Direct sight is blocked.
- **Transparent physical barrier:** Sight may remain possible even when physical movement is blocked.
- **Open gap:** A valid sight line may pass through the opening.
- **Visual noise/attenuation:** Dirt, tint, fogging, thin fabric, mesh, posters, labels, or partial coverings reduce visibility according to their actual coverage and opacity; they are not universal binary concealment flags.

The implementation should prefer authored material/occlusion properties or simple, testable visibility categories over expensive per-pixel analysis.

### 5.3 Approved glass and covering behavior

The following distinctions must be represented consistently:
- Clear glass blocks physical passage but does not inherently block sight.
- A fully opaque, complete covering blocks visual detection through the covered area.
- Partial posters, labels, newspaper, fabric, mesh, or damaged window sections leave sight paths wherever real openings remain.
- Thin or translucent fabric may permit detection.
- Tinted, dirty, cracked, or fogged glass can reduce clarity but is not automatically opaque.
- A broken window's open section permits direct sight if the zombie has a valid view through it.
- Screens, CCTV feeds, monitors, and mirror reflections do not count as direct observation of a survivor.
- A moving shadow may attract attention or cause orientation toward the shadow's location, but does not establish exact knowledge of the survivor's body position.

Level content must not use a visual material as concealment if its gameplay opacity contradicts its visible appearance.

### 5.4 Crouching and vegetation

Crouching is a visibility modifier, not invisibility. It can make a survivor harder to detect at longer distance, but a nearby survivor in clear view remains detectable.

Vegetation and environmental cover should reduce the quality or continuity of visual contact according to actual density and geometry. Moving through dense vegetation may still expose the survivor through gaps, motion, or close proximity.

### 5.5 Auditory perception

Sound events should be emitted by their source systems and carry a compact description:
- Source position.
- Event category (for example: footstep, fast movement, impact, gunshot, engine, alarm, environmental breakage). A distinct Run/Sprint category is conditional on separate movement-capability approval.
- Relative intensity band.
- Event time.
- Optional propagation/occlusion context where supported.

The zombie perception system evaluates whether an event is audible under the current conditions. It should not require full acoustic ray tracing or a complex simulation for every surface.

Approved sound relationships:
- Walking and fast movement produce different footstep noise; any distinct Run/Sprint mode remains conditional on separate approval.
- Ground surfaces alter footstep noise.
- Stealth movement minimizes but does not eliminate footstep noise.
- Fatigue and injury do not directly change footstep sound.
- Vehicle movement and engine sound can attract nearby zombies.
- Vehicle alarms can attract many zombies from farther away.
- Once an alarm stops, zombies investigate the last audible source location for a bounded period.

Exact loudness, falloff, and hearing thresholds remain tuning work. The proposed starting distance bands in GDD.md section 19.3.1 must be retained as the current proposal reference for ordinary movement, loud sounds, and open-air gunshots; building/obstacle attenuation and final values require prototype validation. The proposed memory duration and search radius in that same section are likewise starting points, not final values. Vehicle archetype source-side event bands are proposed in VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md §4.0.4; this AI document remains authoritative for audibility, listener eligibility, propagation/occlusion, stimulus arbitration, memory and search behavior. Vehicle bands do not set a detection radius or override the GDD hearing-distance proposal.

### 5.6 Sound propagation and obstruction

Use a readable, affordable approximation:
- Distance attenuates sound.
- Relevant obstacles or closed structures may attenuate or block sound according to a small set of authored categories.
- The system may use broad environmental zones or a limited number of obstruction checks.
- The same event must not be delivered repeatedly to one zombie as if it were multiple independent events.
- A sound source's position is the source location, not the player's later location.
- If a source moves (for example, a moving vehicle), subsequent sound events may update the perceived source only while the sound remains audible.

Do not let sound events reveal exact actor identity or intent unless the event itself justifies it. Zombies are attracted to audible stimuli; they do not understand what an engine, alarm, or gun is.

### 5.7 Combining sight and sound

Visual and auditory evidence may coexist. A fresh direct visual observation should normally supersede an older, weaker sound clue. A new sound may redirect an investigating zombie if it is more credible or salient under the tuning model.

The system should retain provenance for the current destination:
- Direct visual observation.
- Audible event.
- Last-known location from a previous observation.
- Crowd/physical obstruction response (not a target clue).

This allows QA to verify why a zombie selected a destination.

## 6. Memory, Last-Known Position, and Search

### 6.1 Last-known location contract

When a zombie loses direct contact, it may retain the last credible location where it observed or heard the survivor. This is a location clue, not live tracking.

The record should include:
- Position or navigation region.
- Source type (visual or auditory).
- Observation time.
- Confidence/quality.
- Expiration or bounded search policy.
- Stable event/reference identifier for debugging and persistence where required.

A new valid observation replaces or updates the clue. A clue must not move with the player after contact is lost.

### 6.2 Search behavior

A bounded search may consist of:
1. Move toward the last credible source location using a valid path.
2. Inspect/reach the location within the limits of the movement model.
3. Perform a short, bounded local investigation using simple nearby positions or a limited search area.
4. Respond to a new valid stimulus if one is received.
5. Abandon the stale clue and return to ordinary behavior when the search policy expires or the route is invalid.

This is an instinctive investigation pattern, not a systematic room-clearing algorithm. Zombies do not infer where a survivor must have gone, check every hiding place, or search buildings intelligently.

### 6.3 Search termination

Search must end or change when:
- Its bounded time or work budget expires.
- The source location is reached and no fresh clue remains.
- A route is permanently inaccessible under approved obstacle rules.
- A more credible new stimulus supersedes the old clue.
- The zombie becomes unable to continue due to damage or world state.
- The entity is deactivated under an approved fidelity transition.

Exact time, radius, and retry limits are not fixed here. They must be tuned against fairness, encounter duration, and target-hardware performance.

### 6.4 Fairness and player counterplay

The player should be able to break pursuit through meaningful actions:
- Break line of sight using real geometry or opaque cover.
- Reduce sound and avoid creating new audible clues.
- Change route after leaving the last-known location.
- Use buildings, barriers, and exits according to their physical rules.
- Remain still or concealed where the environment actually blocks perception.

Counterplay must not become a guaranteed escape button. A zombie may continue to investigate a valid last-known location, and nearby noise can create a new clue.

## 7. High-Level Behavior State Model

The following state model is proposed for implementation and tuning. It does not create new zombie archetypes.

| State | Purpose | Entry evidence | Exit conditions |
|---|---|---|---|
| Idle / Roam | Ordinary local movement or low-activity behavior | No actionable target clue | Valid sight or sound |
| Orient | Turn toward a credible stimulus | New visual or audible event | Route/approach selected; clue invalidated |
| Approach Stimulus | Move toward an audible source or another explicitly supported stimulus, including a salient light source | Audible event or validated light-source stimulus with a known source | Visual contact, source reached, clue superseded/expired |
| Pursue | Move toward currently visible survivor | Direct visual contact | Sight lost, route blocked, attack range reached |
| Investigate Last Location | Search bounded last-known location | Direct contact lost with valid memory | New stimulus, search completion, expiry, incapacity |
| Attack | Execute a committed close-range attack | Valid range, facing, path/contact conditions | Hit/miss resolution and recovery |
| Recover | Complete post-attack or interruption recovery | Attack/action completes | Ready for another valid action |
| Stagger / Fall | React to impact or loss of balance | Valid damage/impulse event | Recover, crawl, or remain unable to rise |
| Crawl | Move with severely reduced mobility | Leg/mobility capability impaired | Continued crawl, further damage, or incapacitation |
| Incapacitated | No meaningful movement/attack capability | Damage state removes required capability | No recovery unless a supported transition exists |

The table is a proposed behavioral organization, not a claim that every state must be a separate engine state or animation. Engineering may merge states if the resulting behavior remains testable and readable.

### 7.1 Priority and interruption

Proposed priority:
1. Immediate valid attack/contact resolution when already committed and physically possible.
2. Fresh direct visual contact.
3. High-credibility new sound.
4. Existing last-known clue.
5. Ordinary local behavior.

This priority is a starting proposal. It must be tuned so a minor distant noise does not implausibly cancel an imminent nearby threat, and an old clue does not override fresh evidence.

### 7.2 No tactical behavior

The system must not:
- Deliberately flank or surround the player.
- Coordinate attack timing with other zombies.
- Assign roles or targets to a group.
- Predict the player's route from strategic reasoning.
- Operate doors, switches, vehicles, or tools.
- Use cover tactically.
- Communicate target positions to unseen zombies.

Multiple zombies can independently respond to the same audible stimulus. Their convergence is a consequence of shared sensory exposure, not shared intelligence.

## 8. Locomotion, Navigation, and Obstacles

### 8.1 Path validity

A zombie can move only through a physically valid, navigable route. Navigation must respect:
- Walls and closed barriers.
- Open doors and accessible entrances.
- Window openings are never valid zombie traversal routes, including open, broken, or ground-level windows; building entry is limited to the non-window entrances allowed by GDD.md.
- Collision geometry and traversal constraints.
- Damage-impaired movement capability.
- Local crowd congestion and narrow passages.

Navigation failure must produce a grounded result: stop, reorient, crowd, or investigate another currently perceived stimulus. It must never silently permit passage through solid geometry.

### 8.2 Doors and barriers

Approved behavior:
- Zombies pass through open doors and valid open entrances.
- Zombies do not grasp handles or deliberately open closed doors.
- A closed door blocks an individual zombie under ordinary conditions.
- A sufficiently large physical accumulation may break selected weak barriers under specific conditions.
- This collective break is caused by physical pressure, not intentional striking or coordinated demolition.

The weak-barrier list, structural thresholds, required crowd conditions, and break timing are not yet canonized. Detailed design must propose a limited authored set and test it against level geometry.

### 8.3 Crowd pressure against barriers

If a barrier is eligible for crowd-pressure failure, the system should evaluate a bounded local pressure measure based on physically present zombies pressing against the same barrier region.

The calculation should:
- Count only valid nearby entities actually constrained by the barrier.
- Avoid double-counting the same entity across adjacent barrier segments.
- Require sustained or otherwise validated pressure rather than a single collision impulse.
- Trigger only on authored eligible barriers.
- Produce one authoritative break event.
- Preserve debris/collision state consistently with world persistence.
- Avoid running expensive physics simulations for every body in a crowd.

No universal zombie-count threshold or barrier strength is approved in this document.

### 8.4 Narrow spaces and congestion

Zombies may bunch up, slow, or temporarily obstruct one another in narrow spaces. This is expected physical crowd behavior, not tactical coordination.

The movement system should avoid:
- Unbounded force accumulation.
- Violent jitter or perpetual collision loops.
- Teleportation through a crowd.
- Perfect synchronized movement.
- Permanent deadlocks where a small local correction can safely resolve the blockage.

Crowd resolution must remain deterministic enough for repeatable QA where practical.

## 9. Attack and Close-Contact Behavior

### 9.1 Attack eligibility

A zombie may initiate an attack only when:
- It has a valid close-range target observation or contact condition.
- The target is within the attack's validated range and direction.
- The navigation/collision state permits physical contact.
- The zombie retains the capability required for that attack.
- The attack is not blocked by a valid obstacle.

No attack may hit through walls, closed doors, or implausible distance.

### 9.2 Attack phases

A proposed attack action has:
1. **Anticipation:** Readable commitment before contact.
2. **Active window:** The interval in which a hit can be validated.
3. **Resolution:** Hit, miss, or blocked contact is determined once.
4. **Recovery:** The zombie completes the action before another full attack can begin, subject to interruption by damage.

Exact timings and animation lengths are prototype parameters, not canon.

**Proposed starting attack timing window:**
- Anticipation / readable wind-up: **0.8–1.1 seconds**.
- Active contact window: **0.15–0.25 seconds**.
- Recovery after hit, miss or blocked contact: **1.1–1.5 seconds** before another full attack can begin.
- A single attack action can emit at most one validated damage/contact event. A bite event still follows the separate single-event identity contract in Section 9.3.1.
- These timings are deliberately slow enough to communicate danger and allow a responsive player to evade or reposition, but they remain Proposed until combat animation and playability review.

### 9.3 Hit validation

A successful hit requires a valid attack window and physical contact under the combat system's authoritative hit-resolution rules. Visual animation overlap alone is insufficient.

The combat system emits a validated contact event. The health/injury system resolves physical damage. The infection system independently evaluates whether the contact qualifies as an actual bite under its approved rules.

A scratch, proximity, blood contact, or ordinary zombie attack must not create Zombie Infection unless it is validated as a bite. Only a confirmed zombie bite can create or increase infection.

### 9.3.1 Bite event emission contract

A single validated bite contact emits one bite event only. The event carries one stable contact identity so the Health system applies 15 HP total (replacing the ordinary 10 HP attack value) and the Survival/Medical system increments the unresolved bite count once. Neither system may infer or replay the bite from animation overlap or repeated collision callbacks. The bite count and infection deadlines follow the Survival/Medical case state machine.

### 9.4 Multiple attackers

Several zombies may threaten the player at once, but attack resolution must avoid arbitrary simultaneous damage from overlapping hitboxes. Each attack should have a readable commitment and a single authoritative resolution.

The system may stagger or serialize attacks where needed for fairness, but must not make zombies appear coordinated or deliberately take turns. Any spacing behavior is a local collision/animation constraint, not tactical planning.

### 9.5 Attack interruption

A valid hit to a zombie may interrupt its anticipation, active action, or recovery according to impact and remaining capability. Interruption must be consistent and must not create an infinite stun-lock loop.

## 10. Damage, Falling, Recovery, and Dismemberment

### 10.1 Capability-driven damage

Damage should affect a compact set of gameplay capabilities:
- Locomotion speed and stability.
- Ability to stand or recover from a fall.
- Ability to pursue effectively.
- Ability to perform relevant attacks or grabs.
- Balance and reaction to impacts.

The implementation should use a small number of authored damage/capability bands rather than simulate every anatomical structure independently.

**Proposed compact zombie damage bands (one Health value; no per-limb health bars):**

| Remaining Health | Capability state | Baseline consequence |
|---|---|---|
| 51–100 HP | Functional | Normal authored movement and attack capability; valid impacts may still stagger briefly. |
| 1–50 HP | Impaired | Movement speed reduced by 20%; attack recovery increased by 20%. Region-specific hit effects may further remove a supported limb capability only when an explicit authored damage event justifies it. |
| 0 HP | Incapacitated / neutralized | Cannot pursue or attack; remains as a persistent corpse/world object under the corpse rules. |

- A temporary fall or stagger is not the same as 0-HP incapacitation; a zombie may recover if its remaining capability permits.
- Crawling is allowed only when an explicit leg/mobility impairment state supports it; do not create separate limb Health bars.
- These bands are Proposed. The one-zombie archetype, 100 HP baseline and hit-region multipliers remain the GDD starting anchors.

### 10.2 Visible feedback

A damage state should be legible through appropriate combinations of:
- Posture and gait.
- Movement speed and stability.
- Attack reach or inability to use a limb.
- Fall/crawl behavior.
- Limited visual damage or missing-part representation.
- Audio cues where useful.

Cosmetic damage must not imply a capability loss that does not exist, and capability loss must not be visually misleading.

### 10.3 Falling and recovery

A fallen zombie may:
- Recover to standing if its remaining capability permits.
- Continue moving only by crawling if standing is not possible but ground movement remains.
- Remain incapacitated if damage prevents meaningful recovery or movement.

The exact mapping from damage to recovery capability is a tuning and animation-design task. Do not introduce extra special zombie classes to express these outcomes.

### 10.4 Limited dismemberment

Dismemberment is selective and gameplay-driven:
- Leg loss may reduce or remove effective pursuit movement.
- Arm/hand loss may reduce or remove supported attack or grabbing capability.
- Other body damage should be represented only where it creates a clear, supportable gameplay effect.

Avoid universal limb simulation, procedural gore complexity, and large combinatorial animation sets. The approved direction is limited, readable, and performance-conscious.

### 10.5 Persistence

If a zombie's damage state persists in the world, save only the authoritative state needed to reconstruct its meaningful capabilities and appearance. Do not store transient per-frame animation or physics data unless the persistence architecture explicitly requires it.

Save/load must not restore a zombie to a healthier or more capable state than the last committed state. Damage events and capability changes must not be applied twice after reload.

## 11. Stimulus Attraction and Local Crowd Behavior

### 11.1 Independent response to shared stimuli

A sound event may be heard by multiple zombies. Each eligible zombie independently evaluates the same event according to its own position, hearing conditions, current state, and capability.

The event system should distribute one event reference to eligible listeners rather than creating a separate fictional sound source for every listener.

### 11.2 Convergence without coordination

When many zombies hear the same event, they may converge on its source through independent movement. This can create:
- Accumulation around an alarm or repeated noise source.
- Congestion at entrances and corridors.
- Pressure on an eligible weak barrier.
- A changing local hazard after the original source stops.

They do not share a group target memory, assign approach lanes, or coordinate actions.

### 11.3 Dispersal and return to ordinary behavior

When a stimulus ends, zombies may continue toward its last audible location and perform a bounded investigation. Without fresh evidence, they eventually stop searching and return to ordinary behavior or gradually disperse.

The exact dispersal model is open for prototype. It must not erase zombies arbitrarily or cause them to snap instantly to unrelated locations.

### 11.4 No population quota spawning

Threat levels and crowd size must be caused by existing entities, authored scenario placement, or a separately approved world-generation/simulation rule. This AI design does not authorize spawning zombies to maintain a target count or to punish player success.

## 12. Environment and District Interaction

Zombie behavior should respond to local geometry and stimulus context, not to abstract district labels alone.

Examples:
- Residential interiors create short sight lines, doors, rooms, and close-range encounter risk.
- Commercial streets may provide long sight lines interrupted by storefronts and open entrances.
- Industrial spaces may contain large obstacles, corridors, and noisy interactable objects.
- Medical and military spaces may have controlled access points and varied internal visibility.
- Outskirts may expose long-distance visibility while offering less immediate cover.

These are level-design contexts, not hard-coded behavior classes. The same zombie rules must remain valid across districts.

### 12.1 Doors, windows, and destructible components

A level-authored component must expose consistent gameplay properties:
- Whether it blocks sight.
- Whether it blocks sound and to what broad degree.
- Whether it blocks physical traversal.
- Whether it is eligible for crowd-pressure failure.
- Whether its state is persistent.
- Whether a break/open transition changes navigation and perception immediately.

A broken window, opened entrance, or failed barrier must update collision, navigation, sight, and sound consistently. Avoid mismatches where a zombie can see through a surface but the level's visual representation suggests full concealment, or can walk through a closed obstacle.

### 12.2 Weather and visibility

Weather, lighting, and environmental visibility may influence perception only through supported world-system inputs. Do not invent new zombie senses or use weather as an arbitrary difficulty multiplier.

The exact interaction of rain, fog, wind, darkness, and hearing remains a tuning task coordinated with the environment/audio design.

## 13. Simulation Fidelity and Performance

### 13.1 Fidelity tiers

Use the world simulation architecture's fidelity model:
- **Active Local:** Exact local perception, navigation, animation, attacks, and damage for zombies relevant to the player.
- **Near Region:** Reduced update frequency and simplified movement/behavior for entities that remain meaningfully connected to the active encounter.
- **Inactive / Distant:** Aggregate threat and causal events only where supported by the world simulation design; no continuous full AI for every zombie.

These tiers describe intended design, not an authorization to implement regional zombie ecology in MVP 0.1.

### 13.2 Safe transitions

When an entity changes fidelity:
- Preserve its authoritative identity and disposition.
- Commit exact local state before replacing it with a summary.
- Do not simulate both detailed and aggregate representations over the same interval.
- Reconcile the latest summary before restoring active behavior.
- Do not fabricate exact zombie positions from an aggregate threat band.
- Preserve cause and event provenance for meaningful changes.
- Do not respawn an entity simply because a summary is missing.

### 13.3 Performance strategy

Recommended order:
1. Limit active perception checks to relevant local entities.
2. Use event-driven sound delivery rather than polling every sound source continuously.
3. Use simple line-of-sight and authored occlusion categories.
4. Reuse navigation data and avoid unnecessary path recomputation.
5. Update distant entities at reduced frequency or aggregate them.
6. Bound search work, crowd checks, and simultaneous attack resolution.
7. Profile actual worst-case scenes before choosing actor-count limits.

No numeric CPU, memory, actor-count, detection-range, or frame-time budget is established here. The approved target hardware and FPS goals remain unverified until measured in a representative build.

## 14. UI, Audio, and Player Feedback

The game should communicate threat through the world first:
- Visible movement, silhouettes, posture, and damage.
- Footsteps, groans, impacts, and directionally useful cues.
- Environmental signs of crowd accumulation or barrier stress.
- Clear feedback when the player's own movement or actions create noise.

Avoid permanent enemy markers, omniscient threat indicators, or persistent health bars over all zombies. Existing combat UI rules remain authoritative: target health is shown only while aiming at or locking onto a target.

Audio must not reveal information the source could not plausibly transmit. Direction, distance, obstruction, and event character should remain understandable without implying exact coordinates through walls.

Accessibility options may adjust mix, subtitle/caption availability, and visual cue strength without changing the underlying perception simulation.

## 15. Persistence and Data Contracts

Persistent zombie state should be compact and versioned. Candidate fields:
- Stable entity ID and archetype/content version.
- Current authoritative location/disposition.
- Damage/capability state.
- Current high-level behavior state only if required for deterministic continuity.
- Last-known clue only when it must survive a save/load and is part of meaningful behavior.
- Relevant active stimulus reference and expiration basis.
- Barrier/crowd-pressure event references where persistent world changes occurred.
- Last committed simulation time/version.

Transient data such as per-frame steering, animation blend weights, temporary collision impulses, and raw sensory polling results should normally be reconstructed.

### 15.1 Save/load invariants
- One zombie has one authoritative representation at a time.
- A damage event is committed once.
- A barrier break is committed once.
- A stimulus is not replayed as a new event after reload unless the source actually emits it again.
- Expired clues do not become fresh on load.
- A stale last-known location does not track the player.
- A zombie cannot regain lost capability due to a default-state reset.
- An inactive aggregate and active actors cannot both account for the same threat.

Any schema change must follow the approved persistence/versioning process. This document does not authorize a save-schema expansion for MVP 0.1.

### 15.2 Persistent-state ownership and event handoff — PROPOSED

Zombie/AI is the sole writer for persistent zombie actor identity/archetype reference, authoritative location/disposition, damage/capability state, continuity-required high-level behavior, bounded encounter memory/clues, active stimulus reference/expiration basis and last committed simulation time/version. Combat owns attack/hit cause resolution and emits the validated damage event; Zombie/AI commits the resulting persistent zombie capability/damage state exactly once. Combat must not maintain a second zombie health or capability ledger.

Survival/Health remains the owner of player and applicable actor health, injury and infection truth. World/Building owns durable barrier/building/fixture structural changes. Audio may provide a gameplay stimulus only as one uniquely identified source event; Zombie/AI consumes that event under its priority, expiry and replay rules. Audio playback voices, animation, navigation steering, raw sensory polling and per-frame collision impulses are transient projections and are reconstructed, not restored as competing actor truth.

On restore, resolve actor and archetype versions before activating the actor; restore only valid bounded clues and stimuli; reject or expire stale references deterministically; never reset damage/capability to archetype defaults. Event delivery and damage application are idempotent by the originating event/transaction identity. These rules clarify existing ownership and do not authorize new MVP save fields or expanded encounter persistence.

## 16. Tuning and Validation Plan

All unapproved numeric parameters must be tuned through controlled prototypes. Record the build, scenario, settings, hardware, and observed outcome.

### 16.1 Perception tests
- Clear sight at varied distances and angles.
- Target entering and leaving field of view.
- Opaque wall, closed door, clear glass, open window, broken window.
- Partial poster/newspaper/fabric, mesh, tinted/dirty/fogged glass.
- Dense and sparse vegetation.
- Crouched and standing target at near and far distances.
- Moving shadow without direct body visibility.
- Screen/CCTV image and mirror reflection must not trigger direct detection.
- Darkness, lighting, and supported weather variations.

### 16.2 Auditory tests
- Walk versus fast movement on representative surfaces; test a distinct Run/Sprint mode only if it is separately approved.
- Stealth movement at close and farther distances.
- Footstep events with and without relevant obstruction.
- Repeated impacts, gunshots, engine noise, and vehicle alarm.
- Moving sound source and stationary sound source.
- Alarm stopping followed by bounded investigation and return to ordinary behavior.
- One event must not be double-delivered to the same listener.
- Fatigue and injury must not independently alter footstep sound.

### 16.3 Memory and search tests
- Lose sight behind an opaque wall.
- Lose sight after crossing a doorway or changing elevation where supported.
- Last-known position remains fixed after contact is lost.
- New sound supersedes or competes with an older clue according to documented priority.
- Search ends after its bounded policy.
- Invalid route does not cause wall penetration.
- No clue remains actionable forever.
- Save/load during pursuit and investigation preserves only valid state.

### 16.4 Navigation and crowd tests
- Open versus closed doors.
- Valid and invalid window traversal.
- Single zombie blocked by a closed door.
- Multiple zombies accumulating at an eligible weak barrier.
- Same crowd at a non-eligible strong barrier.
- Crowd pressure does not double-count actors or repeatedly break the same barrier.
- Narrow corridor congestion resolves without teleportation or perpetual jitter.
- Navigation changes immediately after a valid barrier state change.

### 16.5 Attack and damage tests
- Attack anticipation, active window, miss, hit, blocked contact, and recovery.
- Attack cannot hit through solid geometry.
- Attack interruption by valid damage.
- Multiple attackers do not cause unfair duplicate hit resolution.
- Bite contact is validated separately from ordinary physical damage.
- Non-bite damage never creates Zombie Infection.
- Leg impairment changes pursuit capability consistently.
- Arm/hand impairment changes only supported attack capabilities.
- Fall, stand, crawl, and incapacitation transitions match capability state.
- Save/load preserves committed damage and does not replay it.

### 16.6 Fairness and playtest tests
- Player can understand why detection occurred.
- Player can break sight and create meaningful distance.
- Stealth is quieter but not perfectly silent.
- Search creates tension without becoming unlimited.
- A nearby zombie does not ignore a visible survivor for an implausible distant stimulus.
- Zombies never coordinate tactically or gain knowledge from unseen entities.
- Combat, stealth, and escape remain viable responses.

### 16.7 Performance tests
- Representative interior and exterior encounters.
- Multiple zombies hearing one sound event.
- Dense local crowd at a constrained entrance.
- Simultaneous perception, navigation, and combat activity.
- Repeated path invalidation and obstacle state changes.
- Worst-case local encounter on the actual target laptop.
- Record frame-time distribution, CPU observations, memory, active actor count, and test conditions.

A design review or unit test is not proof of target-hardware performance. Performance claims require repeatable measurements.

## 17. MVP 0.1 Boundary — Explicit and Unchanged

MVP 0.1 remains the small authored vertical slice defined in `MVP.md`.

**Included only to the extent already approved:**
- One zombie archetype.
- Basic visual/auditory detection as needed to satisfy detection and stealth acceptance.
- Pursuit and attack.
- A basic defense or combat method.
- Ability to avoid detection and escape.
- Essential sound feedback for threat readability.

**Not added to MVP by this document:**
- Full sensory simulation across all material types and environmental conditions.
- Advanced clue confidence, multi-stimulus arbitration, or complex search patterns beyond the minimum needed for fair pursuit.
- Large crowd convergence and crowd-pressure barrier destruction.
- Advanced damage capability matrices, extensive dismemberment, and broad fall/crawl variation beyond any already approved minimum.
- Regional zombie ecology, migration, distant simulation, or population management.
- Expanded persistence or save schema solely for full-game zombie AI.
- Additional zombie archetypes or special behaviors.

If an existing MVP acceptance criterion requires a narrow behavior, implement the smallest reliable version that satisfies it. Do not use this document as authorization to broaden the vertical slice.

## 18. Open Design and Engineering Work

These items are delegated to the relevant disciplines unless they change an approved product decision:
1. Prototype a minimal perception model with direct sight, simple occlusion, and event-driven sound.
2. Compare candidate field-of-view, distance, and attenuation curves through controlled playtests.
3. Define a bounded search policy and validate player counterplay.
4. Define a small authored list of barrier types eligible for crowd-pressure failure, if retained for the full game.
5. Map damage capability bands to the smallest viable animation set.
6. Validate navigation behavior around doors, windows, crowds, and broken barriers.
7. Reconcile zombie entity ownership with the world simulation and persistence architecture.
8. Profile representative worst-case encounters on target hardware.
9. Produce an implementation test matrix and debugging telemetry for stimulus provenance.

Escalate to the Product Owner before any change that alters zombie identity, introduces new senses or tactical intelligence, changes approved stealth rules, changes bite-only infection, or expands MVP 0.1.

## 19. Definition of Done

This design is ready for detailed systems review when:
- Approved zombie identity and perception rules are preserved.
- Every detection can be traced to a credible stimulus.
- Last-known location is distinct from live player tracking.
- Search is bounded, fair, and testable.
- Navigation respects physical barriers and approved door behavior.
- Crowd pressure, if implemented, is physical and limited to eligible barriers.
- Attacks have validated contact and readable recovery.
- Damage changes only supported capabilities and remains visually legible.
- Bite validation remains separate from ordinary damage.
- Active and distant simulation have one authoritative owner.
- Persistence cannot duplicate events, restore lost capability, or recreate stale clues.
- Performance requirements are measured rather than invented.
- MVP 0.1 remains unchanged.

**Guiding principle: A zombie should feel relentless because it follows what it can genuinely see or hear—not because the game secretly tells it where the player is.**
