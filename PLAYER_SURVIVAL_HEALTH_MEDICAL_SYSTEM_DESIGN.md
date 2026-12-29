# AFTER ZERO — Player Survival, Health & Medical System Design

- Document status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: Approved rules in `GDD.md`, `DECISIONS.md`, and `MVP.md` remain controlling.
- Scope: Full-game player survival, needs, exposure, general illness, physical injury, treatment, zombie infection, UI, persistence, balancing, and QA.
- MVP boundary: This document does **not** expand MVP 0.1.
- Design principle: Survival pressure should create meaningful preparation and trade-offs, not repetitive maintenance chores.

## 1. Purpose

This document translates the approved AFTER ZERO survival rules into a coherent system design. It defines how the player's needs, health, injury, illness, environmental exposure, treatment, and zombie infection relate to one another.

The player is an ordinary survivor. Survival should feel credible and consequential, but the game must not become a spreadsheet of constantly decaying meters. Each system should create understandable decisions, support exploration and community play, and remain manageable during long sessions.

This document distinguishes:
- **Approved baseline:** rules and numerical values already stated in the approved GDD.
- **Proposed implementation guidance:** state models, event contracts, UI behavior, validation rules, and balancing methods that help implement the baseline.
- **Open validation:** values or behaviors that require prototype evidence and must not be treated as final merely because they appear here.

## 2. Design Goals and Non-Goals

### 2.1 Goals

1. Hunger, thirst, fatigue, exposure, illness, injury, and infection must have distinct causes and consequences.
2. Health is the central measure of immediate survivability and the common destination for damaging effects.
3. The player should understand what is wrong, why it happened, how urgent it is, and what practical options are available.
4. Recovery should reward preparation, shelter, supplies, medical facilities, and time without forcing passive waiting.
5. General illness and zombie infection must remain separate systems.
6. Zombie infection must remain bite-only, with its approved Active and Critical timing and treatment constraints.
7. Critical injury must create a rescue opportunity rather than an arbitrary universal instant-death countdown.
8. UI should prioritize actionable warnings and consolidated treatment information, not permanent meter clutter.
9. All consequential states must persist reliably through save/load.
10. The system must remain performant on the approved modest-hardware target.

### 2.2 Non-goals

- A detailed medical simulator or anatomical wound-management game.
- A separate stamina need that duplicates the approved fatigue model.
- Constant micromanagement of meals, hydration, temperature, or medication at tiny intervals.
- Random zombie infection from scratches, proximity, blood contact, or ordinary environmental exposure.
- Fever or weakness as a pre-infection warning phase.
- A universal passive health-regeneration rule not present in the approved design.
- Expanding MVP 0.1 beyond its approved survival and injury requirements.

## 3. Approved Baseline — Reference Rules

The following values and rules are taken from the approved GDD and are reproduced here as the controlling baseline. They must not be silently changed by implementation.

### 3.1 Hunger

- Range: 0–100.
- Depletion: 1 unit per in-game hour.
- Basic food: +35.
- At zero: Health damage of 1 per hour.
- Thresholds:
  - 60–100: Normal.
  - 40–59: Warning.
  - 20–39: 10% performance reduction.
  - 1–19: 20% performance reduction.
  - 0: Health damage.

### 3.2 Thirst

- Range: 0–100.
- Depletion: 2 units per in-game hour.
- Safe water: +40.
- Contaminated water is managed separately and can cause General Illness.
- At zero: Health damage of 2 per hour.
- Performance thresholds match Hunger.

### 3.3 Fatigue

- 100 means rested; 0 means exhausted.
- Continuous wakefulness depletes the value to zero over 24 hours.
- Two hours of rest restore +20.
- Eight hours of safe sleep restore the value fully.
- Sleep is not permitted in an unsafe environment; a threat can interrupt sleep.
- Thresholds:
  - 60–100: Normal.
  - 30–59: Tired.
  - 10–29: Severe fatigue and reduced performance.
  - 0–9: Exhaustion.
- A separate, duplicative survival Stamina meter is not part of the approved design.

### 3.4 Temperature and Environmental Exposure

- Below 5°C: cold danger.
- 5–30°C: non-critical temperature range.
- Above 30°C: heatstroke danger.
- Exposure depends on clothing, shelter, shade, wind, rain, wetness, and heat/cold sources.
- Internal exposure index: 0–100.
  - 25: warning.
  - 50: 10% performance reduction.
  - 75: 1 Health damage per hour.
  - 90: 2 Health damage per hour.
- A permanent temperature/exposure HUD bar is not required.

### 3.5 General Illness

