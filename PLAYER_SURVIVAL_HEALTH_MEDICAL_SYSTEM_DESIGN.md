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
- The first validated bite opens one case and starts the 24-hour pre-critical deadline. Suspicious and Active are labels within that same case; Suspicious is not a separate illness or a symptom state.
- Bites are aggregated into one case. A new bite increments the unresolved count but never resets or extends the original 24-hour deadline. After the case is fully resolved, a later bite starts a new case from zero.
- A shelter doctor may treat a Suspicious or Active case in 12 hours; treatment must complete before the 24-hour deadline and before the unresolved count reaches 5.
- One dose of special medicine provides immediate treatment in Suspicious, Active or Critical, without a doctor or shelter.
- If the unresolved count reaches 5 before the 24-hour deadline, the case immediately enters Critical and its 48-hour window begins at that moment. Otherwise, an unresolved case enters Critical when the 24-hour pre-critical deadline expires.
- In Critical, a doctor is no longer sufficient; only special medicine is effective.
- If the Critical 48-hour deadline expires, the outcome is irreversible and fatal.
- Active warnings: stage start, 6 hours remaining, 1 hour remaining.
- Critical warnings: stage start, 24 hours remaining, 6 hours remaining, 1 hour remaining.
- Each warning is shown only once.
- Special medicine is rare, but every valid World Seed must provide at least one genuine, discoverable access path. The proposed deterministic placement and fallback rule is specified in section 9.6; it is not a fixed guaranteed loot drop at the player's starting location.

### 3.8 Item catalog bindings — PROPOSED roster references

The item identity source is ITEM_RESOURCE_CONTENT_CATALOG.md Section 6.6. Survival/Medical owns effect eligibility and timing; the item catalog does not implement health effects.

| Item ID | Survival/medical binding |
|---|---|
| item.food.basic.ration | +35 Hunger per 0.5 kg package (approved baseline). |
| item.food.preserved | +30 Hunger per 0.5 kg package (Proposed); shelf-stable. |
| item.food.fresh.produce | +25 Hunger per 0.5 kg batch (Proposed); Fresh/Use Soon is consumable, Spoiled/Unsafe is not. |
| item.food.raw.ingredient | Not directly consumable in the baseline; recipe input only. |
| item.food.prepared.meal | +40 Hunger per 0.5 kg package (Proposed); ready-to-eat and perishable. |
| item.animal.product.egg | +25 Hunger per six-egg carton (Proposed); perishable. |
| item.animal.product.milk | +30 Hunger per 1 L container (Proposed); perishable. |
| item.water.safe.drink | +40 Thirst per 0.5 L factory-sealed safe-water bottle. |
| item.water.treated | +40 Thirst per 0.5 L bottle only after a valid treatment process; same hydration effect as packaged safe water, with distinct production provenance. |
| item.water.untreated | No safe-water restoration assumption; contamination/general-illness rules apply only when supported by its actual state. |
| item.medical.general | General Illness recovery support; doubles recovery speed under the approved rule; never treats Zombie Infection. |
| item.medical.special.infection | Only the Zombie Infection state machine may consume it; Suspicious, Active and Critical treatment follow the exact approved rules. |
| item.medical.dressing | No independent Health restoration; may be consumed only if a specific injury-treatment profile requires it. |
| item.tool.medical.kit | Reusable tool/capability; not consumed as a medicine. Treatment supplies remain separate. |

No antiseptic item or independent antiseptic effect is included in the current bounded roster. No crafting recipe may create general medicine or special infection medicine.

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

Hunger decreases at the approved rate. Food restoration per standard item unit is defined in Section 3.8. The basic ration's +35 Hunger is the approved anchor; other listed food values are Proposed and require balance validation. Do not add a separate satiety/nutrition meter.

The system should not require a meal at every small interval. The threshold bands create escalating consequences and give players time to plan supply runs. Fresh and Use Soon food retains its listed restoration; Spoiled/Unsafe food cannot be consumed as ordinary food. Do not add generic food-poisoning effects; a specific food-contamination source requires a separately authored and validated General Illness rule.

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

