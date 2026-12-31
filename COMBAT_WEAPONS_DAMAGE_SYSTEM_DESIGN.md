# AFTER ZERO — Combat, Weapons & Damage System Design

- Document status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Scope: Full-game combat and damage design; implementation details remain subject to prototyping and validation.
- Product authority: The approved GDD, DECISIONS.md, and MVP.md remain controlling.
- MVP boundary: This document does **not** expand MVP 0.1.
- Design principle: Credible, readable, consequential combat without turning survival into a combat-only game.

## 1. Purpose and Design Goals

This document defines a coherent combat model for AFTER ZERO: player combat, zombie behavior in encounters, weapon families, targeting, damage, injury, defense, stealth interactions, encounter pacing, balance, persistence, accessibility, and QA.

Combat must reinforce the game's central identity: an ordinary survivor navigating a dangerous, persistent world. The player is not a superhero, and combat is not a mandatory answer to every threat. Preparation, awareness, positioning, sound discipline, route choice, retreat, and cooperation can be as important as weapon skill.

### 1.1 Goals

1. Make every encounter legible: the player should understand what detected them, what threat is imminent, and why an action succeeded or failed.
2. Give melee and firearms distinct tactical identities, costs, and risks.
3. Preserve stealth and escape as complete, viable approaches rather than temporary pre-combat states.
4. Make damage consequential without relying on opaque instant deaths or excessive micro-management.
5. Support the elevated third-person oblique camera and readable 360-degree camera rotation.
6. Keep zombie behavior grounded in the approved classic, instinctive identity.
7. Support long-term equipment wear and survivor capability without requiring the player to manage every minor detail.
8. Scale encounter complexity and simulation fidelity to distance, relevance, and performance budget.

### 1.2 Non-goals

- A competitive shooter, fighting game, or combo-driven action game.
- Supernatural zombie powers, boss-only mutations, or a large roster of fantasy enemy classes.
- Full-body anatomical simulation, universal destructibility, or physically simulated ballistics for every object.
- Mandatory combat, mandatory killing, or progression balanced around maximizing kills.
- A detailed medical simulator or a separate injury minigame for every wound.
- Full combat implementation in MVP 0.1 beyond its explicitly approved minimum threat interaction.

## 2. Controlling Product Decisions

The following are approved constraints and must not be silently changed by this design:

- AFTER ZERO is a 3D, single-player, fully offline survival game for Windows PC in the current production scope.
- The main camera is Elevated Third-Person Oblique / Isometric-readable, not first-person or over-the-shoulder. The player can rotate it freely through 360 degrees.
- Combat is not the only valid response. Stealth, escape, and changing route are valid choices.
- The main zombie identity is classic and instinctive, with limited grounded variation rather than fantasy abilities.
- Zombies react to sight and sound, pursue the last credible place where they observed or heard the player, and must respect perception and occlusion.
- Zombies can show visible and behavioral damage, suffer limited dismemberment, fall, and recover where appropriate to their remaining capability.
- Targeting is direct, with limited assistance. Optional lock-on to one target is supported. A health bar is shown only while aiming at or locking onto a target.
- Player infection is bite-only. The approved infection timeline and treatment rules remain outside the scope of this combat document and must be respected by damage events.
- Injury and health are medium-depth systems: meaningful consequences, but not exhaustive simulation.
- MVP 0.1 contains one zombie archetype, detection, pursuit, attack, at least one basic defense or combat method, and the ability to avoid detection and escape.

Where this document proposes new rules, values, taxonomies, or behavior, they are design proposals and not approved product decisions.

## 3. Encounter Design Principles

### 3.1 The encounter loop

A typical encounter follows this readable sequence:

1. **Awareness:** The player notices environmental cues, movement, silhouettes, sound, or a zombie.
2. **Assessment:** The player estimates number, distance, approach routes, visibility, noise risk, and available exits.
3. **Choice:** Engage, remain hidden, distract, reposition, block access, or leave.
4. **Execution:** Movement, timing, weapon handling, terrain, current fatigue/injury state, and enemy state determine the result.
5. **Consequence:** Noise, injury, ammunition use, weapon condition, time, and changed local threat persist as appropriate.
6. **Recovery:** The player creates distance or reaches safety, assesses injuries, restores readiness, and decides whether to continue.

The interface must not force these stages into a rigid sequence. A surprise encounter may begin at any point, but the game should provide fair cues and readable reactions whenever practical.

### 3.2 Combat has a cost

Combat can cost health, time, ammunition, durability, supplies, and positional advantage. Existing Fatigue and injury states may influence performance, but the design does not introduce a separate Stamina resource or Stamina bar. It can attract additional zombies or expose the player to other hazards. These costs should be communicated through play and feedback, not hidden arbitrary penalties.

### 3.3 No universal best weapon

Weapons should be evaluated across reach, speed, control, noise, stopping potential, durability, handling burden, resource cost, and environmental suitability. A weapon that excels in one dimension should have meaningful trade-offs elsewhere.

### 3.4 Fairness and readability

- Attacks need readable anticipation, active threat, and recovery windows.
- Hit detection must be consistent with animation and visible range.
- The camera must not hide imminent threats without providing compensating audio or UI cues.
- Multiple enemies may create pressure, but unavoidable overlapping damage should be avoided.
- The player must retain a reasonable opportunity to disengage when the world geometry and current state permit it.

## 4. Player Combat State Model

The player combat controller should use explicit, testable states rather than a large collection of loosely coupled booleans.

Proposed high-level states:

- **Ready:** No immediate weapon action; movement and observation are available.
- **Aiming / Targeting:** Weapon or attack direction is being deliberately controlled.
- **Attacking:** A melee strike or firearm action is executing.
- **Recovering:** The player is completing post-action recovery and cannot immediately begin every other action.
- **Guarding:** A defensive posture is active where the equipped weapon or item supports it.
- **Dodging / Evading:** A short movement action intended to avoid a committed threat.
- **Staggered:** A hit or collision temporarily disrupts control.
- **Injured:** One or more injury effects modify movement or action capability.
- **Downed:** The player is on the ground and must recover or face a high-risk state.
- **Dead:** The character is permanently dead according to the approved game rules.

State transitions must define entry conditions, interruption rules, animation ownership, input buffering, action commitment and recovery. Do not add a separate stamina pool; use the approved Fatigue/Health rules only where a meaningful effect is required. Death and any generational succession behavior remain governed by the approved legacy design, not redefined here.

### 4.1 Input priority

The input model should prioritize immediate survival and avoid ambiguous simultaneous commands. A proposed priority order is:

1. Emergency evade or movement out of immediate danger, when legally available.
2. Confirmed attack or defensive action.
3. Aim / target selection.
4. Contextual interaction.
5. Non-urgent inventory or equipment actions.

This priority is a starting point for control testing, not a final binding input map. Exact bindings must be configurable for keyboard/mouse and controller.

### 4.2 Action commitment

Attacks should have a clear commitment window. The player may be able to cancel early anticipation in selected cases, but should not freely cancel every active strike or recovery. This preserves weight and makes timing meaningful without making controls feel unresponsive.

## 5. Camera, Targeting, and Hit Resolution

### 5.1 Camera-aware combat

Combat must work from the approved elevated oblique camera. The player should be able to understand facing, reach, nearby threats, and escape routes without needing a first-person view.

- Camera rotation must not change the world-space meaning of an already committed attack.
- Player facing should respond predictably to movement, aim direction, and target selection.
- Interior occlusion handling must preserve visibility of the player and imminent threats.
- Camera collision and zoom must not create sudden target-selection jumps.
- A nearby threat hidden by a wall should be signaled through credible audio or environmental cues, not omniscient markers.

### 5.2 Direct targeting

Direct targeting is the default. The player indicates a direction or target through movement, cursor, or controller aim input. Assistance may modestly stabilize selection toward a valid nearby threat, but must not override deliberate player intent.

Target selection should consider:
- Screen-space proximity to the intended aim direction.
- World-space distance and reach.
- Line of sight and obstruction.
- Target visibility and current threat relevance.
- Whether the target is already selected or locked.

Aim assistance must be tunable and should not make attacks connect through walls or across implausible angles.

### 5.3 Optional single-target lock

An optional lock-on may select one valid target. It should:
- Be explicitly activated and clearly indicated.
- Never silently jump between targets during a committed attack.
- Release when the target becomes invalid, too distant, or permanently occluded.
- Permit manual release at any time.
- Avoid forcing the camera into a first-person or over-the-shoulder mode.
- Keep surrounding threats visible enough for situational awareness.

### 5.4 Target health display

A target health indicator is displayed only while the player is actively aiming at or locking onto that target, consistent with the approved direction. Avoid persistent floating health bars over every zombie. Damage feedback outside targeting should use animation, posture, sound, movement impairment, and visible condition.

### 5.5 Hit resolution

Hit resolution should combine authored attack volumes or traces with target hurt regions and obstruction checks. It must be deterministic enough to reproduce defects and validate combat outcomes.

A valid hit requires:
- An active attack window.
- A valid target region intersecting the attack.
- A permitted distance and direction.
- No blocking geometry that should stop the attack.
- A target state that can receive the hit.

Avoid relying solely on visual animation overlap or purely screen-space selection. The final implementation technique is an engineering decision to be validated in Godot 4.8.

## 6. Melee Combat

Melee is quiet relative to firearms but places the player near danger. It is not inherently safe, silent, or universally effective.

### 6.1 Core actions

Proposed baseline actions:
- Quick strike: lower commitment and lower impact.
- Committed strike: slower, greater commitment, potentially higher impact or stagger.
- Push / shove: creates short space or interrupts an approach, with limited stopping power.
- Guard / brace: reduces or redirects some incoming pressure when supported by the equipment and timing.
- Evade / reposition: movement-based avoidance rather than a guaranteed invulnerability action.
- Contextual finishing action: optional, slow, and risky; never required for routine encounters.

The exact action set should be reduced if testing shows unnecessary complexity.

**Proposed initial melee action timing (single clear timing profile per action):**

| Action | Wind-up | Active hit window | Recovery |
|---|---:|---:|---:|
| Quick strike | 0.25–0.35 s | 0.12–0.18 s | 0.45–0.65 s |
| Committed strike | 0.55–0.75 s | 0.12–0.18 s | 0.85–1.10 s |
| Push / shove | 0.20–0.30 s | 0.12–0.18 s | 0.60–0.80 s |

One action may resolve at most one hit per target. A committed strike cannot be freely cancelled after its active window begins. These values are Proposed and should be adjusted only as a coherent action profile during later animation/balance review.

### 6.2 Reach, arc, and facing

Each melee weapon defines effective reach, attack arc, wind-up, active duration, recovery, and handling characteristics. The system should reward correct spacing and facing. Attacks must not automatically rotate the player through implausible angles to hit a target behind them.

### 6.3 Stagger and interruption

A hit may interrupt or stagger a zombie based on impact, hit region, current movement, and remaining capability. Stagger is not a universal stun-lock mechanic. Repeated attacks should not guarantee permanent control of a target.

### 6.4 Grapple and close-contact danger

If a zombie reaches close-contact range, the player may face a brief struggle or escape action, depending on the approved animation and injury scope. This should communicate immediate danger and create a meaningful consequence for poor spacing. It must not become a repetitive button-mashing minigame.

### 6.5 Melee balance dimensions