- General Illness is independent of Zombie Infection.
- Contaminated water is an initial exposure source.
- Severity durations:
  - Mild: 12 hours.
  - Serious: 24 hours.
  - Critical: 48 hours.
- Re-exposure can worsen an unresolved case.
- Safe water, rest, and general medicine support recovery.
- General medicine doubles recovery speed.
- General medicine does not treat Zombie Infection.

### 3.6 Health and Physical Injury

- Health range: 0–100; zero means death.
- Injury families: Wounds/Bites, Impact, and Burns.
- Severity: Minor, Serious, Critical.
- Minor: no performance penalty.
- Serious: 10% reduction to the relevant performance capability.
- Critical: 20% reduction to the relevant performance capability.
- Critical Injury must allow a rescue opportunity; there is no identical immediate-death timer for every critical case.
- Base treatment times:
  - Minor: 4 hours.
  - Serious: 12 hours.
  - Critical: 24 hours.
  - Physical bite wound: 6 hours.
- Physical bite wound treatment requires a doctor and a shelter treatment location.
- Ordinary injuries require a treatment location but do not necessarily require a doctor.
- Treatment continues in the background; the player does not need to remain at the treatment site.
- A new injury does not cancel an existing treatment. Eligible treatments may run concurrently.
- Upgrading the medical facility reduces treatment time only.
- Treating a physical bite wound is not the same as treating Zombie Infection.
- UI should show one treatment action, the number of active treatments, the nearest completion time, and consolidated notifications—not many simultaneous progress bars.

### 3.7 Zombie Infection

- Only a zombie bite causes Zombie Infection.
- Fever, general weakness, or random infection without a bite are not infection sources.
- Unresolved bite count:
  - 1: Suspicious.
  - 2–4: Active.
  - 5 or more: Critical.
- Bites are aggregated into one case. After the case is fully resolved, a new case starts from zero.
- Active stage: 24-hour deadline.
  - A shelter doctor requires 12 hours to treat and must finish before the deadline.
  - Alternatively, one dose of special medicine provides immediate treatment without a doctor or shelter.
- After 24 hours, the case enters Critical with a 48-hour window.
  - A doctor is no longer sufficient.
  - Only special medicine is effective.
- Expiry of the Critical deadline is irreversible and fatal.
- Active warnings: stage start, 6 hours remaining, 1 hour remaining.
- Critical warnings: stage start, 24 hours remaining, 6 hours remaining, 1 hour remaining.
- Each warning is shown only once.
- Special medicine is rare, but every valid World Seed must provide at least one genuine opportunity to find it. Distribution algorithm remains open.

## 4. System Architecture and Ownership

The survival system should be divided into clear authoritative domains while retaining a single authoritative Health state.

### 4.1 Domains

- **Needs:** Hunger, Thirst, and Fatigue.
- **Exposure:** Environmental temperature and accumulated exposure.
- **Health:** Current Health and death threshold.
- **Physical Injury:** Injury records, severity, functional effects, and treatment.
- **General Illness:** Non-zombie illness cases, severity, recovery, and treatment.
- **Zombie Infection:** Bite count, stage, deadline, warnings, and eligible treatments.
- **Treatment Coordinator:** Scheduling, concurrent treatment eligibility, completion, and facility modifiers.
- **Survival Presentation:** HUD, warnings, status summaries, and treatment interface.

Each domain owns its own state and rules. A presentation layer may summarize them but must not become an alternate authority.

### 4.2 Health as the common damage endpoint

Health is the central survivability measure. Hunger, thirst, exposure, combat damage, and other valid harmful effects may reduce Health according to their approved rules.

A domain must not independently invent a second health pool. Injury, illness, and infection can impose their own state and consequences, but Health remains the common fatality threshold where applicable.

### 4.3 Avoid duplicated penalties

If a condition already reduces a specific capability, the same condition must not apply the same penalty again through a second overlapping modifier. For example, an injury should not reduce movement twice because both its injury record and a generic health percentage apply an identical movement penalty.

Use explicit effect ownership and source identifiers so that overlapping causes can be reviewed and balanced.

## 5. Needs Simulation

### 5.1 Time basis

All rates in the approved baseline are measured in in-game hours. The simulation must use the authoritative world clock rather than real-time wall-clock timers.

Time acceleration, pause, save/load, and offline progression must follow the project's world-time and persistence architecture. A paused game must not continue to drain needs unless a separately approved game mode explicitly defines otherwise.

### 5.2 Hunger behavior

Hunger decreases at the approved rate. Food items apply their authored restoration values. Basic food restores +35, while other food values must be defined by the item catalog and balanced through testing.

The system should not require a meal at every small interval. The threshold bands create escalating consequences and give players time to plan supply runs.