**Proposed capability map (to prevent generic penalties from stacking across every action):**
- Hunger and Thirst performance reductions apply to sustained exertion and demanding physical actions; they do not directly reduce ordinary walking speed.
- Fatigue uses the same capability family. Proposed starting effects: Fatigue 10–29 reduces sustained-exertion performance by 10%; Fatigue 0–9 reduces it by 20%. These are not a second Stamina meter and do not directly reduce ordinary walking speed.
- Exposure index 50's approved 10% performance reduction applies to sustained exertion, not every action or ordinary walking speed.
- If Hunger, Thirst, Fatigue and Exposure simultaneously affect the same capability, apply only the strongest single penalty from this Survival-condition group. Do not add the percentages together.
- Independent effects such as Inventory encumbrance, active firearm aiming, relevant injury and terrain traversal may still modify their own mapped capabilities. The GDD defines their combination rule; each effect is applied once by its authoritative owner.

### 5.6 Deterministic fatigue interpolation — PROPOSED

The approved anchors in §3.3 are preserved by a linear world-time curve. This proposal fills the missing interpolation without adding a Stamina meter.

| Activity state | Fatigue change | Exact anchor |
|---|---:|---|
| Awake / not resting | −4.1667 points per in-game hour | 100 → 0 after 24 continuous hours awake |
| Valid short rest | +10 points per in-game hour | +20 after 2 hours |
| Safe uninterrupted or cumulative sleep | +12.5 points per in-game hour | +100 after 8 hours from 0 |
| Unsafe attempted sleep / interrupted sleep after interruption | 0 recovery after the exact interruption time | No recovery is awarded for time after interruption |
| Ordinary inactive standing/waiting without a valid rest action | Awake depletion continues | No passive recovery |

**Deterministic update**
- Integrate elapsed authoritative world minutes, not rendered frames: awake −(100/1440) per minute; short rest +(10/60) per minute; safe sleep +(12.5/60) per minute.
- Clamp Fatigue to 0–100 after every elapsed-time segment. No overshoot or negative value is retained.
- Rest and sleep are mutually exclusive action states. A valid rest action pauses awake depletion for its duration and applies the rest recovery rate.
- Safe sleep is valid only while the shelter/safety owner confirms the required conditions. A threat interruption closes the safe-sleep interval at its exact world-time boundary; elapsed valid sleep before interruption remains credited, and later unsafe time receives no recovery.
- Repeated sleep sessions may accumulate toward the eight-hour full-recovery anchor; interruption does not erase previously completed safe sleep.
- A large time step is split at action-state transitions and Fatigue threshold crossings so the same elapsed world time produces the same final value as smaller updates.
- Fatigue thresholds and the proposed capability map in §5.5 remain the only outputs. Fatigue does not directly damage Health and does not create a second combat resource.

The curve is Proposed pending balance/playtest; it interpolates the approved anchors and does not change them.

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

### 6.6 Deterministic exposure accumulation and recovery — PROPOSED

The approved temperature boundaries and ExposureIndex thresholds in §§3.4 and 6.1–6.2 remain unchanged. This model fills the missing rate/modifier ownership so clothing, shelter, shade, wind, rain/wetness and thermal sources do not become independent additive penalties.

**Base thermal stress**
- Cold stress is active only below 5°C: cold_delta = 5 − ambient_temperature_C.
- Heat stress is active only above 30°C: heat_delta = ambient_temperature_C − 30.
- In the active danger branch, base_gain = min(8, 0.5 × thermal_delta) exposure points per in-game hour.
- If ambient temperature is from 5°C through 30°C inclusive, base_gain = 0.
- Cold and heat branches are mutually exclusive; never calculate both at once.

**Cold-exposure modifiers**