Melee weapons are tuned by:
- Reach and effective attack arc.
- Wind-up and recovery duration.
- Action commitment and recovery burden; do not introduce a separate stamina pool.
- Impact and interruption potential.
- Durability loss per meaningful use.
- Handling burden and movement penalty.
- Noise generated by impact and environmental contact.
- Suitability for confined spaces and multiple threats.

No single melee weapon should dominate every dimension.

**Proposed damage bands by the five active weapon roles (aligned to GDD 19.3.1):**

| Weapon role | Proposed base damage | Intended distinction |
|---|---:|---|
| Improvised melee | 15–20 | Early access; low reliability and shorter useful life |
| Utility melee | 20–25 | Balanced tool/weapon trade-off; work and combat share one condition record |
| Purpose-built melee | 30–40 | Highest melee impact; greater commitment/noise/carry burden |
| Compact firearm | 25–35 | Lower impact/reach; lighter and easier to handle |
| Long firearm | 35–45 | Higher impact/reach; heavier, louder and slower to aim |

- Apply GDD hit-region multipliers after base damage: head 2.0×, torso 1.0×, limbs 0.6×. These are proposed anchors, not a final damage formula.
- Weapon condition uses the shared item profile: Damaged applies the 15% primary-effectiveness reduction; Unusable cannot be used. Do not add a second condition multiplier in Combat.
- The damage calculation order and localized protection rules are defined in Sections 9.4 and 11.2; final per-item values and balance tuning remain open for controlled review.

## 7. Firearms

Firearms provide reach and strong immediate threat response but create noise, consume scarce ammunition, require handling discipline, and may attract additional danger.

### 7.1 Core handling

The firearm model should represent:
- Ready and lowered states.
- Aiming and firing.
- Reloading and ammunition management.
- Recoil and recovery.
- Four discrete weapon condition bands and deterministic use-count wear, as defined in ITEM_RESOURCE_CONTENT_CATALOG.md Section 8.2; no random jam simulation. A diagnosed blocking fault is an explicit separate state.
- Movement penalties while aiming or handling larger weapons.

**Proposed movement baseline for the compact weapon roster:**
- Aiming with the compact firearm reduces player movement speed by 10% while the aiming state is active.
- Aiming with the long firearm reduces player movement speed by 15% while the aiming state is active.
- A lowered firearm adds no passive movement penalty; its physical weight is already counted by Inventory. Melee weapons add no continuous movement penalty while readied; attack commitment and recovery provide their handling cost.
- These aim modifiers affect movement only while aiming, do not alter Fatigue, and combine multiplicatively with the Inventory encumbrance modifier rather than being added as a second independent flat penalty. They remain Proposed pending final balance review.

Avoid realistic complexity that adds busywork without a meaningful decision.

### 7.1.1 Weapon condition integration

- Combat reads the single per-instance condition record owned by Inventory; it does not store a second weapon durability value.
- Melee wear thresholds are role-based: improvised 8 valid impacts per band, utility melee 12, purpose-built melee 20. Count actual contact events, not swings or animation frames.
- Firearms advance one condition band per 150 rounds fired. Reloading does not cause wear.
- Serviceable and Worn weapons retain their normal authored performance; Worn is a maintenance warning. Damaged weapons apply the 15% primary-effectiveness reduction from the shared item profile. Unusable weapons cannot be used.
- Condition does not create random firearm jams. A specific blocking fault must have a causal event/diagnosis and be represented as an explicit fault flag.
- RCP_WEAPON_MAINT_01 restores one condition band through the crafting transaction model. It never creates ammunition or a new weapon.

### 7.2 Accuracy

Accuracy should be affected by a readable set of factors:
- Weapon characteristics and condition.
- Player stance and movement.
- Aiming time.
- Injury and relevant skill, if skill progression is implemented.
- Range and target movement.
- Environmental visibility and obstruction.

Random spread should not overwhelm player intent. The player should be able to understand why a shot was inaccurate. Do not use hidden random penalties as the primary difficulty source.

### 7.3 Ammunition and reloads

Ammunition is a finite resource. Reloading creates a tactical vulnerability window and must be interruptible only under explicitly defined rules. Reload behavior should respect magazine or capacity models appropriate to each weapon without requiring excessive inventory micro-management.

Ammo types and weapon compatibility must be data-driven. The game should not create many near-identical ammunition variants unless they produce clear tactical or economic value.

### 7.4 Sound propagation

Gunshots are loud events. Their sound should influence zombie perception according to distance, occlusion, environment, and event intensity. The system should avoid a simplistic rule in which every gunshot instantly alerts every zombie in the entire world.

The sound event should create a credible local and regional response, using the world simulation's appropriate fidelity tier. Exact propagation and simulation radii are technical/balance parameters requiring profiling.

### 7.5 Firearm role

Firearms should be valuable emergency tools and deliberate tactical choices, not an unlimited default solution. Their effectiveness must be balanced against ammunition availability, noise consequences, handling, and the risk of drawing more threats.

## 8. Weapon Families and Equipment Taxonomy

The following is a proposed content taxonomy, not a locked list of individual weapons.

### 8.1 Improvised melee

Examples may include household tools and objects repurposed for defense. They are accessible early but may have poor durability, handling, or reach. Their identity should emerge from believable materials and use, not exaggerated damage.

### 8.2 Utility melee

Tools designed primarily for work may also serve as weapons. Their dual-purpose role creates a meaningful choice between keeping them available for crafting/repair and risking wear in combat.

### 8.3 Purpose-built melee

Purpose-built weapons may offer more consistent handling, durability, or reach, but should remain grounded in the setting and resource economy.

### 8.4 Firearms

The baseline contains two firearm roles only: compact firearm and long firearm. No third firearm family is part of the current full-game proposal. The small catalog supports distinct handling, animation, sound, balancing and ammunition rules.

### 8.5 Defensive equipment

