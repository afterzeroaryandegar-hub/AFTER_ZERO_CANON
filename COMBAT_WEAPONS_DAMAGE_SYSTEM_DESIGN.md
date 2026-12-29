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
4. **Execution:** Movement, timing, current Fatigue, weapon handling, terrain, and enemy state determine the result.
5. **Consequence:** Noise, injury, ammunition use, weapon condition, time, and changed local threat persist as appropriate.
6. **Recovery:** The player creates distance or reaches safety, assesses injuries, restores readiness, and decides whether to continue.

The interface must not force these stages into a rigid sequence. A surprise encounter may begin at any point, but the game should provide fair cues and readable reactions whenever practical.

### 3.2 Combat has a cost
**Fatigue boundary — Proposed integration rule:** Combat does not introduce a separate persistent or regenerating Stamina meter. The only long-duration exertion/energy state is the approved Fatigue need owned by Survival. Individual attacks, dodges and recovery windows use transient action commitment/cooldown timing, not a second resource pool. Sustained movement and demanding encounters may be affected by the current Fatigue band and relevant injury capability; any additional Fatigue drain must be explicitly authored and validated by Survival, never independently accumulated by Combat. The UI shows the existing Fatigue state only when it materially affects action availability.


Combat can cost health, time, ammunition, durability, supplies, and positional advantage; demanding actions also interact with the existing Fatigue state. It can attract additional zombies or expose the player to other hazards. These costs should be communicated through play and feedback, not hidden arbitrary penalties.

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

State transitions must define entry conditions, interruption rules, animation ownership, input buffering, action commitment/recovery rules, and Fatigue interaction. Death and any generational succession behavior remain governed by the approved legacy design, not redefined here.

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
- Short-term action effort and recovery demand.
- Impact and interruption potential.
- Durability loss per meaningful use.
- Handling burden and movement penalty.
- Noise generated by impact and environmental contact.
- Suitability for confined spaces and multiple threats.

No single melee weapon should dominate every dimension.

## 7. Firearms

Firearms provide reach and strong immediate threat response but create noise, consume scarce ammunition, require handling discipline, and may attract additional danger.

### 7.1 Core handling

The firearm model should represent:
- Ready and lowered states.
- Aiming and firing.
- Reloading and ammunition management.
- Recoil and recovery.
- Weapon condition and malfunction risk only if later justified by playtesting.
- Movement penalties while aiming or handling larger weapons.

Avoid realistic complexity that adds busywork without a meaningful decision.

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

Firearms may be grouped by operational role, such as compact sidearms, long guns, and other carefully selected categories. The final catalog should be small enough to support distinct handling, animation, sound, balancing, and ammunition rules.

### 8.4.1 Compact first-release weapon shortlist — Proposed

The recommended first-release roster is intentionally small. Each entry has one clear gameplay role; cosmetic variants and near-duplicate models do not need separate weapon definitions.

| Candidate | Role | Distinction / trade-off |
|---|---|---|
| Improvised club | Accessible blunt melee | Common and easy to replace; poor durability and modest control |
| Crowbar | Utility melee | Useful outside combat; slower handling and meaningful tool-wear trade-off |
| Hatchet | Compact edged/utility melee | Stronger focused impact and utility; shorter reach and limited durability |
| Kitchen knife | Emergency close-range melee | Fast and light, but very short reach and high close-contact risk |
| Compact handgun | Emergency ranged defense | Portable and manageable; limited stopping power relative to larger firearms |
| Pump shotgun | Close-range emergency firearm | High close-range impact; slow follow-up/reload and very loud |
| Semi-automatic carbine | Controlled mid-range firearm | Better reach and follow-up shots; ammunition is scarce and sound attracts threats |

**Ammunition scope:** use three broad compatibility families only—handgun cartridges, shotgun shells and carbine cartridges. Do not add caliber-by-caliber variants, attachments, weapon crafting trees or cosmetic weapon-stat variants to the first-release roster unless they create a distinct tested gameplay role.

This is a candidate content selection, not a final balance sheet. Exact damage, reach, action-recovery, reload, accuracy, durability and noise values remain prototype tuning parameters.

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

### 8.6.1 Stable content identity crosswalk — Proposed

The default seven-role shortlist maps to the shared Item Catalog as follows. These IDs are stable content references; localized names, meshes, sounds and balance values remain separate data.