| Input | State | Multiplier |
|---|---|---:|
| Clothing | Inadequate | 1.25 |
| Clothing | Neutral | 1.00 |
| Clothing | Cold-protective | 0.65 |
| Shelter | Exposed outdoors | 1.00 |
| Shelter | Sheltered, not thermally controlled | 0.50 |
| Shelter | Thermally suitable interior | 0.25 |
| Wetness | Dry | 1.00 |
| Wetness | Damp | 1.10 |
| Wetness | Wet | 1.25 |
| Wind | Calm | 1.00 |
| Wind | Moderate | 1.15 |
| Wind | Strong | 1.30 |
| Heat source | Valid nearby heat source | 0.60 |
| Heat source | None / unavailable | 1.00 |

**Heat-exposure modifiers**

| Input | State | Multiplier |
|---|---|---:|
| Clothing | Heat-suitable/light | 0.75 |
| Clothing | Neutral | 1.00 |
| Clothing | Heavy/heat-inappropriate | 1.25 |
| Shade | Full shade | 0.65 |
| Shade | Partial shade | 0.90 |
| Shade | Direct sun / no shade | 1.25 |
| Ventilation | Ventilated/cross-flow | 0.85 |
| Ventilation | Normal | 1.00 |
| Ventilation | Stagnant/poor | 1.10 |
| Cooling source | Valid nearby cooling source | 0.60 |
| Cooling source | None / unavailable | 1.00 |

**Net update and recovery**
- effective_gain = min(10, base_gain × product_of_active_branch_modifiers).
- When the player is in an active danger-temperature branch, add effective_gain even when it is below 1.0 point/hour. A small positive gain is still accumulation; it never becomes recovery merely because protection is effective.
- When ambient temperature is within 5–30°C inclusive, ExposureIndex recovers at −4 points/hour in a thermally suitable shelter/interior, or −2 points/hour in a safe ambient location without suitable shelter. If the player is in an active danger-temperature branch but the authoritative shelter/thermal-control state confirms a thermally controlled environment, use the same −4 points/hour recovery instead of calculating danger accumulation.
- ExposureIndex is clamped to 0–100. It cannot fall below zero or rise above 100.
- Wetness, clothing, shelter, shade, wind and source states are categorical inputs from their authoritative domains; they are not separate player-facing meters. Environment owns ambient weather/temperature/wind/rain; Equipment/Character supplies clothing profile; World/Building supplies shelter/indoor/shade/ventilation; Survival/Health alone computes ExposureIndex and its consequences.
- Do not apply a second exposure modifier in Environment, movement, clothing or UI. Other systems may expose their input state but cannot mutate ExposureIndex.

**Threshold damage and large time steps**
- At ExposureIndex 25, issue the approved contextual warning.
- At 50–74, apply the approved 10% Survival-condition performance reduction once to the mapped capability group.
- At 75–89, apply 1 Health damage per in-game hour.
- At 90–100, apply 2 Health damage per in-game hour; this replaces, rather than adds to, the 1 damage/hour band.
- Damage is calculated only for elapsed time actually spent in each band. If a large time step crosses 75 or 90, split the interval at the exact crossing time; do not apply the higher band retroactively to the full interval.
- Performance penalties follow §5.5: the strongest Survival-condition penalty applies once; do not stack Hunger, Thirst, Fatigue and Exposure percentages on the same capability.
- Reaching a safe temperature does not instantly reset ExposureIndex. Recovery follows the rates above and stops at zero.

**Worked checks**
- At 4°C, neutral clothing, exposed, dry and calm: thermal_delta = 1°C; base_gain = 0.5; ExposureIndex accumulates +0.5/hour, not recovery.
- At −5°C, neutral clothing, exposed, wet and strong wind: thermal_delta = 10°C; base_gain = 5; effective_gain = 5 × 1.00 × 1.00 × 1.25 × 1.30 = 8.125 points/hour.
- At 35°C, neutral clothing, direct sun, stagnant air and no cooling: thermal_delta = 5°C; base_gain = 2.5; effective_gain = 2.5 × 1.00 × 1.25 × 1.10 × 1.00 = 3.4375 points/hour.
- At 35°C with heat-suitable clothing, full shade, ventilation and a valid cooling source: effective_gain = 2.5 × 0.75 × 0.65 × 0.85 × 0.60 = 0.4978 points/hour; it remains positive accumulation unless the authoritative environment state confirms a thermally controlled shelter.