Protective clothing, helmets, gloves, and other equipment may reduce selected injury risks or damage severity. Protection must have trade-offs such as weight, heat burden, noise, mobility, condition, or resource cost where appropriate.

### 8.6 Weapon data contract

Each weapon definition should provide, at minimum:
- Stable content ID and version.
- Weapon family and use category.
- Supported actions and animation set.
- Reach or effective range.
- Handling and recovery parameters.
- Damage profile by hit region or damage channel.
- Noise profile.
- Durability and maintenance rules.
- Weight and inventory burden.
- Compatibility tags for ammunition, attachments, or workstations where applicable.
- UI name, description, icons, localization keys, and audio references.

Content identity and save compatibility must follow the project's versioned catalog and persistence rules. Renaming or removing a content ID must not silently invalidate saved equipment.

### 8.6.1 Bounded weapon and ammunition roster — PROPOSED

The full-game baseline is deliberately small: **three melee roles, two firearm roles and two compatible ammunition families**. These are functional archetypes, not specific real-world makes/models.

| Archetype/profile ID | Catalog item_id | Role | Design boundary |
|---|---|---|---|
| WPN_MELEE_IMPROVISED | item.weapon.melee.improvised | Improvised melee | Early access, variable condition and limited reliability; useful but not dominant. |
| WPN_MELEE_UTILITY | item.weapon.melee.utility | Dual-purpose tool/melee | Work and combat wear affect one shared physical item; using it as a weapon risks tool availability. |
| WPN_MELEE_PURPOSE | item.weapon.melee.purpose | Purpose-built melee | More consistent handling/durability, but still carries reach, recovery, noise and close-contact risk. |
| WPN_FIREARM_COMPACT | item.weapon.firearm.compact | Compact firearm | Limited role and capacity; ammunition scarcity and noise keep it situational. |
| WPN_FIREARM_LONG | item.weapon.firearm.long | Long firearm | Greater effective reach with handling, carry and noise trade-offs. |
| AMMO_COMPACT | item.ammo.compact | Compact-firearm ammunition family | Exact compatibility declared by weapon definition; no assumed universal fit. |
| AMMO_LONG | item.ammo.long | Long-firearm ammunition family | Exact compatibility declared by weapon definition; no assumed universal fit. |

**Baseline ammunition compatibility:**

| Weapon archetype | Accepted ammunition | Incompatible ammunition |
|---|---|---|
| WPN_FIREARM_COMPACT | AMMO_COMPACT only | AMMO_LONG |
| WPN_FIREARM_LONG | AMMO_LONG only | AMMO_COMPACT |

No cross-loading or universal ammunition compatibility is implied. Any future compatibility change requires an explicit versioned weapon-definition update.

**Identity boundary:** the WPN_* and AMMO_* values above are combat/equipment profile IDs, not physical inventory identities. ITEM_RESOURCE_CONTENT_CATALOG.md §6.14 maps each physical item_id to its owning profile ID. Inventory persists the catalog item_id and item-instance state; Combat resolves weapon behavior and ammunition compatibility through the profile mapping. No duplicate physical weapon or ammunition item identity is created.

- Defensive protection is equipment, not a weapon family; the item catalog owns its shared inventory identity.
- No weapon model, caliber, attachment tree or cosmetic variant becomes a separate gameplay definition unless it changes a meaningful compatibility or handling rule.
- The three melee roles and two firearm roles do not imply equal availability or that firearms are the preferred response.
- Stealth, evasion, rerouting and disengagement remain valid encounter solutions.


## 9. Damage Model

### 9.1 Design approach

Damage should be understandable and consequential, but the player should not need to inspect a medical spreadsheet after every encounter. Use a limited number of damage channels and injury outcomes that create distinct gameplay consequences.

Proposed damage channels:
- **Impact:** blunt force, falls, and collisions.
- **Cut / puncture:** sharp or penetrating physical injury.
- **Projectile:** firearm projectile impact, resolved through the appropriate physical damage profile.
- **Bite:** a close-contact injury event that may trigger the separately approved bite-only infection rules.
- **Environmental:** fire, extreme temperature, or other world hazards; governed by the relevant survival systems.

The damage channel is an implementation classification, not necessarily a separate visible health bar.

### 9.2 Health and injury are related but distinct

Health represents overall survivability. Injuries represent specific consequences that may persist and modify capability. A character can have reduced health without a persistent injury, or a persistent injury whose effects remain after immediate health recovery.

Avoid duplicating the same penalty in both systems. A single event should not arbitrarily reduce health, apply multiple overlapping injuries, and impose unrelated hidden debuffs.

### 9.3 Hit regions

A limited set of regions may be used where it adds clear value:
- Head.
- Torso.
- Arms.
- Legs.

Region-specific effects should be restrained and readable. Do not implement a complex anatomical model unless a prototype demonstrates clear gameplay value and acceptable performance.

### 9.4 Damage calculation

A proposed conceptual pipeline:

1. Validate attack and hit.
2. Resolve hit region and damage channel.
3. Apply obstruction, armor, and relevant resistance.
4. Calculate immediate health impact.
5. Evaluate whether an injury threshold or special event is triggered.
6. Apply stagger, interruption, or movement effects where justified.
7. Emit combat feedback and an auditable event.
8. Persist the resulting state according to save rules.

The proposed calculation order is defined below. Survival/Health owns injury classification using the Proposed post-mitigation event-damage thresholds in PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md §8.3.1: 0–14 HP no persistent injury by default, 15–24 Minor, 25–39 Serious, and 40+ Critical, with only explicitly authored catastrophic-event overrides. Combat emits one uniquely identified resolved event containing hit region, damage channel and final damage; Health classifies and persists the injury once. Do not classify from remaining Health or maintain a second Combat injury ledger. Final per-item numerical tuning and resistance values beyond the proposed localized protection profiles remain open for prototype testing. Avoid opaque stacks of multipliers that are difficult to tune or explain.