At zero, the approved Health damage rate applies. The system must apply elapsed-time damage deterministically and avoid repeated damage when a save is restored or an update is replayed.

### 5.3 Thirst behavior

Thirst decreases at twice the approved Hunger rate. Safe water restores +40. Water contamination is an exposure event for General Illness and must not be represented as Zombie Infection.

The player should be able to identify whether a water source is known safe, treated, or contaminated based on available knowledge and item/world rules. Do not reveal hidden contamination with omniscient UI if the player has no means to know it.

At zero, the approved Health damage rate applies. The higher depletion and damage rates make water planning more urgent than food planning, consistent with the baseline.

### 5.4 Fatigue and rest

Fatigue is a survival need, not a separate combat stamina pool.

The approved baseline defines the overall outcomes but not every intermediate interpolation detail. A proposed implementation may use a predictable continuous depletion curve that reaches zero after 24 hours of continuous wakefulness, and a predictable recovery curve consistent with +20 per two hours of rest and full recovery after eight hours of safe sleep. The exact curve and rounding must be validated and must preserve those approved anchor values.

Rest and sleep must be distinct:
- Short rest provides the approved partial recovery.
- Safe sleep provides full recovery over the approved duration.
- Unsafe conditions prevent sleep from starting.
- Threats may interrupt sleep, and the player must receive a clear interruption cue.
- The system must not award full sleep recovery if the required safe sleep duration was not completed.

The player should not need to manually select a minute-by-minute sleep duration. Use practical time choices and clear expected outcomes.

### 5.5 Fatigue and action capability

Fatigue thresholds affect relevant performance as defined by the GDD and the validated capability map. Avoid applying fatigue penalties to every action indiscriminately. The system should prioritize effects players can perceive and understand, such as reduced sustained exertion or less reliable demanding actions, only where approved and tested.

Do not create an additional persistent Stamina need. Moment-to-moment action limits, if needed for combat responsiveness, must be transient action costs or cooldowns rather than a second survival meter that duplicates Fatigue.

## 6. Environmental Exposure and Temperature

### 6.1 Temperature bands

The approved temperature boundaries are strict:
- Below 5°C: cold danger.
- 5°C through 30°C: non-critical range.
- Above 30°C: heatstroke danger.

These boundaries describe environmental danger, not an instant condition switch. Exposure develops according to environmental conditions and the player's protection.

### 6.2 Exposure index

The internal exposure index ranges from 0 to 100. The approved thresholds are:
- 25: warning.
- 50: 10% performance reduction.
- 75: 1 Health damage per in-game hour.
- 90: 2 Health damage per in-game hour.

The index is an internal state and does not require a permanent HUD bar. It should be surfaced through contextual warnings, status inspection, and clear consequences.

### 6.3 Environmental inputs

Exposure calculation may consider:
- Ambient temperature.
- Clothing and protective equipment.
- Shelter quality and indoor/outdoor state.
- Shade and direct environmental exposure.
- Wind.
- Rain and wet clothing.
- Heat sources or cooling opportunities.
- Time spent in the conditions.

The exact weighting and update interval require environmental prototype testing. Avoid an opaque formula with many tiny modifiers that players cannot infer.

### 6.4 Mitigation and recovery

Players should be able to respond through meaningful world actions:
- Entering a suitable shelter.
- Changing or improving clothing.
- Seeking shade or avoiding direct exposure.
- Getting out of rain and drying wet clothing.
- Using appropriate heat or cooling sources.
- Planning travel around weather and time.

The system should not require constant manual temperature adjustments. Environmental preparation should be a strategic decision, not a repeated UI chore.

### 6.5 UI policy

Do not add a permanent exposure bar. Use a contextual warning when the player approaches or crosses the approved warning threshold, and explain the practical response. The player may inspect a more detailed status screen when desired.

## 7. General Illness

### 7.1 Separation from Zombie Infection

General Illness is a separate system. It must never share the zombie infection timer, stage, or special-medicine logic.

Contaminated water is an initial source. Additional sources may be proposed by future content design but must be explicitly authored and validated; do not add arbitrary disease sources through generic random rolls.

### 7.2 Severity and duration

The approved severity durations are:
- Mild: 12 hours.
- Serious: 24 hours.
- Critical: 48 hours.

These are baseline illness durations, not necessarily a guaranteed countdown to death. Specific effects and severity consequences require authored definitions and balancing. Do not invent a fatal outcome for every Critical General Illness.

### 7.3 Re-exposure

Re-exposure may worsen an unresolved case. The escalation rule must be deterministic and documented for each exposure type. It should not create unbounded severity stacking or repeatedly reset timers in a way that makes treatment impossible without clear warning.