All accumulation/recovery values and modifiers remain Proposed. They require scenario/balance tests against the approved temperature and damage thresholds. The model does not change the approved cold danger below 5°C, heat danger above 30°C, ExposureIndex thresholds, infection rules or treatment values.

### 6.7 Consolidated survival numeric and ownership contract

This table is the cross-system implementation reference for the approved personal survival meters and the Proposed ExposureIndex interpolation. Where a value is Proposed, the approved baseline in §3 remains authoritative until Product Owner approval.

| Variable | Range / unit | Depletion or accumulation | Thresholds / consequence | Recovery | Authoritative owner and inputs | UI projection |
|---|---|---|---|---|---|---|
| Hunger | 0–100 points | Approved: −1 point per in-game hour; deterministic minute rate −1/60 point | 60–100 Normal; 40–59 Warning; 20–39 −10% mapped sustained-exertion performance; 1–19 −20%; 0: 1 Health damage per in-game hour | Food item effect on successful consumption; basic ration +35 approved; other catalog item values remain Proposed | Survival/Needs owns meter and depletion; Inventory validates/commits item custody; Health applies accepted damage events | HUD as needed; detailed value/status in inspection |
| Thirst | 0–100 points | Approved: −2 points per in-game hour; deterministic minute rate −2/60 points | Same performance bands as Hunger; 0: 2 Health damage per in-game hour | Safe-water item effect on successful consumption; +40 approved; contaminated-water illness handled by General Illness | Survival/Needs owns meter and depletion; Inventory validates/commits item custody; Water/World supplies source safety knowledge; Health applies accepted damage events | HUD as needed; source safety only to the extent the character can know it |
| Fatigue | 0–100 points; 100 rested, 0 exhausted | Proposed linear awake rate −100/24 per in-game hour (−100/1440 per minute) | 60–100 Normal; 30–59 Tired; 10–29 Severe fatigue; 0–9 Exhaustion; Proposed capability effects in §5.5 | Proposed: valid rest +10/hour; safe sleep +12.5/hour; eight cumulative valid sleep hours restore 100 from zero | Survival/Needs owns meter; World/Building/Safety confirms sleep safety; threat/AI emits interruption; only valid elapsed action intervals count | HUD as needed; status view shows need band and interruption/recovery feedback |
| ExposureIndex | 0–100 internal points | Proposed: temperature branch and owner-computed modifier product in §6.6; world-time accumulation only | 25 warning; 50 approved −10% mapped performance; 75–89: 1 Health/hour; 90–100: 2 Health/hour replacing lower band | Proposed: −4/hour in thermally suitable shelter/interior or −2/hour in safe ambient conditions; danger-temperature branch otherwise accumulates unless thermal control is confirmed | Survival/Health alone owns index and consequences; Environment supplies temperature/weather/wind/rain; Character/Equipment supplies clothing; World/Building supplies shelter/shade/ventilation/thermal-control state | No permanent bar required; contextual warning and status inspection |

**Common update and damage contract**
- All rates use authoritative world time. A one-minute integration step is the canonical precision for needs; implementations may batch elapsed minutes but must produce the same result as minute-by-minute integration.
- Apply committed consumption/recovery at its authoritative action boundary. Inventory custody changes and meter restoration must be one idempotent transaction; rejected or replayed actions cannot restore twice.
- Clamp each meter to its declared range after each segment. A value cannot be negative or exceed 100.
- When a large time step crosses a threshold or reaches zero, split at the exact crossing time. Apply performance only over the interval in its band and Health damage only over elapsed time at zero or in the applicable ExposureIndex damage band.
- Health is the common damage endpoint. Survival/Needs emits a uniquely identified, time-bounded damage event; Health validates and applies it once. Replaying the same event after save/load cannot apply damage twice.
- Hunger, Thirst, Fatigue and Exposure may each identify their own consequence, but generic Survival-condition penalties on the same mapped capability do not stack: apply the strongest single penalty from this group once. Independent encumbrance, injury, equipment, action and terrain modifiers follow their own documented combination rules.
- No Environment, Equipment, Inventory, UI or AI system may directly mutate a Survival meter. These domains provide authoritative inputs or commit their own actions; Survival/Needs computes the player meter.
- The four player meters are not community supply units. FDSU/WDSU are Economy planning abstractions and have no direct write path to Hunger, Thirst, Fatigue or ExposureIndex.