**Proposed damage calculation order and condition ownership:**
1. Start from the role's base damage band.
2. Apply the hit-region multiplier (head 2.0×, torso 1.0×, limbs 0.6×).
3. For a Damaged melee weapon only, apply its 0.85 damage multiplier. Worn has no performance penalty; Unusable cannot attack.
4. Apply the single strongest valid protection profile for the struck region/channel (15% for the matching head/body protection; 50% of that value when the gear is Damaged; none when Unusable).
5. Apply the resulting damage once to Health, then evaluate injury thresholds from that same resolved event.
- Firearm condition does not reduce projectile damage: its Damaged-state 15% penalty applies to accuracy/handling effectiveness as defined by the Item Catalog.
- Bite damage is a separate fixed 15 HP total event and does not pass through ordinary weapon or armor multipliers. Armor never cancels its infection increment.
- This is a transparent proposed pipeline; exact injury thresholds and final per-item values remain open.

## 10. Injury, Recovery, and Medical Consequences

### 10.1 Proposed injury classes

Use the Survival/Medical system's three approved injury severities; Combat must not introduce a parallel four-tier scale:
- **Minor:** no performance penalty; base treatment time 4 hours.
- **Serious:** 10% reduction to the relevant performance capability; base treatment time 12 hours.
- **Critical:** 20% reduction to the relevant performance capability; base treatment time 24 hours, with a rescue opportunity rather than an identical immediate-death timer.
- **Physical bite wound:** separate 6-hour treatment path requiring a doctor and shelter treatment location; this does not resolve Zombie Infection.

Combat owns the encounter cause and hit feedback. Survival/Medical owns injury severity, Health consequences, treatment eligibility and timing. These categories are not a separate medical simulation.

### 10.2 Functional consequences

Injury effects should map to a small set of understandable capabilities:
- Movement speed or acceleration.
- Relevant Fatigue/Health effects only where supported by Survival; no stamina capacity or regeneration stat.
- Aim stability or weapon handling.
- Action duration or interruption resistance.
- Ability to climb, evade, or carry, where relevant.

Do not apply every possible penalty to every injury. Each injury should have a clear cause, severity, expected duration, treatment path, and player-facing feedback.

### 10.3 Bleeding and wound care

Bleeding may be used for selected injuries when it creates a meaningful time-sensitive decision. If included:
- Severity and urgency must be legible.
- Basic stabilization should be understandable.
- Treatment should consume appropriate supplies and/or time.
- Repeated hidden damage ticks should not overwhelm the player.
- Wound state must persist consistently through save/load.

The final decision to include specific bleeding subtypes and numerical rates requires prototype evidence.

### 10.4 Recovery

Recovery may involve first aid, treatment facilities, rest, and time. The design should distinguish immediate stabilization from full recovery. Rest should not automatically erase serious injuries. Medical progression and treatment availability should create meaningful value without making the player perform repetitive chores.

### 10.5 Bite and infection boundary

A bite is both a physical injury event and the only approved source of zombie infection. Combat implementation must emit a validated bite event only when an actual bite contact condition is satisfied.

- A scratch, ordinary impact, blood contact, or proximity must not independently cause zombie infection.
- Infection timing and treatment must follow the approved GDD rules exactly.
- Do not add fever, weakness, or other pre-infection warning stages that contradict the approved design.
- Bite damage and infection state must be separately represented so that treating the wound does not silently cure infection.
- The special drug and its availability must follow the relevant approved design; this document does not redefine distribution or treatment.

### 10.5.1 Bite damage and infection event single-resolution rule

- A validated non-bite ordinary zombie attack applies the GDD ordinary-attack baseline of 10 HP.
- A validated bite applies **15 HP total**, replacing the ordinary 10 HP attack value; it is not 10 + 15.
- The same validated bite event increments the unresolved infection-case bite count exactly once. Physical bite damage and infection state are separate effects owned by Health and Survival/Medical respectively.
- A single contact event must not emit duplicate bite increments because of animation overlap, retries, save/load or multiple collision callbacks.
- Treating the physical bite wound (6 hours) does not resolve the infection case. Infection treatment follows the separate Suspicious/Active/Critical timing rules.


## 11. Defense, Armor, and Avoidance

### 11.1 Defense hierarchy

The preferred defensive order is not a mandatory player script, but a design hierarchy:
1. Avoid detection.
2. Maintain distance and a clear exit.
3. Use cover, doors, barriers, and terrain.
4. Evade or interrupt a committed attack.
5. Use protective equipment to reduce consequences.
6. Fight when necessary or deliberately chosen.

### 11.2 Armor and protective clothing

Protection should be localized or category-based only to the extent that it improves clarity. It may reduce selected non-bite damage, but must not create invulnerability. The baseline provides no bite-prevention or infection-prevention value. Protection condition and fit can matter, but maintenance complexity must remain proportionate.

**Proposed baseline protection values:**
- Protective headgear reduces damage to the head from impact/cut/projectile channels by **15%**.
- Body protective gear reduces damage to the torso from impact/cut/projectile channels by **15%**.
- No other clothing item provides a generic armor value. No protection profile guarantees prevention of a bite or cancels the infection event; a validated bite still applies the separate 15 HP total and one infection-count increment.
- Apply the relevant protection once before Health loss and injury-threshold evaluation. Do not stack multiple pieces over the same hit region; use the strongest single valid protection profile.
- Worn gear retains full authored protection; Damaged gear provides 50% of its protection value; Unusable gear provides none, following the shared Item Catalog condition model.
- These percentages are Proposed. Exact resistance tuning remains open for final review.

### 11.3 Blocking and pushing