| Weapon role | Item ID | Compatible ammunition |
|---|---|---|
| Improvised club | `item.weapon.melee.club.improvised` | None |
| Crowbar | `item.weapon.melee.crowbar` | None |
| Hatchet | `item.weapon.melee.hatchet` | None |
| Kitchen knife | `item.weapon.melee.knife.kitchen` | None |
| Compact handgun | `item.weapon.firearm.handgun.compact` | `item.ammo.handgun` |
| Pump shotgun | `item.weapon.firearm.shotgun.pump` | `item.ammo.shotgun.shell` |
| Semi-automatic carbine | `item.weapon.firearm.carbine.semi_auto` | `item.ammo.carbine` |

Compatibility is one-to-one for the initial roster. No cross-family ammunition conversion, caliber subtypes, crafting recipe or attachment slot is implied. A missing or deprecated item ID must fail content validation; the runtime must not silently substitute a different weapon or ammunition family.

### 8.7 Initial combat prototype data envelope — Proposed

The roster is bounded to seven roles. The following values define first-playtest starting envelopes only; they are not final damage balance, real-world weapon specifications or permission to expand the roster.

| Weapon role | Reach / effective range | Action cadence target | Action effort / ammunition rule | Durability test target |
|---|---|---|---|---|
| Improvised club | 1.3–1.6 m | 0.9–1.3 s committed swing cycle | moderate committed effort; no ammunition | 20–35 meaningful hits |
| Crowbar | 1.2–1.5 m | 1.0–1.4 s | longer recovery commitment; utility and combat share wear | 35–55 hits |
| Hatchet | 0.9–1.2 m | 0.9–1.3 s | moderate recovery commitment; stronger single-target role | 25–40 hits |
| Kitchen knife | 0.5–0.8 m | 0.55–0.85 s | shorter recovery commitment; very high close-contact exposure | 15–25 hits |
| Compact handgun | 8–20 m practical encounter range | semi-automatic; deliberate aim/recovery | handgun family; small carried reserve | condition-based misfire only at severe wear; no random jam |
| Pump shotgun | 5–15 m practical encounter range | deliberate pump/reload cycle | shotgun shell family; slow reload | condition-based failure only at severe wear |
| Semi-automatic carbine | 12–30 m practical encounter range | controlled semi-auto | carbine family; scarce reserve | condition-based failure only at severe wear |

**Shared prototype constraints**
- Melee hit validation must use animation-aligned active windows, not the entire animation duration. Initial wind-up/active/recovery timings are to be tuned per weapon while preserving readable commitment.
- Firearm accuracy is a cone/dispersion model affected by movement, aim time, injury and weapon condition. Do not use per-shot random accuracy penalties unrelated to a visible cause.
- Ammunition is stored as countable compatible units. Reloading reserves and consumes exact counts atomically; interruption returns unspent rounds to the same custody owner.
- Noise is a separate authored sound event with intensity/duration and propagation profile. Do not equate damage with noise.
- Durability loss occurs on valid use/impact events, never per rendered frame. Tool and combat condition for the crowbar/hatchet remain one shared state.
- Damage, attack windows, hit reactions, zombie health and perception thresholds remain prototype-tuned. The first test matrix must compare one zombie, a small group, open street and confined interior, and healthy/injured player states.
- The prototype passes its design gate only when the player can reliably read reach, commitment, hit confirmation, recovery, noise consequence and a viable escape option. Numeric symmetry is not an acceptance criterion.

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

The exact formula and numerical values remain open for prototype testing. Avoid opaque stacks of multipliers that are difficult to tune or explain.

## 10. Injury, Recovery, and Medical Consequences

### 10.1 Proposed injury classes

Use the authoritative three-level injury severity taxonomy from PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md:
- **Minor:** no performance-capability penalty; base treatment time 4 in-game hours.
- **Serious:** 10% reduction to the single relevant capability; base treatment time 12 in-game hours.
- **Critical:** 20% reduction to the single relevant capability; base treatment time 24 in-game hours. A critical injury must preserve a rescue opportunity and does not create an automatic universal death timer.

Combat may classify the injury cause, hit region and damage channel, but it must not introduce Moderate/Severe tiers or redefine severity, treatment time, or capability penalties. Health remains the shared survivability measure; injury severity does not create a second health pool.

### 10.2 Functional consequences

Injury effects should map to a small set of understandable capabilities:
- Movement speed or acceleration.
- Sustained exertion capability, represented only through the existing Fatigue and injury rules.
- Aim stability or weapon handling.
- Action duration or interruption resistance.
- Ability to climb, evade, or carry, where relevant.