**Validation boundary:** the approved Hunger/Thirst values and thresholds are fixed. Fatigue interpolation and ExposureIndex accumulation/recovery modifiers are Proposed. Scenario tests, balance review and Product Owner approval are still required before Proposed values become approved Canon.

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

**Proposed compact body/function mapping:**

| Injury location / functional cause | Primary affected capability | Explicitly avoid |
|---|---|---|
| Leg / foot | Locomotion speed, acceleration and evade/dodge movement | Aim or interaction penalties unless a separate arm/hand injury exists |
| Arm / hand | Weapon handling, aim stability and relevant manual interaction | Ordinary walking-speed penalty |
| Torso / trunk | Sustained exertion and resistance to action interruption | Automatic leg-movement penalty |
| Head / face | No generic penalty by default; only a specific authored injury may affect a clearly justified capability | Automatic blindness, confusion, or broad perception debuffs |

- Each injury instance has one primary capability mapping. A secondary effect is allowed only when the authored injury explicitly justifies it.
- If multiple injuries affect the same capability, use the strongest single injury modifier for that capability; do not add repeated 10%/20% penalties.
- Serious/Critical severity applies the approved 10%/20% reduction to the mapped capability only. Minor remains penalty-free.
- This is a Proposed mapping; injury records, treatment and Health ownership remain unchanged.

### 8.3.1 Injury severity threshold mapping — PROPOSED

For a persistent injury candidate, Survival/Health classifies severity from the **final post-mitigation damage of one validated event**, using the approved 0–100 Health scale. This threshold proposal is separate from the already approved capability effects and treatment durations in §§8.3 and 8.6.

| Resolved event damage after protection/mitigation | Injury result | Capability/treatment consequence |
|---:|---|---|
| 0–14 HP | No persistent injury by default | Apply Health loss only; a persistent injury requires an explicit authored injury-event tag with a justified cause |
| 15–24 HP | Minor | No performance penalty; 4-hour base treatment, except the dedicated physical bite-wound path |
| 25–39 HP | Serious | 10% reduction to the single relevant mapped capability; 12-hour base treatment |
| 40–100 HP | Critical | 20% reduction to the single relevant mapped capability; 24-hour base treatment and a rescue opportunity if the character remains alive |

**Resolution rules:**
- Classify from the event's final damage after hit-region, obstruction, armor and other valid mitigation; do not classify from remaining Health or cumulative unrelated damage.
- A named catastrophic injury profile (for example, a specifically authored crush or severe-burn event) may explicitly elevate severity below the numeric threshold. The profile must identify the cause, affected function and owner; there is no generic hidden override.
- Health reaching zero resolves death under the authoritative death rules; it does not start a Critical-injury rescue timer.
- A validated bite always creates its separate physical bite-wound record and fixed 15 HP event. At the baseline damage this falls in Minor, but its treatment remains the dedicated 6-hour bite-wound path in §8.5; it does not use the generic 4-hour Minor treatment. Infection is a separate once-only event.
- Repeated callbacks/retries for one event ID cannot create another injury or reclassify severity. Environmental damage ticks do not create repeated injury records unless an authored injury event/profile explicitly qualifies.
- Existing strongest-single-modifier rules continue to prevent multiple injuries from stacking penalties to the same capability.

All thresholds and overrides in this subsection are Proposed and require representative combat/survival scenario validation. They do not change approved Health, bite, infection or treatment values.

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