### 7.4 Recovery inputs

Safe water, rest, and general medicine support recovery. General medicine doubles recovery speed according to the approved baseline.

The implementation must define whether recovery speed modifies remaining duration or a recovery progress value; choose one authoritative representation and use it consistently. If a player has multiple recovery inputs, avoid multiplying the same modifier repeatedly unless that stacking is explicitly approved.

### 7.5 Feedback

Illness feedback should communicate:
- That the player has an illness case.
- Its severity.
- Its expected remaining duration or recovery state.
- Which practical recovery options are currently available.
- Whether re-exposure has worsened the case.

Do not use zombie infection terminology, visual language, or warnings for General Illness.

## 8. Health and Physical Injury

### 8.1 Health

Health ranges from 0 to 100. Zero means death. All damage sources must route through a single authoritative Health service or equivalent state owner.

The system must define deterministic ordering when multiple damage events occur in the same simulation interval. Damage must not be applied twice because an event is retried, a scene reloads, or a save operation is interrupted.

No universal passive Health regeneration is approved by this document. Recovery must follow authored treatment and survival rules.

### 8.2 Injury families

The approved families are:
- Wounds/Bites.
- Impact.
- Burns.

The implementation may define a small set of specific injury records within those families. It should not create an exhaustive anatomy or medical taxonomy.

### 8.3 Severity and capability effects

Approved severity outcomes:
- Minor: no performance penalty.
- Serious: 10% reduction to the relevant performance capability.
- Critical: 20% reduction to the relevant performance capability.

The affected capability must be linked to the injury cause and body/function relevance. Avoid applying a generic 10% or 20% penalty to all player actions.

The exact injury-to-capability mapping is delegated design work and should be validated in combat and survival prototypes.

### 8.4 Critical injury and rescue opportunity

Critical Injury must allow a rescue opportunity. Do not implement one identical immediate-death timer for all Critical injuries.

A critical state should communicate urgency, functional limitation, and available stabilization or treatment options. The exact conditions that cause death must be tied to the authored injury and Health rules, not an arbitrary universal countdown.

### 8.5 Physical bite wounds

A bite creates a physical wound record and, if confirmed as an actual zombie bite under the infection rules, a separate Zombie Infection event. The wound and infection are independent state domains.

Physical bite wound treatment:
- Base duration: 6 hours.
- Requires a doctor and a treatment location at the shelter.
- Does not itself cure Zombie Infection.
- Must not be mistaken for the 12-hour doctor treatment of an Active infection case.

### 8.6 Treatment duration

Approved base treatment times:
- Minor: 4 hours.
- Serious: 12 hours.
- Critical: 24 hours.
- Physical bite wound: 6 hours.

Treatment durations are in-game time. Facility upgrades reduce treatment time only. They must not also increase cure strength, remove infection stages, grant unrelated medical bonuses, or change the approved special-medicine rules.

### 8.7 Treatment concurrency

A new injury does not cancel an existing treatment. Eligible treatments may progress concurrently. The system must avoid double-booking the same doctor, treatment station, or limited resource if the underlying treatment definition requires exclusive capacity.

The exact concurrency/capacity policy is a delegated implementation detail. It must preserve the approved rule that an injury does not automatically cancel a prior treatment.

## 9. Zombie Infection — Strict Independent State Machine

### 9.1 Bite validation

Only a confirmed zombie bite can create or increase Zombie Infection. The event must be emitted only after the combat system validates actual bite contact.

The following must never independently cause infection:
- Scratches.
- Ordinary impacts.
- Blood contact.
- Proximity to zombies.
- General illness.
- Contaminated water.
- Random chance without a confirmed bite.

### 9.2 Bite aggregation

Unresolved bites belong to one infection case:
- 1 unresolved bite: Suspicious.
- 2–4 unresolved bites: Active.
- 5 or more unresolved bites: Critical.

Bites are aggregated into the same case. After a case is fully resolved, a new case starts at zero. Do not silently clear unresolved bites or create separate independent timers for every bite.

### 9.3 Suspicious state

The approved baseline defines Suspicious as one unresolved bite. It does not define a separate fixed timer or treatment route for this state. Implementation must not invent a new pre-infection illness stage, fever, or weakness warning.

The player should receive the information required by the approved infection UI and case rules without adding contradictory symptoms.

### 9.4 Active state

Active begins when the unresolved bite count reaches the Active threshold.

- Deadline: 24 hours.
- Shelter doctor treatment: 12 hours.
- Doctor treatment must complete before the Active deadline.
- One dose of special medicine can treat immediately without a doctor or shelter.