Do not apply every possible penalty to every injury. Each injury should have a clear cause, severity, expected duration, treatment path, and player-facing feedback.

### 10.3 Bleeding and wound care

**Proposed initial baseline:** do not add a standalone Bleeding meter or universal per-second bleeding tick. A named wound may carry a bounded bleeding flag only when the wound type and visible cause justify a meaningful treatment decision. If a prototype retains such a case:
- Severity and urgency must be legible.
- Basic stabilization must be understandable and use the appropriate dressing/treatment transaction.
- Any health loss must be bounded, source-specific and owned by Survival/Health.
- The same wound cannot apply duplicate health, injury and bleeding penalties.
- Wound state and any committed treatment must persist consistently through save/load.

The first combat prototype should omit persistent bleeding unless a controlled playtest proves it adds a distinct decision without creating survival-stat micromanagement.

### 10.4 Recovery

Recovery may involve first aid, treatment facilities, rest, and time. The design should distinguish immediate stabilization from full recovery. Rest should not automatically erase serious injuries. Medical progression and treatment availability should create meaningful value without making the player perform repetitive chores.

### 10.5 Bite and infection boundary

A bite is both a physical injury event and the only approved source of zombie infection. Combat implementation must emit a validated bite event only when an actual bite contact condition is satisfied.

- A scratch, ordinary impact, blood contact, or proximity must not independently cause zombie infection.
- Infection timing and treatment must follow the approved GDD rules exactly.
- Do not add fever, weakness, or other pre-infection warning stages that contradict the approved design.
- Bite damage and infection state must be separately represented so that treating the wound does not silently cure infection.
- The special drug and its availability must follow the relevant approved design; this document does not redefine distribution or treatment.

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

Protection should be localized or category-based only to the extent that it improves clarity. It may reduce selected damage or bite risk, but must not create invulnerability. Protection condition and fit can matter, but maintenance complexity must remain proportionate.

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

Escape success depends on distance, route geometry, current Fatigue, injury, obstacles, and whether the player breaks perception. The system should avoid invisible rubber-banding or arbitrary pursuit boosts. The player should be able to exploit doors, corners, buildings, and terrain where the world supports it.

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
- Fatigue changes, action recovery and ammunition expenditure.
- Weapon durability loss.
- Escape success and failure causes.
- Injury frequency and recovery burden.
- Additional threats attracted by sound.
- Player comprehension and perceived fairness.

Do not lock numerical damage, health, attack timing, accuracy, or spawn values in this document. They require controlled playtesting and performance validation.

## 15. Skills and Progression Integration

If combat-related skills exist in the broader progression design, they should improve consistency, efficiency, or options rather than unlock superhero capabilities.

Potential dimensions:
- Familiarity with a weapon family.
- Reduced handling inefficiency.
- More reliable recovery or reload execution.
- More consistent action recovery for practiced actions, within the Fatigue model.
- Improved injury management knowledge.

Progression must not make basic controls unusable at low skill. Player skill and equipment quality should both matter. The exact skill list, growth rates, and bonuses remain coordinated with the progression design document and are not approved by this document.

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
- Fatigue feedback when it materially affects action availability.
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

The combat content direction is now bounded:
- The default full-game roster contains seven weapon roles: improvised club, crowbar, hatchet, kitchen knife, compact handgun, pump shotgun and semi-automatic carbine.
- Firearms are part of the first full-game content envelope, but melee control and readability should be proven before firearm breadth is implemented.
- Ammunition is limited to three compatibility families; no caliber catalog, attachments or player firearm/ammunition crafting.
- Existing GDD injury, infection and zombie identity rules remain authoritative.

Remaining validation work:
1. Prototype and compare a minimal melee control set.
2. Validate camera-aware targeting and optional lock-on with keyboard/mouse and controller.
3. Confirm the existing injury taxonomy and treatment outcomes have one authoritative owner.
4. Establish damage and attack timing through controlled playtests.
5. Determine appropriate sound propagation fidelity and performance budgets.
6. Validate zombie hit reactions, falls, recovery and limited dismemberment feasibility.
7. Verify that combat remains readable and performant on the reference hardware.
8. Coordinate weapon condition/repair and skill effects with their owning specifications.

These are prototype and integration gates. Escalate only if combat becomes mandatory, zombie identity or infection rules change, or MVP scope is expanded.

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