The approved baseline defines Suspicious as one unresolved bite. Suspicious is a label within the same infection case, not a separate illness or timer. The shared 24-hour pre-critical deadline begins with the first validated bite; the 12-hour shelter-doctor route and immediate special-medicine treatment apply to Suspicious and Active as defined in §3.7. Do not invent a Suspicious-specific timer or treatment route, nor a new pre-infection illness stage, fever, or weakness warning.

The player should receive the information required by the approved infection UI and case rules without adding contradictory symptoms.

### 9.4 Active state

Active is the label for 2–4 unresolved bites. The shared 24-hour pre-critical deadline starts with the first validated bite while the case is Suspicious; entering Active does not start or reset that deadline.

- Shelter-doctor treatment takes 12 hours and may resolve the case while Suspicious or Active, provided it completes before the shared deadline and before the unresolved bite count reaches 5.
- One dose of special medicine treats Suspicious or Active immediately without a doctor or shelter; it also remains the only effective treatment in Critical (§§9.5–9.6).

Treatment must be scheduled against the authoritative world clock. The system must determine eligibility at the time treatment starts and must not allow a treatment that finishes after the deadline to be reported as successful.

### 9.5 Critical state

If the shared 24-hour pre-critical deadline started by the first validated bite expires unresolved, or the unresolved bite count reaches 5 before that deadline, the case enters Critical. The 48-hour Critical window starts at that transition.

- A doctor is no longer sufficient.
- Only special medicine is effective.
- Expiry of the Critical deadline is irreversible and fatal.

The Critical state must remain distinct from Critical physical injury and Critical General Illness. Shared words such as “Critical” must not cause shared timers or treatment logic.

### 9.6 Special medicine

Special medicine is rare. Every valid World Seed must provide at least one genuine, discoverable access path. At world initialization, a deterministic selection based on the world seed chooses one primary eligible source from these existing location classes: the small medical center's controlled stockroom, a local pharmacy, the shared community hall's protected medical reserve, or a warehouse's traceable medical manifest. An emergency cache is a container/stock point within one of those existing anchors or an explicitly authored outdoor route/space; it is not a new building archetype. A second eligible source is retained as a fallback reservation, not a second placed dose. The item is not placed in the starting home or guaranteed to be safely accessible; reaching it may require exploration, negotiation, risk, or a cost. Seed validation must confirm that both source points exist in the selected scenario and that the fallback does not share the primary source's permanent-access failure dependency. If no valid primary/fallback pair satisfies these constraints, the seed is invalid and must be rejected or regenerated before play; never spawn, teleport or duplicate a dose to repair it.

If the primary source becomes permanently inaccessible or is destroyed before the player has had a fair opportunity to reach it, the fallback reservation becomes available through a coherent in-world source. The system must never create duplicate doses: the primary/fallback state is one logical guaranteed-access entitlement, and transfer or activation is atomic. At least one clue or information path must make the existence of a possible source discoverable without revealing its exact location automatically. The guarantee is about a valid opportunity, not guaranteed survival or an easy route.

Special medicine:
- Provides immediate treatment for Suspicious, Active, and Critical cases under the approved rule; no doctor or shelter is required.
- In Critical, it is the only effective treatment.
- Does not become a general medicine item.
- Must not be consumed if the treatment transaction fails validation.

The item catalog, authored world locations and scenario initialization must coordinate this rule. A valid scenario must preserve at least one reachable path to the medicine; no scenario or difficulty multiplier may reduce the opportunity to zero. The primary and fallback sources must be validated for reachability, discoverability, custody and save/load integrity. This rule does not require procedural map generation; the candidate pool may be a fixed set of authored locations with deterministic seed-based selection.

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
- Required doctor or staff capability is present and validated by the Medical/Treatment Coordinator's own eligibility rules. A medical skill/proficiency band alone does not establish doctor status or substitute for required staff credentials.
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

### 12.4 Single-writer health and treatment transaction boundary — PROPOSED

Survival/Health is the sole writer for needs, health, physical injury, general illness, zombie infection, bite-count/stage/deadline and resolved-case truth. Treatment Coordinator owns treatment-job identity, scheduling/progress, facility/staff reservations, completion status and idempotency references; it cannot directly rewrite health/injury/infection truth outside the validated completion transaction. Combat supplies a confirmed causal injury/bite event but does not own or duplicate the resulting medical state. UI and telemetry are read-only projections.