Blocking is equipment- and state-dependent. It should reduce or redirect a defined threat, not negate all incoming damage. Pushing can create space but should not reliably defeat multiple enemies or work as an unlimited crowd-control action.

### 11.4 Environment as defense

Doors, windows, narrow passages, fences, furniture, and elevation changes can shape encounters. Their collision, breakage, and traversal rules must remain consistent. The approved partial, purposeful destruction model applies; this document does not authorize universal structural destruction.

## 12. Stealth and Escape Integration

Stealth is a first-class encounter solution. It must remain useful after the player acquires better weapons.

### 12.1 Detection inputs

Zombie detection may consider:
- Visual exposure and line of sight.
- Movement and player posture.
- Sound intensity, duration, and source.
- Distance and environmental occlusion.
- Relevant environmental conditions where justified.

Detection should be based on perception, not omniscient knowledge of the player's location.

### 12.2 Last-known-location behavior

When a zombie loses direct perception, it should investigate the last credible observed or heard location. Search behavior should have limits and uncertainty. It must not track the player perfectly through walls or continue pursuit without evidence.

### 12.3 Distraction and sound

Player actions can create deliberate or incidental sound. Distractions may redirect attention but should not function as guaranteed remote control. Zombies should react according to source credibility, distance, and competing stimuli.

### 12.4 Escape

Escape success depends on distance, route geometry, current Fatigue/injury state, obstacles, and whether the player breaks perception. The system should avoid invisible rubber-banding or arbitrary pursuit boosts. The player should be able to exploit doors, corners, buildings, and terrain where the world supports it.

### 12.5 Stealth feedback

Use layered cues: animation, audio, contextual UI, and environmental response. Avoid an omniscient detection meter that reveals every zombie's internal state. Any explicit indicator should communicate only information the player could reasonably infer.

## 13. Zombie Combat Behavior

### 13.1 Core identity

The primary zombie archetype remains classic, instinctive, and grounded. Differences may arise from condition, clothing, damage, environment, and behavior within the approved identity. Do not introduce supernatural senses, tactical intelligence, special powers, or fantasy mutations through this document.

### 13.2 Perception and pursuit

Zombies should:
- Detect through sight and sound according to their perception model.
- Move toward a credible last-known location after losing direct contact.
- Respect physical obstructions and navigation constraints.
- React to doors, barriers, narrow routes, and environmental changes.
- Stop or redirect pursuit when evidence is lost, according to a tunable search policy.
- Avoid perfect knowledge of player state or position.

### 13.3 Attack behavior

Zombie attacks need readable approach, wind-up, contact, and recovery. Attack range and contact checks must match animation and movement. Multiple zombies should coordinate only through simple local crowd behavior, not human-like tactical planning.

### 13.4 Damage response

A zombie may exhibit:
- Localized hit reaction.
- Temporary interruption or stagger.
- Reduced mobility after relevant leg damage.
- Reduced ability to use an affected limb where supported.
- Limited dismemberment in explicitly supported cases.
- Falling and subsequent recovery when its remaining capability allows.

Visual damage must match functional state. Cosmetic damage should not imply a gameplay effect that does not exist.

### 13.5 Incapacitation and death

The distinction between staggered, fallen, crawling/limited movement (if supported), incapacitated, and permanently neutralized must be consistent. Avoid ambiguous states where a supposedly dead zombie can unexpectedly resume attack without a clear rule or cue.

### 13.6 Crowd pressure

Crowd difficulty should emerge from numbers, sound, space, approach angles, and player decisions. Avoid arbitrary damage multipliers or teleporting enemies. Performance constraints require bounded local active agents and simplified distant representation.

## 14. Encounter Difficulty and Balance

### 14.1 Difficulty sources

Difficulty should come from:
- Threat count and composition within the approved zombie identity.
- Visibility, lighting, weather, and sound.
- Terrain and escape route availability.
- Player preparation, injury, equipment, and resources.
- Encounter surprise and competing objectives.
- Consequences of noise and time spent.

Difficulty should not primarily come from inflated enemy health or unavoidable damage.

### 14.2 Balance objectives

- A prepared player has an advantage, not a guarantee.
- A poorly prepared player can still make a smart escape.
- Firearms are powerful but costly and noisy.
- Melee is quieter but exposes the player to close danger.
- Stealth rewards awareness and patience without requiring perfect execution.
- Protective equipment reduces risk without eliminating it.
- Injuries matter but should not create a cascading failure from one minor mistake.

### 14.3 Tuning methodology

Tune combat through repeatable scenarios and telemetry:
- Time to detect and time to contact.
- Hit and miss rates by action and weapon.
- Damage received per encounter.
- Ammunition expenditure and any fatigue-related effect already defined by the Survival system.
- Weapon durability loss.
- Escape success and failure causes.
- Injury frequency and recovery burden.
- Additional threats attracted by sound.
- Player comprehension and perceived fairness.

Do not treat the numerical damage, health, attack timing, accuracy, or spawn values recorded in this document as final locked balance. Where a value is listed as a Proposed baseline or explicitly referenced from the GDD, it remains a reviewable starting point until controlled playtesting and performance validation; no value becomes Canon through this document.

## 15. Skills and Progression Integration

If combat-related skills exist in the broader progression design, they should improve consistency, efficiency, or options rather than unlock superhero capabilities.

Potential dimensions:
- Familiarity with a weapon family.
- Reduced handling inefficiency.
- More reliable recovery or reload execution.
- More efficient action timing or recovery for practiced actions, without a separate stamina resource.
- Improved injury management knowledge.

Progression must not make basic controls unusable at low skill. Player skill and equipment quality should both matter. Any explicitly required combat knowledge/competency must use Progression's evidence-based learning contract and shared task-readiness gates; skill and injury/fatigue remain separate inputs. The exact skill list, growth rates, and bonuses remain coordinated with the progression design document and are not approved by this document.