Treatment must be scheduled against the authoritative world clock. The system must determine eligibility at the time treatment starts and must not allow a treatment that finishes after the deadline to be reported as successful.

### 9.5 Critical state

After the Active 24-hour deadline, the case enters Critical with a 48-hour window.

- A doctor is no longer sufficient.
- Only special medicine is effective.
- Expiry of the Critical deadline is irreversible and fatal.

The Critical state must remain distinct from Critical physical injury and Critical General Illness. Shared words such as “Critical” must not cause shared timers or treatment logic.

### 9.6 Special medicine

Special medicine is rare. Every valid World Seed must provide at least one genuine opportunity to find it. The distribution algorithm remains open and must be validated across generated or authored starting conditions.

Special medicine:
- Is the only effective treatment during Critical Zombie Infection.
- Provides immediate treatment under the approved rule.
- Can treat an Active case immediately.
- Does not become a general medicine item.
- Must not be consumed if the treatment transaction fails validation.

The item catalog and world-generation system must coordinate guaranteed opportunity without making the medicine trivially available or requiring a single mandatory route.

### 9.7 Warnings

Warnings are one-time events per infection case and stage:
- Active: stage start, 6 hours remaining, 1 hour remaining.
- Critical: stage start, 24 hours remaining, 6 hours remaining, 1 hour remaining.

Each warning must be emitted once even if the game is saved, loaded, paused, or the simulation processes a large time step. If a save occurs after a threshold but before presentation, the event state must ensure that the warning is neither lost nor duplicated.

### 9.8 Treatment and case resolution

A case is fully resolved only when the approved infection treatment succeeds. Physical wound treatment alone must not resolve infection. After full resolution, the next confirmed bite begins a new case with a fresh unresolved bite count.

## 10. Treatment Coordinator

### 10.1 Responsibilities

The Treatment Coordinator schedules and advances treatment jobs. It does not own the underlying Health, Injury, General Illness, or Infection truth.

A treatment job should include:
- Stable treatment ID.
- Target case ID.
- Treatment category.
- Required location and staff capability.
- Required item or resource, if any.
- Start time and expected completion time.
- Applicable facility modifier.
- Status and completion result.
- Idempotency/event identity for save/load safety.

### 10.2 Eligibility

Before starting treatment, validate:
- The target case exists and is unresolved.
- The treatment is valid for that case type and severity.
- Required location is available.
- Required doctor or staff capability is present.
- Required medicine or supplies are available.
- The relevant deadline has not passed.
- The player or facility can actually perform the action.

Do not consume resources before all required preconditions are validated or before the treatment transaction can be committed safely.

### 10.3 Background progression

Treatment continues in the background. The player can leave the treatment location and continue playing. Treatment progress follows the in-game world clock and must persist across save/load.

A new injury must not cancel an existing eligible treatment. Multiple treatments may progress concurrently where their staffing and station requirements allow.

### 10.4 Facility upgrades

The approved medical facility upgrade effect is limited: it reduces treatment time. It does not change:
- The severity of the injury.
- The type of treatment that is eligible.
- The Active/Critical infection deadlines.
- The special medicine requirement.
- The fact that Critical Zombie Infection cannot be treated by a doctor.

The exact reduction values are not specified in the approved GDD and must be tuned through progression and balance testing.

### 10.5 Treatment completion

At completion, revalidate the target case and treatment identity. Apply the result once. A treatment whose target was already resolved, replaced, or invalidated must not apply a second benefit.

If an infection deadline expires before a doctor treatment completes, the treatment must not retroactively cure the Critical case.

## 11. Player-Facing UX and Information

### 11.1 HUD principles

HUD is simple, essential, and action-oriented. The approved GDD calls for Health, Hunger, Thirst, and Fatigue to be shown as needed. Exposure does not require a permanent bar.

Do not show every internal variable continuously. The player should be able to inspect detailed status when desired.

### 11.2 Status screen

A status view may group information into:
- Immediate needs: Hunger, Thirst, Fatigue.
- Health: current Health and urgent injury summary.
- Exposure: current warning or condition.
- Illness: General Illness cases.
- Infection: Suspicious/Active/Critical case and deadlines when applicable.
- Treatment: active jobs and nearest completion.

The status view must clearly distinguish General Illness, physical bite wound, and Zombie Infection.

### 11.3 Warning priority

Warnings should be prioritized by urgency and actionable consequence. Proposed ordering:
1. Imminent fatal deadline or rapidly worsening critical state.
2. Immediate Health damage or critical injury danger.
3. Serious exposure or need depletion crossing a harmful threshold.
4. Treatment completion and meaningful recovery updates.
5. Non-urgent status changes.

This is a presentation priority, not a change to the underlying system timelines.