A treatment completion transaction validates the exact case ID/version, eligibility, deadline/stage, required staff/facility and committed resource references before changing the health case. Its transaction/event ID is single-use. Replaying a completed or failed transaction cannot consume resources twice, complete treatment twice, clear a different case, or change the bite count a second time. The physical bite wound and Zombie Infection remain separate cases with their already approved treatment rules.

The world/session clock is authoritative. Survival/Health processes elapsed exposure/depletion/deadline effects once in deterministic chronological order; it does not run an independent clock. Restore validates the health-case schema/version and referenced time basis before resuming. This section clarifies writer boundaries only and does not change any approved numeric value, treatment duration, infection timing or MVP scope.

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

- Continuous wakefulness reaches zero at the approved 24-hour point; test exact minute-level interpolation and partition-invariant large time steps.
- Two hours of valid rest restore +20; verify the awake-depletion pause applies only during the rest action.
- Eight hours of safe sleep restore full Fatigue; verify cumulative sleep and exact threat-interruption boundaries.
- Unsafe environment prevents sleep.
- Threat interruption stops sleep and communicates the interruption.
- No separate survival Stamina pool is introduced.

### 14.3 Exposure tests

- Temperature boundaries use below 5°C and above 30°C as approved.
- Clothing, shelter, shade, wind, rain, wetness and heat/cold sources affect exposure through one mutually exclusive temperature branch and one owner-computed modifier product.
- Verify positive accumulation in every active danger-temperature branch, including a sub-1-point/hour result; verify recovery only under the specified safe/thermally controlled conditions.
- Exposure warnings occur at the approved index thresholds.
- Health damage rates apply at 75 and 90 as approved; crossing either threshold during a large time step splits damage at the exact crossing time.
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
- The shared 24-hour pre-critical deadline starts with the first validated bite and is not reset by later bites.
- Doctor treatment takes 12 hours, may resolve Suspicious or Active, and must finish before the shared deadline and before the unresolved bite count reaches 5.
- Special medicine treats Suspicious, Active, and Critical immediately; it is the only effective treatment in Critical.
- The 48-hour Critical window begins when the case enters Critical; expiry is fatal and irreversible.
- Active warnings fire at stage start, 6 hours remaining, and 1 hour remaining; Critical warnings fire at stage start, 24 hours, 6 hours, and 1 hour remaining. Each warning fires once per case/stage threshold.
- Every valid World Seed has a genuine special-medicine opportunity.
- Resolving a case resets bite count for the next case.
- Treating the physical bite wound does not resolve infection.

QA traceability: the full-product integration and persistence cases for this state machine are mirrored as SURV-INF-001..004 in QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md §6.3. The detailed local test checklist remains authoritative for infection-specific expected behavior.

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

1. **Design proposal specified:** deterministic Fatigue interpolation in §5.6 preserves the approved 24-hour, +20/2-hour, and full-recovery/8-hour anchors. **Open validation:** test balance, interruption boundaries, cumulative sleep and large-time-step partition invariance.
2. **Design proposal specified:** deterministic ExposureIndex accumulation, modifier ownership, recovery and threshold-crossing rules in §6.6 preserve approved temperature and damage thresholds. **Open validation:** scenario-test weather, clothing, shelter, wetness, thermal control and large-time-step threshold crossings.
3. Author a compact injury-to-capability mapping.
4. Define non-overlapping General Illness effects and re-exposure escalation.
5. Define treatment station and doctor capacity without violating concurrent-treatment rules.
6. Validate treatment time reductions from medical facility upgrades.
7. Specify the exact ordering of infection threshold changes, warnings, and treatment completion at the same world-time boundary.
8. Implement and validate the deterministic primary/fallback special-medicine access rule across every valid World Seed and approved start scenario.
9. Validate all thresholds and warning UX in a representative playtest.
10. Confirm save/load invariants and large-time-step catch-up behavior.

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