## 16. Audio, Animation, and Visual Feedback

### 16.1 Animation requirements

Combat animation must communicate:
- Facing and attack direction.
- Wind-up, active strike, and recovery.
- Hit reaction and stagger severity.
- Injury-related limitations.
- Weapon handling and reload state.
- Zombie balance, fall, recovery, and incapacitation.

Animation blending must not create false hit windows or allow attacks to connect after the visible action has ended.

### 16.2 Audio requirements

Distinct audio cues should support:
- Weapon handling and impacts.
- Melee contact against different broad material classes.
- Gunfire and reloads.
- Zombie vocalizations and movement.
- Player pain and exertion.
- Environmental obstruction and nearby threats.

Audio must communicate useful information without becoming noisy or repetitive. Spatial audio should help the player infer direction and distance within the limits of the platform and settings.

### 16.3 Visual feedback

Use restrained, readable feedback for hit confirmation, damage, injury, and target state. Avoid excessive screen shake, persistent red overlays, or effects that obscure threats. Accessibility settings should allow reduction of camera shake and intense visual effects.

## 17. UI and Player Information

Combat UI should expose actionable information and avoid turning the screen into a tactical dashboard.

Potential elements:
- Current equipped weapon and relevant ammunition.
- Contextual reload or weapon-condition feedback.
- Fatigue or injury feedback when it materially affects action availability.
- Injury state and urgent treatment information.
- Optional lock-on indicator.
- Target health only during active aim or lock, as approved.
- Clear interaction prompts for doors, barriers, or contextual escape actions.

The HUD should not display hidden zombie statistics, exact detection values, or omniscient threat locations by default. All critical information must remain legible at the target camera distance and supported resolutions.

## 18. Persistence, Events, and Save Integrity

Combat changes persistent world state and must integrate with the authoritative persistence architecture.

Persist where applicable:
- Player health and injury state.
- Bite event and infection state, independently.
- Equipped weapon identity, condition, and ammunition.
- Relevant carried ammunition and protective equipment.
- Zombie identity and meaningful damage/incapacitation state when the zombie remains part of the persistent world.
- Important destroyed or altered combat-relevant environmental objects.
- Consequential sound-driven world events only through the world simulation's event/persistence model.

### 18.1 Event model

Combat events should have stable identifiers or deterministic event context sufficient for debugging and preventing duplicate application. Examples include:
- AttackStarted
- AttackResolved
- DamageApplied
- InjuryApplied
- BiteContactConfirmed
- WeaponConditionChanged
- AmmunitionConsumed
- ZombieStateChanged
- CombatNoiseEmitted

These are proposed event names; implementation naming must follow the project's architecture conventions.

### 18.2 Save/load invariants

- A saved injury must not disappear or duplicate after loading.
- A bite must not trigger infection twice due to event replay.
- Ammunition must not be duplicated or consumed twice.
- A zombie's persistent damage state must not be contradicted by a stale visual or AI state.
- A weapon must retain its stable content identity and compatible version.
- Interrupted actions must resume in a safe, valid state rather than replaying an attack or reload unexpectedly.

### 18.3 Single-writer persistence and causal consequence boundary — PROPOSED

Combat is the authoritative resolver for attack intent, hit validation, contact cause and the unique causal combat event. It is not a second owner of the durable consequences. On a confirmed hit, Combat emits a uniquely identified, versioned consequence request; each receiving owner validates and commits only its own state exactly once:

- **Survival/Health** commits player/other applicable actor injury, health, physical bite wound and infection case state. Combat records the cause/event reference only; it does not maintain health, injury severity, treatment or infection timers.
- **Inventory** commits weapon condition and ammunition quantity/custody using the shared item-instance and condition records. Combat requests an expenditure/wear consequence and reads the authoritative result; it does not maintain duplicate weapon durability, magazine stock or carried ammunition ledgers.
- **Zombie/AI** commits persistent zombie damage/capability state and the corresponding high-level actor state. Combat supplies the validated damage cause and target reference; it does not own a parallel zombie health/capability ledger.
- **World/Building** commits persistent environmental structural damage/destruction and access-state changes. Combat supplies the impact/cause reference; it does not store an independent building-integrity or barrier-destruction record.
- **Audio** presents combat sounds. If a sound is a gameplay stimulus, the stimulus is emitted once through the declared source/AI event contract; playback, emitter recreation and mix changes cannot create a second stimulus.

Animation, VFX, hit markers and audio playback are presentation/feedback consumers. They may acknowledge a committed event but never independently apply damage, consume ammunition, change condition, create infection, destroy a barrier or replay a gameplay stimulus. Event replay uses the original event/transaction identity and must be idempotent at every consequence owner. A save taken between cause resolution and consequence commit must restore either a pending, uniquely replayable consequence or the fully committed outcome, never a partial duplicate.

This section clarifies ownership only; it does not authorize a save-schema expansion, alter combat balance, add new damage channels or change MVP 0.1 scope.

## 19. Performance and Technical Constraints

The game targets modest hardware and Godot 4.8 Stable with Compatibility Renderer and GDScript, according to the approved technology baseline. The target of approximately 40 FPS minimum and 50 FPS preferred on the reference hardware is a validation objective, not a guarantee.

Combat implementation should:
- Limit expensive active perception and decision updates to relevant nearby agents.
- Use simplified update rates and representations for distant threats.
- Avoid per-frame expensive global searches or unbounded physics queries.
- Reuse data-driven weapon and damage definitions.
- Keep hit detection deterministic and scoped.
- Avoid excessive ragdoll, debris, particles, and simultaneous high-cost effects.
- Profile worst-case local encounters, not only empty-scene performance.
- Preserve readable behavior when update frequency is reduced.

Any performance-driven simplification must preserve player-facing fairness and the approved zombie identity. Do not silently remove combat behavior essential to the product.