### 11.4 Consolidated treatment interface

The treatment interface follows the approved UX:
- One clear treatment action for the selected case.
- Count of active treatments.
- Nearest expected completion time.
- Consolidated notifications.
- No collection of simultaneous progress bars for every wound.

The player can inspect individual cases when necessary, but the default view should summarize.

### 11.5 Accessibility and clarity

- Use text and icons, not color alone.
- Provide readable labels and time units.
- Keep warnings distinct and non-ambiguous.
- Avoid unnecessary screen shake or persistent overlays.
- Support keyboard/mouse and controller navigation.
- Ensure localization, including Persian RTL, does not break timers, labels, or status layouts.

## 12. Persistence, Save/Load, and Time Integrity

All survival state must use the authoritative persistence architecture and world clock.

### 12.1 Persisted state

Persist as applicable:
- Hunger, Thirst, Fatigue.
- Exposure index and any required environmental accumulation state.
- Health.
- Physical injury records and severity.
- General Illness cases, severity, and recovery state.
- Zombie Infection case, unresolved bite count, stage, deadline, and warning flags.
- Treatment jobs, start/completion state, and resource commitments.
- Relevant environmental context needed to resume a treatment or exposure calculation consistently.

### 12.2 Invariants

- Needs must not drain twice after load.
- A single elapsed-time interval must not be processed twice.
- Health damage from zero Hunger or Thirst must not duplicate.
- Treatment progress must not be awarded twice.
- A completed treatment must not reapply after load.
- A physical bite wound treatment must not clear Zombie Infection.
- General medicine must not cure Zombie Infection.
- Doctor treatment must not cure a Critical infection.
- Special medicine must not be consumed twice or disappear on a failed transaction.
- Infection warnings must not duplicate or vanish across save/load.
- A resolved infection case must not retain unresolved bite count.
- A new injury must not cancel an existing treatment merely because a new case was created.

### 12.3 Large time steps and catch-up

If the world clock advances by a large interval, process all relevant thresholds and deadlines deterministically in chronological order. Do not skip a one-time warning or allow a treatment to complete after an expired deadline merely because the simulation updated infrequently.

The exact event ordering and catch-up algorithm must follow the project's authoritative time/event architecture.

## 13. Balance and Validation

### 13.1 Preserve approved values

The numeric values in Section 3 are the baseline. This document does not authorize changing them. Any proposal to alter depletion, restoration, damage, treatment time, illness duration, infection deadline, or warning threshold must be supported by test evidence and approved through the project's decision process.

### 13.2 Balance questions

Delegated validation should examine:
- Whether the Hunger and Thirst rates create understandable planning pressure.
- Whether the +35 food and +40 safe water values fit the authored item economy.
- Whether Fatigue's 24-hour depletion and rest recovery create meaningful but non-intrusive decisions.
- Whether exposure thresholds communicate danger early enough.
- Whether General Illness is recoverable without excessive downtime.
- Whether Minor/Serious/Critical injury effects are perceptible and fair.
- Whether the treatment times fit travel, shelter, and time-acceleration loops.
- Whether infection warnings provide urgency without becoming noisy.
- Whether special medicine opportunity is genuine across valid Seeds.
- Whether the player can understand the difference between physical bite wound and infection treatment.

### 13.3 Telemetry and test observations

Record:
- Time spent in each need threshold.
- Frequency and duration of zero Hunger/Thirst.
- Sleep interruptions and safe-sleep completion rates.
- Exposure warnings and Health damage incidents.
- General Illness incidence, severity, and recovery duration.
- Injury frequency by source and severity.
- Treatment start, completion, interruption, and failure causes.
- Infection cases by bite count and stage.
- Warning delivery and deadline outcomes.
- Player comprehension and perceived fairness.

Telemetry should be used for development and balancing, not as an excuse to add intrusive UI or unnecessary tracking in the offline game.

## 14. QA and Test Matrix

### 14.1 Needs tests

- Hunger decreases at the approved rate.
- Thirst decreases at the approved rate.
- Basic food restores +35.
- Safe water restores +40.
- Zero Hunger applies 1 Health damage per hour.
- Zero Thirst applies 2 Health damage per hour.
- Threshold boundaries apply the correct performance effects.
- Time pause and save/load do not cause unintended drain or duplicate damage.

### 14.2 Fatigue tests

- Continuous wakefulness reaches zero at the approved 24-hour point.
- Two hours of rest restore +20.
- Eight hours of safe sleep restore full Fatigue.
- Unsafe environment prevents sleep.
- Threat interruption stops sleep and communicates the interruption.
- No separate survival Stamina pool is introduced.

### 14.3 Exposure tests

- Temperature boundaries use below 5°C and above 30°C as approved.
- Clothing, shelter, shade, wind, rain, wetness, and heat/cold sources affect exposure.
- Exposure warnings occur at the approved index thresholds.
- Health damage rates apply at 75 and 90 as approved.
- No permanent exposure HUD bar is required.

### 14.4 General Illness tests

- Contaminated water can create an illness case.
- Mild, Serious, and Critical durations match the approved baseline.
- Re-exposure can worsen an unresolved case according to deterministic rules.
- Safe water, rest, and general medicine support recovery.
- General medicine doubles recovery speed.
- General medicine never treats Zombie Infection.

### 14.5 Injury and treatment tests

- Health is bounded from 0 to 100 and zero causes death.
- Minor injuries have no performance penalty.
- Serious and Critical injuries apply 10% and 20% to relevant capabilities.
- Critical injury provides a rescue opportunity.
- Base treatment times match the approved values.
- Physical bite wound treatment requires a doctor and shelter treatment location.
- Ordinary injury treatment does not universally require a doctor.
- Treatment continues while the player is away.
- New injuries do not cancel existing treatment.
- Eligible concurrent treatments progress correctly.
- Facility upgrades reduce treatment time only.

### 14.6 Infection tests

- Only confirmed bite contact creates infection.
- One unresolved bite is Suspicious.
- Two to four unresolved bites are Active.
- Five or more unresolved bites are Critical.
- Active deadline is 24 hours.
- Doctor treatment requires 12 hours and must finish before the deadline.
- Special medicine treats Active immediately.
- Critical lasts 48 hours and only special medicine works.
- Doctor treatment cannot cure Critical infection.
- Expired Critical deadline is fatal and irreversible.
- Warning thresholds fire exactly once.
- Every valid World Seed has a genuine special-medicine opportunity.
- Resolving a case resets bite count for the next case.
- Treating the physical bite wound does not resolve infection.

### 14.7 Persistence and regression tests

Test save/load at:
- Each need threshold boundary.
- Zero Hunger and zero Thirst.
- Mid-rest and mid-sleep.
- Exposure warning and damage thresholds.
- Each General Illness severity.
- Each injury severity and treatment stage.
- Physical bite wound treatment.
- Suspicious, Active, and Critical infection.
- Immediately before and after each warning threshold.
- During doctor treatment and after special medicine use.

Verify deterministic restoration and no duplicate damage, warnings, treatment, or item consumption.

## 15. Performance and Implementation Constraints

The approved technology baseline is Godot 4.8 Stable, Compatibility Renderer, and GDScript for Windows PC MVP/P0. The target hardware objective is modest; performance must be measured on a representative build.

Implementation guidance:
- Use centralized time-driven updates rather than per-frame ticking for slow survival processes.
- Batch elapsed in-game time and process thresholds deterministically.
- Avoid polling every character or treatment job every rendered frame.
- Keep UI presentation separate from authoritative simulation.
- Use stable IDs for injury, illness, infection, and treatment records.
- Keep formulas data-driven and testable.
- Avoid expensive global searches for nearby shelter, doctor, or environmental state.
- Profile save/load and large time-step catch-up.

Performance simplification must not alter approved numerical rules or make deadlines unreliable.

## 16. MVP 0.1 Boundary

The approved MVP remains unchanged.

**Included in MVP 0.1**
- Hunger and Thirst.
- Health, damage, and death.
- At least one simple injury feedback.
- Basic survival loop integrated with scavenging, consumption, threat response, return to Safehouse, and reliable save/load.

**Not added to MVP by this document**
- Full Fatigue simulation unless separately required by the approved MVP acceptance criteria.
- Full environmental exposure and temperature simulation.
- General Illness system.
- Full physical injury taxonomy and medical treatment scheduling.
- Doctor staffing and treatment facility progression.
- Full Zombie Infection state machine and special medicine distribution.
- Advanced survival status screens or extensive medical UI.

Only the narrowest implementation required by an existing approved MVP acceptance criterion may be included. This document is not authorization to expand MVP 0.1.

## 17. Open Design and Validation Tasks

These tasks are delegated to the relevant design, engineering, UX, and QA disciplines unless they would change an approved product decision:

1. **Fatigue interpolation — Proposed baseline:** while awake, decrease linearly by 100/24 = 4.1667 points per in-game hour; rest restores 10 points/hour; safe uninterrupted sleep restores 12.5 points/hour, capped at 100. Preserve the approved 24-hour depletion, +20 per two hours of rest and full recovery after eight hours of safe sleep. Interrupted sleep grants only the elapsed completed sleep time; no negative Fatigue or overshoot is possible.
2. **Environmental exposure — delegated tuning:** preserve the 0–100 exposure index and approved temperature danger boundaries. Calculate a bounded net exposure rate from ambient temperature, precipitation/wetness, wind, direct sun/heat sources, clothing insulation and shelter protection. Apply protection before accumulation; clamp the index to 0–100. Do not let a single weather tick instantly create a critical condition. Exact coefficients remain prototype-tuned.
3. **Injury-to-capability map — Proposed baseline:** hand/arm wounds affect manipulation and weapon handling; leg/foot wounds affect movement and balance; torso impact affects sustained exertion; burns affect only the directly relevant body function. Minor injuries impose no capability penalty; Serious applies the approved 10% penalty to the one relevant capability; Critical applies 20% to that same capability. Never stack duplicate penalties from Health percentage, animation state and injury record.
4. **General Illness — Proposed baseline:** keep Mild/Serious/Critical duration anchors at 12/24/48 hours. Mild has no direct capability penalty; Serious may apply one authored, source-specific penalty (prefer appetite/recovery interruption rather than combat debuffs); Critical requires prompt care and may reduce normal recovery options, but is not an automatic death timer. General medicine doubles recovery speed once; safe water and rest are supportive inputs, not additional multipliers. Re-exposure raises severity by one band at most once per unresolved exposure episode and never resets the original case clock. No fever/weakness pre-infection cues are added.
5. **Treatment capacity — Proposed baseline:** one doctor can perform only one doctor-dependent treatment at a time; one treatment station supports one active physical treatment at a time. Non-doctor treatments may run concurrently only in separate valid stations and without consuming the same exclusive resource. A new injury never cancels an existing job; it waits in a visible queue. Infection Active treatment has priority only when the player explicitly starts it and eligibility is valid. Upgrades reduce duration only; they do not add staff or stations.
6. **Facility upgrade tuning:** retain a simple two-step upgrade ladder, each step reducing eligible treatment duration by 10% multiplicatively (Tier 1: ×0.90; Tier 2: ×0.81 total). No treatment may become instantaneous through facility upgrades; special medicine remains the only immediate infection treatment.
7. **Same-time event ordering — Proposed deterministic order:** (a) advance world clock to boundary; (b) resolve infection stage/deadline transitions; (c) invalidate treatments that are no longer eligible; (d) complete still-valid treatments whose completion time is at or before the boundary; (e) emit due one-time warnings; (f) update presentation. Therefore a treatment finishing exactly at the Active deadline succeeds only if the authoritative completion timestamp is strictly earlier than the deadline; equality is treated as expired to avoid frame-order exploits. This strict inequality must be shown in UI.
8. **Special-medicine guarantee — Proposed generation rule:** reserve two independent candidate placements per valid World Seed, selected from distinct eligible site instances among the clinic/medical store, pharmacy, and controlled medical supply store. At least one candidate must be reachable without a mandatory faction allegiance or a single unique key. Candidates are not guaranteed free of local danger or cost, but each must have a discoverable route and a legible clue. If one candidate is invalidated by seed constraints, regenerate it elsewhere before the seed is accepted. Do not place both doses in one container or one inaccessible branch.
9. **Validation:** tune exposure coefficients, illness effects, injury mappings, upgrade reductions and warning presentation through representative playtests; confirm the UI communicates the consequence and practical response.
10. **Persistence:** preserve case IDs, deadlines, treatment jobs, consumed-item transactions and emitted-warning identities across save/load and large-time-step catch-up. Reprocessing the same world-time boundary must not duplicate damage, cure, medicine consumption or warnings.

The numerical interpolation and deterministic rules above are proposed design defaults, not evidence of tested balance. Approved GDD values and infection constraints remain authoritative.

Any proposal to change approved values, introduce a new infection source, add pre-infection symptoms, change the treatment rules, or expand MVP must be escalated to the Product Owner.

## 18. Final Principles

1. Survival systems should create decisions, not chores.
2. Health is the central survivability measure; needs and conditions retain distinct ownership.
3. Hunger, Thirst, Fatigue, and Exposure follow the approved baseline values.
4. General Illness and Zombie Infection are separate systems.
5. Zombie Infection is bite-only, with exact approved stage and treatment rules.
6. Physical bite wound care never substitutes for infection treatment.
7. Critical injury must provide a meaningful rescue opportunity.
8. Treatment continues in the background and does not require the player to wait in place.
9. The UI summarizes urgent information and avoids a wall of meters and progress bars.
10. Save/load must preserve every consequential state exactly once.
11. Proposed implementation details remain Proposed until reviewed and approved.
12. MVP 0.1 remains exactly within its approved scope.