## 20. Accessibility and Controls

- Support keyboard/mouse and controller.
- Allow remapping of core combat actions.
- Provide adjustable aim assistance and optional lock-on behavior.
- Offer adjustable camera sensitivity and relevant camera comfort options.
- Permit reduction of camera shake and intense visual effects.
- Use clear icons and text that remain readable at different resolutions.
- Avoid relying on color alone to communicate injury, targeting, or threat state.
- Ensure critical combat cues have complementary audio/visual signals where practical.

## 21. Content Pipeline and Authoring

Weapon, damage, injury, and zombie combat content should be data-driven and validated.

Each authored definition should have:
- Stable ID and version.
- Explicit ownership and category.
- Required animation/audio references.
- Valid parameter ranges.
- Localization keys.
- Compatibility and migration policy where persistent.
- Automated validation for missing references and invalid combinations.

Content authors should not create a new zombie archetype or special ability merely to solve a balance issue. First evaluate perception, movement, condition, numbers, environment, and encounter composition within the approved identity.

## 22. QA and Validation Plan

### 22.1 Functional tests

- Player can enter, execute, and exit each supported combat state.
- Attack windows align with hit resolution.
- Obstruction prevents invalid hits.
- Direct targeting and optional lock-on remain predictable.
- Lock-on does not switch targets during a committed action.
- Melee reach and facing behave consistently.
- Firearm ammunition and reload behavior remain correct.
- Sound events reach only appropriate perception/simulation scopes.
- Zombie detection, investigation, pursuit, attack, and loss-of-contact behavior are coherent.
- Stealth and escape remain viable.
- Injury and recovery effects are applied and removed correctly.
- Bite-only infection boundaries are respected.

### 22.2 Regression and persistence tests

- Save/load during safe and interrupted combat states.
- Save/load with injured player and damaged equipment.
- Save/load after a confirmed bite.
- Save/load with a damaged or incapacitated persistent zombie.
- Repeated event processing does not duplicate damage, infection, ammunition consumption, or durability loss.
- Content version changes do not silently corrupt equipment or combat state.

### 22.3 Balance tests

Build repeatable test encounters varying:
- One versus several zombies.
- Open space versus confined interiors.
- Daylight versus low visibility.
- Quiet melee versus firearm use.
- Healthy versus injured player.
- Fresh versus worn equipment.
- Prepared versus unprepared player.
- Multiple escape route qualities.

Record outcomes and player comprehension, not only win/loss. A combat system is not balanced merely because average damage numbers appear symmetrical.

### 22.4 Performance tests

Profile:
- One active zombie and a small encounter.
- Several simultaneous nearby zombies.
- Indoor encounters with occlusion and destructible objects.
- Weapon effects and audio under load.
- Repeated combat state changes and save operations.

Measure frame time, physics cost, script time, memory, and worst-case spikes on the actual reference hardware when a representative build exists.

## 23. MVP 0.1 Boundary

The approved MVP remains unchanged. Its combat implementation is deliberately narrow:

**Included in MVP 0.1**
- One zombie archetype.
- Basic zombie detection, pursuit, and attack.
- At least one basic player defense or combat method.
- A valid way to avoid detection and escape.
- Basic health, damage, death, and at least one simple injury feedback.
- Combat integrated into the small neighborhood survival loop.

**Not added to MVP by this document**
- Full weapon catalog or weapon-family progression.
- Deep firearm handling, multiple ammunition families, or advanced attachments.
- Full injury taxonomy, advanced medical treatment, or detailed body-region simulation.
- Advanced armor and protective equipment systems.
- Full zombie dismemberment and complex incapacitation variants.
- Large crowds, regional combat simulation, or advanced sound propagation.
- Combat skill trees, advanced finishers, or elaborate grapple systems.
- Broad combat content authoring and extensive balancing.

If an implementation detail is necessary to satisfy an already approved MVP acceptance criterion, it may be designed within that criterion. Any proposed scope expansion must be presented to the Product Owner before implementation.

## 24. Open Design and Validation Items

These are delegated design/validation tasks unless they would change an approved product decision:

1. Prototype and compare a minimal melee control set.
2. Determine post-MVP milestone sequencing for firearm introduction; the full-game baseline of three melee roles, two firearm roles and two ammunition families is defined in Section 8.6.1.
3. Validate camera-aware targeting and optional lock-on with keyboard/mouse and controller.
4. Validate the three-severity injury taxonomy and treatment outcomes against representative encounters; any additional subtype requires a demonstrated gameplay need.
5. Establish damage and attack timing through controlled playtests.
6. Determine appropriate sound propagation fidelity and performance budgets.
7. Validate zombie hit reactions, falls, recovery, and limited dismemberment feasibility.
8. Verify that combat remains readable and performant on the reference hardware.
9. Validate the shared weapon-condition and repair contract through cross-system integration tests; ownership and recipe mapping are already defined.
10. Coordinate skill effects with the progression design without making low-skill controls frustrating.

Any recommendation that changes the classic zombie identity, makes combat mandatory, changes the camera, alters bite-only infection, or expands MVP must be escalated for explicit Product Owner approval.

## 25. Final Design Principles

1. Awareness and choice precede force whenever the encounter permits.
2. Combat is dangerous, costly, and understandable—not arbitrary.
3. Melee, firearms, stealth, and escape have distinct strengths and trade-offs.
4. The camera and controls support precision without changing the approved camera identity.
5. Damage has meaningful consequences without excessive medical micro-management.
6. Zombie behavior remains instinctive, perceptual, and grounded.
7. Persistent consequences must survive save/load without duplication or contradiction.
8. Performance simplification must preserve essential fairness and identity.
9. New proposals remain Proposed until reviewed and approved.
10. MVP 0.1 remains exactly within its approved boundary.
