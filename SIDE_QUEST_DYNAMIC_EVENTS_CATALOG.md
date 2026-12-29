# AFTER ZERO — Side Quest & Dynamic Events Catalog

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Scope: Full-game authored side-quest concepts and state-driven dynamic-event concepts.
- Authority: `GDD.md` defines product intent; `MVP.md` controls MVP 0.1 scope; `DECISIONS.md` records approved decisions; the narrative, world, character, faction, quest, and dialogue bibles define their respective production constraints.
- This catalog proposes reusable content patterns. It does not approve any character, faction, settlement, district, named location, historical event, cause of collapse, infected origin, or specific starting-world population.

> **Canon boundary:** Every SQ/DE title, scenario, actor role, trigger, outcome, and example below is PROPOSED. IDs are stable planning identifiers, not evidence that content is approved or implemented. Any world fact must retain its Truth / Belief / Claim / Rumor / Unknown classification and provenance.

> **MVP boundary:** Nothing in this catalog adds a side-quest framework, dynamic-event scheduler, regional simulation, faction reputation system, social simulation, event chain, or new content requirement to MVP 0.1. The approved MVP remains the small survival vertical slice defined in `MVP.md`. Only already-approved minimal survival-loop interactions may be used there; these full-game concepts remain out of scope.

---

## 1. Purpose and design principles

Side quests and dynamic events extend the world beyond the main narrative while preserving player freedom. They should create credible opportunities, not a checklist of compulsory errands or a constant stream of emergencies.

1. **World cause before content delivery.** A request or event must arise from an identifiable need, action, hazard, resource condition, relationship, or environmental state.
2. **Player freedom.** Accepting, refusing, delaying, delegating, partially completing, abandoning, or failing must be supported where the fiction permits. Refusal is a valid outcome, not a hidden failure.
3. **No fabricated urgency.** Timers and escalation require a plausible cause. Do not punish the player merely for exploring elsewhere.
4. **Truth discipline.** NPCs only report what they witnessed, recorded, inferred, or plausibly learned. Rumor is not objective truth.
5. **State continuity.** Character presence, death, absence, role transfer, resource availability, route access, weather, time, threat, and scenario must be checked at runtime.
6. **Bounded consequences.** A local event should not arbitrarily rewrite the whole world. Consequence magnitude must match the event's scale and evidence.
7. **No forced combat.** Negotiation, stealth, trade, repair, route alternatives, delegation, or withdrawal should exist when credible.
8. **Persistence integrity.** Outcomes are versioned, deterministic where required, idempotent, and safe across save/load.
9. **Content restraint.** Repetition controls and cooldowns prevent the world from feeling like a quest dispenser.
10. **Scope honesty.** A content card cannot silently authorize the systems it depends on.

## 2. Content types and boundaries

### 2.1 Side Quest (SQ)

An authored, deliberately designed optional content unit with a defined premise, entry conditions, objective structure, approach space, and authored resolution variants. It may react to world state, but its identity and major beats are authored.

A side quest is not necessarily a multi-stage mission. It may be a short request, investigation, repair effort, personal story, or optional chain. It must not become mandatory merely because it is authored.

### 2.2 Dynamic Event (DE)

A state-driven occurrence selected or instantiated when world conditions make it plausible. The event's timing, eligibility, participants, and outcome depend on current world state. It is not a random interruption.

Dynamic events may create optional opportunities, hazards, local changes, or follow-up content. A DE may expose an authored SQ, but the two records remain separate: the DE records why and when the opportunity appeared; the SQ defines the authored playable content.

### 2.3 Not the same thing

| Dimension | Side Quest | Dynamic Event |
|---|---|---|
| Primary identity | Authored premise and beats | World-state occurrence |
| Activation | Authored entry conditions | Eligibility and trigger evaluation |
| Variation | Authored branches and scenario variants | State-derived participants, location, severity, and result |
| Timing | Often available until a credible expiry | Emerges when conditions are met |
| Repetition | Usually one-time or explicitly repeatable | Cooldown, recurrence policy, or unique occurrence |
| Content ownership | Narrative / quest design | Systems / world design with narrative review |
| Persistence | Quest state and authored outcome | Event lifecycle and applied world-state delta |

## 3. Shared production data contract

Every SQ and DE record must include the fields below. Use `null` or an explicit `NOT_APPLICABLE` when a field genuinely does not apply; do not silently omit a required decision.

- **Stable ID / Version:** Never derive IDs from translated names. Never reuse retired IDs.
- **Status / Canon level:** PROPOSED, REVIEW, APPROVED, RETIRED; Canon level separately identifies CANON FACT, PROPOSED, RUMOR, CLAIM, or UNKNOWN as appropriate.
- **Purpose:** Player-facing and systemic reason for the content.
- **Trigger / Entry:** The observable condition that makes the content eligible.
- **Prerequisites / Eligibility:** Scenario, region, time, weather, access, resource, threat, and actor conditions.
- **Actors / Dependencies:** Character IDs or role slots, faction references if present, services, items, world systems, dialogue, and quest dependencies.
- **Knowledge provenance:** Who knows what, how they know it, and what remains uncertain.
- **Player approaches:** Credible alternatives and their costs; do not promise unsupported mechanics.
- **Objectives / Lifecycle:** Explicit state transitions, optional steps, interruption, expiry, and completion rules.
- **Outcomes:** Success, partial success, failure, refusal, withdrawal, expiry, and unavailable/invalidated states where relevant.
- **Consequences:** Immediate and delayed effects with bounded scope, owner system, and cause.
- **Persistence:** State saved, version, applied-effect ledger, idempotency key, resume behavior, and migration policy.
- **Scenario compatibility:** Required and excluded scenario tags; substitutions must remain plausible.
- **Anti-repeat:** One-time flag, cooldown, recurrence cap, suppression conditions, and variation strategy.
- **Dependencies / Scope impact:** Required systems and explicit MVP impact.
- **QA acceptance:** State, scenario, actor, save/load, exploit, and player-comprehension tests.
- **Approval:** Named approving authority and decision reference for any Canon or scope change.

### 3.1 Outcome vocabulary

- **Completed:** Required success condition met; record the actual outcome variant.
- **Partial:** A meaningful subset achieved, with explicit remaining cost or uncertainty.
- **Failed:** The objective became impossible or the player incurred a defined failure state; do not use as a synonym for refusal.
- **Declined:** Player knowingly refuses; no hidden penalty unless a credible social response follows from the refusal.
- **Withdrawn / Abandoned:** Player leaves after starting; preserve completed actions and apply only justified consequences.
- **Expired:** A stated condition made the opportunity no longer viable; record why.
- **Invalidated:** A prerequisite disappeared (for example, the only relevant actor died); provide a coherent fallback or close the content without pretending it happened.
- **Delegated:** A supported actor accepted responsibility; completion must be based on their actual capability, time, risk, and survival.

## 4. Side quest catalog

The following 16 cards are an initial content-design pool, not a quota or production commitment. Cards may be combined, split, rewritten, omitted, or replaced after scenario and systems validation. All are PROPOSED and outside MVP 0.1.

### SQ-001 — A Place to Sleep

- **Purpose:** Offer a small, human-scale assistance story tied to shelter safety.
- **Trigger / prerequisites:** Player discovers a credible request from an available survivor or finds evidence of an unsafe temporary shelter. A viable destination or practical intervention must exist.
- **Scenario / actors:** Requires a compatible survivor contact or discoverable evidence; no named faction required.
- **Approaches / objectives:** Inspect the shelter; identify a real hazard; provide materials, repair it, negotiate access to another safe location, delegate a capable helper, or decline.
- **Resolution:** Success if the agreed safety improvement is achieved; partial if only one hazard is reduced; failure if the shelter becomes unusable before intervention; refusal/withdrawal remain valid.
- **Consequences:** Shelter condition, resource transfer, and trust/obligation evidence only where the relevant systems exist. Do not guarantee that all occupants survive.
- **Persistence / QA:** Save hazard IDs, work performed, consumed items, occupants' current presence, and outcome. Test actor absence/death, alternative solutions, duplicate reward prevention, and reload.
- **Dependencies / status:** Shelter interaction, repair/resources, optional dialogue. PROPOSED; not MVP.

### SQ-002 — The Missing Load

- **Purpose:** Turn a disrupted supply movement into an optional recovery or information task.
- **Trigger / prerequisites:** A real shipment or carried load is recorded as overdue, lost, diverted, or unconfirmed; the player has a plausible lead.
- **Scenario / actors:** Requires a shipment record and at least one traceable source; no specific group is assumed.
- **Approaches / objectives:** Follow evidence, search a route, negotiate with a holder, recover only part, report its location, or leave it.
- **Resolution:** Recovered, partially recovered, location confirmed without recovery, false lead disproved, abandoned, or invalidated.
- **Consequences:** Inventory and shipment ledger update once; route risk or trust changes only with evidence.
- **Persistence / QA:** Store shipment ID/version, last confirmed custody, recovered quantities, provenance, and applied deltas. Test conflicting reports and duplicate recovery.
- **Dependencies / status:** Inventory, route observations, optional trade/dialogue. PROPOSED; not MVP.

### SQ-003 — A Clear Passage

- **Purpose:** Create a practical route-improvement opportunity without requiring combat.
- **Trigger / prerequisites:** A known route segment is blocked or hazardous and at least one party has a credible reason to use it.
- **Scenario / actors:** Requires an identified route segment and a feasible clearance method.
- **Approaches / objectives:** Remove an obstruction, mark a safer detour, lure danger away if supported, negotiate shared labor, or use another route.
- **Resolution:** Route opened, partially improved, detour documented, work abandoned, or obstruction worsens.
- **Consequences:** Update only the affected route segment and relevant observations; avoid claiming the entire district is safe.
- **Persistence / QA:** Persist obstruction IDs, clearance work, hazard confidence, and route version. Test weather/renewed obstruction and stale map data.
- **Dependencies / status:** Navigation, world objects, local threat. PROPOSED; not MVP.

### SQ-004 — The Quiet Generator

- **Purpose:** Explore the trade-off between power, noise, fuel, and local safety.
- **Trigger / prerequisites:** A generator or powered service exists but is unavailable, noisy, damaged, or fuel-limited.
- **Scenario / actors:** Requires a placed device/service and credible owner or user.
- **Approaches / objectives:** Diagnose, repair, relocate if supported, ration operating hours, negotiate fuel, or leave it off.
- **Resolution:** Service restored within a defined capacity, partially stabilized, deliberately shut down, or irreparable with available resources.
- **Consequences:** Power availability and local noise exposure change only within the device's actual radius/capacity.
- **Persistence / QA:** Save device condition, fuel, repair stage, operating policy, and noise state. Test reload and no-fuel fallback.
- **Dependencies / status:** Repair, fuel, power consumer, noise/threat model. PROPOSED; not MVP.

### SQ-005 — A Patient's Choice

- **Purpose:** Present a care problem with constrained resources and patient agency.
- **Trigger / prerequisites:** An injured person is present, their condition is known to an appropriate observer, and a plausible care option exists.
- **Scenario / actors:** Requires a patient role and available caregiver or supplies; no guaranteed doctor.
- **Approaches / objectives:** Provide supplies, arrange transport, seek qualified help, assist with basic care where supported, or respect refusal.
- **Resolution:** Care delivered, stabilized but unresolved, transferred, declined by patient, worsened, or unavailable.
- **Consequences:** Patient state and consumed supplies update; no guaranteed cure or arbitrary death timer.
- **Persistence / QA:** Save injury state, care plan, consent/refusal, provider capacity, and treatment progress. Test caregiver absence and save/load.
- **Dependencies / status:** Health/injury, inventory, optional dialogue. PROPOSED; full care systems outside MVP.

### SQ-006 — Seeds for the Next Season

- **Purpose:** Connect food security to planning and seasonal timing.
- **Trigger / prerequisites:** A credible grower or settlement has a seed shortage or a viable plot requiring seed.
- **Scenario / actors:** Requires compatible climate/season and a usable plot; crop specifics remain subject to agriculture design.
- **Approaches / objectives:** Find seeds, trade for them, protect existing stock, share a smaller quantity, or decline.
- **Resolution:** Enough seed secured, partial planting enabled, alternative food plan chosen, or opportunity missed.
- **Consequences:** Seed inventory and planting eligibility update; do not promise a harvest before the crop cycle supports it.
- **Persistence / QA:** Save seed type/quantity, storage condition, plot ID, season, and planting state. Test duplicate transfer and season transition.
- **Dependencies / status:** Inventory, agriculture, calendar, storage. PROPOSED; not MVP.

### SQ-007 — Terms of Exchange

- **Purpose:** Create a negotiation task where both sides have constraints.
- **Trigger / prerequisites:** Two parties have a specific unmet need and a feasible exchange or service agreement.
- **Scenario / actors:** Requires both parties to exist and be available; proposed faction dossiers are optional references, not guaranteed participants.
- **Approaches / objectives:** Broker a trade, offer substitute goods, arrange staged delivery, request collateral, walk away, or expose a misleading claim with evidence.
- **Resolution:** Agreement fulfilled, partially fulfilled, breached, renegotiated, or refused.
- **Consequences:** Record terms, goods, obligations, and evidence; do not create a universal reputation score as a shortcut.
- **Persistence / QA:** Save agreement ID/version, parties, terms, duration, delivery, breach, and provenance. Test party death/absence and partial delivery.
- **Dependencies / status:** Trade, dialogue, optional relationship/obligation dimensions. PROPOSED; not MVP.

### SQ-008 — A Signal Worth Following

- **Purpose:** Offer optional exploration through an uncertain information lead.
- **Trigger / prerequisites:** Player obtains a traceable signal, note, map mark, or report that plausibly points to a location.
- **Scenario / actors:** Must be discoverable in the current scenario; signal source and reliability are explicit.
- **Approaches / objectives:** Investigate directly, verify through another source, record it for later, ask a knowledgeable contact, or ignore it.
- **Resolution:** Lead confirmed, partly verified, disproved, inaccessible, or left unresolved.
- **Consequences:** Add knowledge with provenance; a rumor never becomes fact merely because the player found it.
- **Persistence / QA:** Save source ID, confidence, evidence, discovery time, and knowledge recipients. Test contradictory sources and repeated discovery.
- **Dependencies / status:** Exploration, journal/knowledge record, optional dialogue. PROPOSED; not MVP.

### SQ-009 — The Watch That Did Not Return

- **Purpose:** Explore uncertainty around an absent patrol without equating absence with death.
- **Trigger / prerequisites:** A scheduled or reported watch/patrol misses a credible check-in and the last known location is recorded.
- **Scenario / actors:** Requires a patrol record and a plausible contact method or trail.
- **Approaches / objectives:** Search last known area, question witnesses, inspect signs, send a capable search party if supported, or wait for further evidence.
- **Resolution:** Patrol returns, location found, partial explanation, confirmed death only with evidence, or unresolved disappearance.
- **Consequences:** Security coverage and knowledge state change; missing and dead remain distinct.
- **Persistence / QA:** Save patrol assignment, members, last contact, evidence, and confirmation level. Test one member returning and others unaccounted for.
- **Dependencies / status:** Character presence, patrol/task system, information provenance. PROPOSED; not MVP.

### SQ-010 — A Door Between Neighbors

- **Purpose:** Resolve a local access dispute through practical compromise.
- **Trigger / prerequisites:** Two credible users contest access to a bounded entrance, room, service, or route.
- **Scenario / actors:** Requires both claims and a verifiable access condition; avoid inventing a villain.
- **Approaches / objectives:** Gather evidence, propose schedules, repair an alternative entrance, mediate, support one claim, or withdraw.
- **Resolution:** Shared access, time-limited arrangement, one claim upheld, dispute deferred, or unresolved conflict.
- **Consequences:** Access rules and explicit obligations update; social response is tied to the parties' stated interests.
- **Persistence / QA:** Save claims, evidence, access policy, parties, review trigger, and agreement status. Test absent claimant and later contradiction.
- **Dependencies / status:** Access control, dialogue, optional relationship state. PROPOSED; not MVP.

### SQ-011 — The Workbench Ledger

- **Purpose:** Make repair capacity and scarce parts meaningful through an optional workshop task.
- **Trigger / prerequisites:** A workbench has a recorded backlog or a repairable item is needed by a credible user.
- **Scenario / actors:** Requires workbench, item condition, and feasible parts/tools.
- **Approaches / objectives:** Repair the priority item, source missing parts, reprioritize jobs with consent, teach/assign a helper if supported, or leave the queue.
- **Resolution:** Item repaired, partially repaired, queue reprioritized, or job impossible with available parts.
- **Consequences:** Item condition, parts, and work order update; no free crafting output.
- **Persistence / QA:** Save work-order ID, item ID, condition, parts consumed, worker assignment, and completion. Test interrupted repair and reload.
- **Dependencies / status:** Repair/crafting, inventory, task assignment. PROPOSED; not MVP.

### SQ-012 — A Promise in Writing

- **Purpose:** Give a promise a clear owner, scope, and verifiable fulfillment condition.
- **Trigger / prerequisites:** Player or NPC makes a concrete commitment that can be recorded and later checked.
- **Scenario / actors:** Requires identifiable parties and a feasible promise; avoid vague promises that cannot be evaluated.
- **Approaches / objectives:** Fulfill, renegotiate before breach, transfer only with consent, disclose inability, or break the promise.
- **Resolution:** Fulfilled, renegotiated, explicitly released, breached, or invalidated by changed circumstances.
- **Consequences:** Record the promise and evidence; reactions are individual and proportionate, not an automatic global reputation penalty.
- **Persistence / QA:** Save parties, exact terms, deadline/condition, consent, evidence, and closure state. Test party death and role transfer.
- **Dependencies / status:** Obligation record, dialogue, character state. PROPOSED; not MVP.

### SQ-013 — The Last Safe Crossing

- **Purpose:** Explore travel planning when weather or environmental conditions alter a route.
- **Trigger / prerequisites:** A known crossing becomes risky or unavailable under an actual weather/environment state.
- **Scenario / actors:** Requires a mapped crossing and at least one plausible alternative or mitigation.
- **Approaches / objectives:** Wait for conditions to change, prepare equipment, find a detour, escort a traveler, or cancel travel.
- **Resolution:** Crossing completed under defined conditions, detour used, trip postponed, or route closed.
- **Consequences:** Update local route condition and travel cost; do not create a new global weather rule.
- **Persistence / QA:** Save weather snapshot, route state, crossing attempt, and observed hazard. Test condition change during absence.
- **Dependencies / status:** Weather, navigation, traversal. PROPOSED; not MVP.

### SQ-014 — A Familiar Voice

- **Purpose:** Support a personal story built around uncertain recognition and memory.
- **Trigger / prerequisites:** A character encounters a credible voice, object, record, or report associated with someone they may know.
- **Scenario / actors:** Requires an established character memory or evidence source; no new biography is canonized by this card.
- **Approaches / objectives:** Verify identity, preserve evidence, contact a source, share cautiously, or avoid involvement.
- **Resolution:** Identity supported, disproved, unresolved, or deliberately kept private.
- **Consequences:** Update only the relevant character knowledge/memory and relationship context; never fabricate a reunion.
- **Persistence / QA:** Save evidence provenance, who learned what, confidence, and consent-sensitive disclosure. Test character death/absence and contradictory evidence.
- **Dependencies / status:** Character memory, knowledge provenance, optional dialogue. PROPOSED; not MVP.

### SQ-015 — The Price of Quiet

- **Purpose:** Make noise reduction a meaningful local safety choice.
- **Trigger / prerequisites:** A functioning activity or object creates measurable noise near a place where noise has consequences.
- **Scenario / actors:** Requires an actual noise source and valid threat response model.
- **Approaches / objectives:** Shut down, repair, move, schedule, mask, or accept the risk; each option must be supported by systems.
- **Resolution:** Noise reduced, shifted in time/location, or knowingly maintained.
- **Consequences:** Apply threat response only if the underlying AI can perceive and react; never spawn enemies solely to dramatize the quest.
- **Persistence / QA:** Save source state, operating schedule, and resulting threat observations. Test no-threat conditions and reload idempotency.
- **Dependencies / status:** Audio/noise propagation, zombie perception, device state. PROPOSED; not MVP.

### SQ-016 — What Remains

- **Purpose:** Offer a reflective recovery task after a confirmed loss without turning grief into a reward loop.
- **Trigger / prerequisites:** A death or loss is confirmed through valid evidence and a relevant survivor has a credible reason to preserve an item or record.
- **Scenario / actors:** Requires confirmed event provenance and an available consenting participant.
- **Approaches / objectives:** Recover a keepsake, preserve a record, return an item, leave the site undisturbed, or decline.
- **Resolution:** Item preserved, partial record recovered, site inaccessible, or no action taken.
- **Consequences:** Personal memory/record may update; no universal morale buff or mandatory memorial ceremony.
- **Persistence / QA:** Save source event ID, item custody, consent, recipient, and memory record. Test duplicate item, uncertain death, and absent recipient.
- **Dependencies / status:** Character memory, inventory, confirmed event record. PROPOSED; not MVP.

## 5. Dynamic event catalog

The following 16 event patterns are proposed. A pattern may instantiate only when its trigger and eligibility checks pass. It must not be scheduled simply to maintain a target number of events.

### DE-001 — Local Shelter Distress

- **Purpose:** Surface a shelter's actual safety problem as an optional opportunity.
- **Trigger:** A shelter condition crosses a defined risk threshold or a credible distress report is received.
- **Eligibility:** Shelter exists; report source is plausible; player has access to relevant information.
- **Lifecycle:** Detected → verified/unverified → opportunity offered → mitigated, worsened, withdrawn, or expired.
- **Player response:** Inspect, assist, share supplies, suggest relocation, delegate if supported, or ignore.
- **Consequences:** Bounded shelter condition and occupant state; no assumed mass casualty.
- **Persistence / anti-repeat:** Shelter/event IDs, source, hazard, interventions, outcome; suppress duplicate alerts for the same unresolved cause.
- **QA / dependencies:** Test false report, inaccessible shelter, occupant departure, save/load. Shelter and information systems. PROPOSED; not MVP.

### DE-002 — Route Disruption

- **Purpose:** Reflect a real obstruction or hazard affecting travel.
- **Trigger:** An obstruction, structural failure, local threat, or environmental condition changes a route segment.
- **Eligibility:** Route is known or discoverable; impact is physically plausible.
- **Lifecycle:** Clear → degraded/blocked → observed → bypassed/repaired/cleared or naturally resolved.
- **Player response:** Detour, clear, mark, wait, or use another travel method if supported.
- **Consequences:** Update only the affected segment, travel cost, and observations.
- **Persistence / anti-repeat:** Route segment version and obstruction cause; no repeated event for unchanged obstruction.
- **QA / dependencies:** Test alternate route, renewed blockage, stale observations, and reload. Navigation/world objects. PROPOSED; not MVP.

### DE-003 — Unconfirmed Patrol

- **Purpose:** Represent uncertainty after a patrol misses a check-in.
- **Trigger:** A patrol's expected contact condition is missed.
- **Eligibility:** A real patrol assignment and last-known state exist.
- **Lifecycle:** Check-in due → overdue → search/late return/confirmed loss/unresolved.
- **Player response:** Search, ask for reports, reassign coverage, wait, or do nothing.
- **Consequences:** Security coverage may be reduced; death is recorded only with evidence.
- **Persistence / anti-repeat:** Patrol ID, members, check-in, evidence, confirmation state. Suppress duplicate alerts for the same patrol window.
- **QA / dependencies:** Test partial return, no communication coverage, and conflicting witness reports. Task/patrol and character state. PROPOSED; not MVP.

### DE-004 — Local Zombie Pressure

- **Purpose:** Make local threat reflect established zombie behavior and world conditions.
- **Trigger:** Existing zombies accumulate, migrate within supported rules, or respond to real sound/visibility stimuli.
- **Eligibility:** Valid local threat entities and perception/navigation state exist.
- **Lifecycle:** Observed → pressure increases/decreases → avoided, dispersed, contained, or encounter resolved.
- **Player response:** Avoid, hide, reduce noise, defend, lure only if supported, or leave.
- **Consequences:** Local threat and affected access update; no arbitrary wave spawn.
- **Persistence / anti-repeat:** Entity/threat state and cause; event notification cooldown does not reset the underlying threat.
- **QA / dependencies:** Validate sight/sound, occlusion, pathing, and no-spawn-from-notification. Zombie AI. PROPOSED; outside MVP as a dynamic event system.

### DE-005 — Weather Window

- **Purpose:** Turn an actual weather change into a contextual opportunity or constraint.
- **Trigger:** Weather crosses a relevant threshold affecting visibility, travel, temperature, or exposed activity.
- **Eligibility:** The affected activity/route/location exists and the weather model supports the effect.
- **Lifecycle:** Forecast/observed → active window → eased/ended.
- **Player response:** Travel, shelter, change schedule/equipment, or ignore.
- **Consequences:** Apply only already-defined weather effects; no bespoke disease or survival mechanic.
- **Persistence / anti-repeat:** Weather state is owned by weather simulation; event record stores notification and player response only.
- **QA / dependencies:** Test threshold boundaries, time passage, and event after load. Weather/time systems. PROPOSED; not MVP.

### DE-006 — Resource Shortfall

- **Purpose:** Expose a measurable mismatch between local need and available stock.
- **Trigger:** A tracked resource falls below a defined reserve relative to actual consumption/commitments.
- **Eligibility:** Stock and demand records are valid; a credible response exists.
- **Lifecycle:** Shortfall detected → alternatives considered → replenished, rationed, substituted, or unresolved.
- **Player response:** Deliver, trade, reduce use, reassign stock with authority, or decline.
- **Consequences:** Update inventory/commitments and service capacity; avoid instant starvation or arbitrary morale penalties.
- **Persistence / anti-repeat:** Resource ledger, threshold crossing, response, and next evaluation condition. Do not re-alert every tick.
- **QA / dependencies:** Test reserved stock, concurrent consumption, and duplicate transfer. Inventory/economy. PROPOSED; not MVP.

### DE-007 — Equipment Failure

- **Purpose:** Surface wear or damage on a device that matters to current operations.
- **Trigger:** Device condition reaches a failure band or a supported component fails.
- **Eligibility:** Device exists, has a real owner/user, and failure is supported by its condition model.
- **Lifecycle:** Degraded → failure detected → repaired, bypassed, replaced, or left inactive.
- **Player response:** Repair, source parts, switch to backup, reduce use, or abandon service.
- **Consequences:** Device/service capacity changes within its defined limits.
- **Persistence / anti-repeat:** Device ID, condition, failure cause, repair state. Suppress repeat while unresolved.
- **QA / dependencies:** Test partial repair, missing parts, and save/load. Device condition/repair. PROPOSED; not MVP.

### DE-008 — Medical Capacity Pressure

- **Purpose:** Represent a real bottleneck in available care.
- **Trigger:** Valid care demand exceeds available staff, supplies, or capacity.
- **Eligibility:** Patients and provider capacity are tracked; no invented diagnosis.
- **Lifecycle:** Capacity pressure → triage/alternative care → eased or unresolved.
- **Player response:** Supply materials, arrange transfer, defer non-urgent work, or respect patient choice.
- **Consequences:** Care queue and resource use change; no automatic death event.
- **Persistence / anti-repeat:** Patient/service IDs, capacity snapshot, decisions, and outcomes. Avoid repeating for the same unchanged queue.
- **QA / dependencies:** Test provider absence, consent, and competing requests. Health/service systems. PROPOSED; not MVP.

### DE-009 — Crop or Food Loss

- **Purpose:** Make environmental or operational crop loss legible and actionable.
- **Trigger:** A planted crop or stored food is actually affected by supported weather, pest, damage, or storage conditions.
- **Eligibility:** Relevant crop/stock exists; cause is supported by the simulation.
- **Lifecycle:** Risk observed → damage confirmed → mitigated, harvested early, lost, or replaced.
- **Player response:** Protect, harvest, repair storage, redistribute stock, or accept loss.
- **Consequences:** Update actual yield/stock, not abstract community prosperity.
- **Persistence / anti-repeat:** Plot/batch ID, cause, affected quantity, intervention. One event per causal episode.
- **QA / dependencies:** Test season changes, storage state, and partial damage. Agriculture/storage. PROPOSED; not MVP.

### DE-010 — Traveler or Small Group Arrival

- **Purpose:** Introduce a plausible new contact without guaranteeing recruitment or safety.
- **Trigger:** A traveler/group reaches a location through a valid route and travel outcome.
- **Eligibility:** Their origin, route, survival, and destination intention are coherent.
- **Lifecycle:** Approaching → observed → contact/avoidance → accepted, refused, departed, or unresolved.
- **Player response:** Talk, trade, offer temporary shelter, refuse entry, observe, or avoid.
- **Consequences:** Population/location changes only if people actually remain; claims are attributed to speakers.
- **Persistence / anti-repeat:** Traveler group ID, route, members, needs, terms, and disposition. Prevent duplicate arrival.
- **QA / dependencies:** Test capacity, refusal, hostile/neutral uncertainty, and route interruption. Character/world population. PROPOSED; not MVP.

### DE-011 — Internal Disagreement

- **Purpose:** Surface a specific conflict over a real decision or scarce resource.
- **Trigger:** Two or more actors hold incompatible claims with evidence or a concrete stake.
- **Eligibility:** Parties are present or can communicate; conflict has a bounded subject.
- **Lifecycle:** Disagreement emerges → parties state positions → resolved, deferred, escalated, or abandoned.
- **Player response:** Mediate, gather evidence, propose compromise, support a position, or stay out.
- **Consequences:** Record agreement/access/obligation changes; do not create a generic unrest meter.
- **Persistence / anti-repeat:** Conflict ID, claims, evidence, participants, terms, and review state. Reopen only on new evidence or changed conditions.
- **QA / dependencies:** Test party absence/death and non-player resolution. Dialogue/obligation/access. PROPOSED; not MVP.

### DE-012 — Caravan or Supply Movement

- **Purpose:** Reflect a real movement of goods/people and its changing risk.
- **Trigger:** A planned or ongoing caravan/trade movement reaches a route checkpoint or encounters a supported disruption.
- **Eligibility:** Movement record, cargo, participants, and route exist.
- **Lifecycle:** Planned → departed → checkpoint/disruption → delivered, delayed, diverted, lost, or cancelled.
- **Player response:** Escort, provide route information, trade, wait, negotiate, or decline involvement.
- **Consequences:** Update custody and location only from confirmed movement outcomes.
- **Persistence / anti-repeat:** Caravan ID, manifest, custody, route version, members, and event history. Never duplicate cargo.
- **QA / dependencies:** Test partial arrival, ambush only if simulation produces it, and save/load. Trade/travel/task systems. PROPOSED; not MVP.

### DE-013 — Local Infrastructure Outage

- **Purpose:** Connect a service outage to a real infrastructure dependency.
- **Trigger:** A supported power, water, access, or communication dependency fails.
- **Eligibility:** Service node and dependent consumers are recorded.
- **Lifecycle:** Outage → diagnosis → workaround/repair/recovery.
- **Player response:** Inspect, repair, ration, isolate, use an alternative, or wait.
- **Consequences:** Affect only dependent services within their actual coverage.
- **Persistence / anti-repeat:** Infrastructure node, failure cause, dependent set, repair state. One event per outage episode.
- **QA / dependencies:** Test dependency graph, partial recovery, and circular failure protection. Infrastructure/persistence. PROPOSED; not MVP.

### DE-014 — Evidence Contradiction

- **Purpose:** Allow two plausible accounts to conflict without forcing a single immediate answer.
- **Trigger:** A newly discovered source conflicts with a previously recorded claim or report.
- **Eligibility:** Both sources have provenance and refer to the same bounded subject.
- **Lifecycle:** Conflict detected → attribution/verification → reconciled, unresolved, or source discredited.
- **Player response:** Compare, investigate, ask source, record uncertainty, or ignore.
- **Consequences:** Update knowledge confidence and recipients; do not rewrite Truth Ledger facts automatically.
- **Persistence / anti-repeat:** Source IDs, claim IDs, contradiction link, confidence, and discovery order. Re-evaluate only on new evidence.
- **QA / dependencies:** Test rumor vs fact, false attribution, and save/load. Knowledge/provenance/journal. PROPOSED; not MVP.

### DE-015 — Boundary or Access Change

- **Purpose:** Represent a local change in who can safely or legitimately use a bounded area.
- **Trigger:** A recorded agreement, hazard, occupancy change, repair, or security decision changes access.
- **Eligibility:** Area and access policy exist; the authority/claim is traceable.
- **Lifecycle:** Change proposed/observed → communicated → accepted, contested, or ignored.
- **Player response:** Request access, negotiate, find an alternative, contest with evidence, or avoid.
- **Consequences:** Update only the specified access rule and affected routes/services.
- **Persistence / anti-repeat:** Area ID, policy version, parties, cause, and effective condition. Suppress duplicate notices.
- **QA / dependencies:** Test conflicting claims, absent authority, and stale route map. Access/navigation. PROPOSED; not MVP.

### DE-016 — Consequence Comes Due

- **Purpose:** Let an earlier player/NPC decision produce a later, causally connected result.
- **Trigger:** A recorded promise, shipment, repair, delegation, warning, or unresolved hazard reaches its defined check condition.
- **Eligibility:** The source decision and its conditions still exist; no duplicate consequence has been applied.
- **Lifecycle:** Due → verified → fulfilled, delayed, breached, invalidated, or unresolved.
- **Player response:** Respond, renegotiate, investigate, accept consequence, or remain absent.
- **Consequences:** Apply the original decision's bounded, predeclared consequence; never invent a harsher penalty after the fact.
- **Persistence / anti-repeat:** Source decision ID/version, due condition, evidence, applied-effect key, and outcome. Idempotent by source decision.
- **QA / dependencies:** Test time passage, actor death, condition invalidation, repeated load, and no double application. Quest/world persistence. PROPOSED; not MVP.

## 6. Dynamic event runtime model

The catalog defines content semantics, not an approved scheduler implementation. Systems design must validate performance, determinism, and save compatibility before implementation.

### 6.1 Evaluation pipeline

1. **Observe:** Read authoritative state changes or scheduled low-frequency checks; avoid polling every event every frame.
2. **Trigger:** Identify a causal condition that actually occurred.
3. **Eligibility:** Check scenario, region, time, weather, access, actors, resources, knowledge, and required systems.
4. **Select:** Resolve priority and weights among eligible candidates. Weights may choose between plausible candidates; they must not manufacture eligibility.
5. **Instantiate:** Create one event instance with stable ID, source-cause reference, version, and initial state.
6. **Present:** Notify the player only when they can plausibly perceive or learn about it.
7. **Progress:** Advance from real world-state changes, player actions, NPC actions, and elapsed time where appropriate.
8. **Resolve / expire:** Commit a bounded outcome or close the event with an explicit reason.
9. **Persist:** Store the event state and idempotent world deltas.
10. **Audit:** Retain enough event history to debug continuity and prevent duplicate consequences.

### 6.2 Eligibility and weighting

- Eligibility is a hard gate; weighting is a preference among eligible candidates.
- A high weight must never bypass missing actors, impossible geography, absent resources, invalid scenario tags, or unsupported mechanics.
- Prefer cause-based priority (immediate safety, expiring opportunity, routine need) over arbitrary urgency.
- Avoid a global event quota. Quiet periods are valid world behavior.
- Use per-cause and per-location cooldowns, not one global timer that suppresses unrelated events.
- Avoid selecting the same event family repeatedly when alternatives are equally plausible.
- Do not let notification cooldown alter the underlying simulation state.

### 6.3 Lifecycle and expiry

Every event must define:
- Start condition and initial state.
- Progression conditions and owner system.
- Interruption and re-entry behavior.
- Escalation/de-escalation conditions, if any.
- Resolution conditions and outcome mapping.
- Expiry condition and reason.
- What happens if the player is absent or does nothing.
- What happens if a participant dies, leaves, changes role, or becomes unavailable.
- What is recorded in event history and Save.

Expiry must be causal. Examples include a traveler leaving, a weather window ending, a shipment being delivered elsewhere, or the only repairable object being destroyed. Do not expire a request merely because the player did not accept it immediately.

### 6.4 Event chains

- Chains must have explicit parent/child IDs and causal dependencies.
- A child event may only become eligible when its parent outcome and world conditions allow it.
- A chain must have stop conditions and must not become an endless escalation loop.
- Do not make every local event secretly lead to a main-story reveal.
- Branches may converge only when the resulting world state genuinely supports convergence.
- A failed, declined, or ignored event must not silently generate the same request again under a new ID.

### 6.5 Off-screen world updates

The GDD permits a living world and regional change, but the runtime must remain proportionate to the active build and target hardware.

- Outside the active area, use coarse, deterministic, event-driven summaries only when the relevant full-game systems are approved.
- Do not simulate every distant NPC, zombie, item, or movement in real time.
- Do not add Chunk Streaming, procedural city generation, distant simulation, or large-scale population simulation to MVP 0.1.
- Off-screen outcomes must have a plausible source and bounded uncertainty; do not claim detailed witnessed facts without evidence.
- When an area becomes active, reconcile the summary with persistent local state without duplicating resources, actors, or events.

## 7. Player freedom and fairness requirements

- No side quest may be a hidden prerequisite for the main story unless a separate, explicit product decision approves it.
- A player must be able to ignore most requests without constant reminder spam.
- The world may continue without the player, but non-intervention consequences must be proportionate and communicated only through plausible information channels.
- Do not frame refusal as moral failure by default.
- Do not punish players for failing to know information they could not reasonably discover.
- Do not make a quest's advertised reward depend on an undisclosed condition.
- If an actor is unavailable, use a credible substitute only if the scenario supports it; otherwise invalidate or reframe the content.
- Delegation is available only if the actual task/agent system supports it. Never simulate success from an untracked assignment.
- Combat is one possible approach, not the default resolution.
- A request can be important to its participants without being important to the entire world.

## 8. Character, faction, and knowledge integrity

- Use stable character and faction IDs from their authoritative catalogs when those entities are approved and present.
- Proposed faction names and leader concepts in `FACTION_DOSSIERS.md` must not be treated as guaranteed scenario content.
- A character marked missing is not dead. Death requires confirmation.
- Role transfer does not automatically transfer personal memory, trust, or every obligation.
- Each report identifies its source and confidence. Distinguish OBSERVED, RECORDED, REPORTED, INFERRED, BELIEVED, RUMOR, CLAIMED, UNKNOWN, and CANON FACT according to the dialogue and truth-ledger standards.
- A dynamic event does not create historical truth by occurring. It creates a recorded occurrence with a source and state.
- Never resolve a contradiction by silently selecting the most convenient version.

## 9. Save, versioning, and technical handoff

### 9.1 Minimum persistent state

For each active or resolved SQ:
- Quest ID, content version, state, scenario compatibility, start source, accepted/declined status.
- Objective states and completed steps.
- Participants and their presence/role snapshots where required.
- Choice/outcome IDs and world-state deltas already applied.
- Item/resource transfers and custody.
- Expiry/abandonment reason and timestamps in game-time terms.
- Parent/child links and related information records.

For each DE:
- Event instance ID, event definition ID/version, source cause ID.
- Region/location and time context.
- Eligibility snapshot and participants.
- Lifecycle state, progression facts, and resolution/expiry reason.
- Player awareness and notification state, separately from objective world state.
- Applied-effect keys and world-state deltas.
- Parent/child chain references and cooldown/recurrence state.

### 9.2 Integrity rules

- Effects must be idempotent: loading or reprocessing an event cannot grant resources twice or apply the same consequence twice.
- Persist stable IDs and versions; do not use display strings as keys.
- Use authoritative owner systems for inventory, health, access, weather, character presence, and world state.
- Content systems request changes; owner systems validate and commit them.
- Save data must fail safely when a content version is unsupported; migration must be explicit and tested.
- Retired content IDs remain reserved.
- A saved event must not resume with an actor, route, or item that no longer exists without a defined invalidation path.
- Event history should support debugging without becoming an unbounded log; retention policy is an engineering decision.

### 9.3 Illustrative neutral record

```yaml
content_id: DE_SAMPLE_001
version: 1
status: PROPOSED
canon_level: PROPOSED
source_cause_id: null
scenario_tags: []
region_id: null
trigger:
  condition_id: null
eligibility:
  required_actors: []
  required_resources: []
  required_world_states: []
lifecycle:
  state: eligible
  expiry_condition: null
player_awareness:
  state: unknown
outcomes: []
effects:
  owner_system: null
  idempotency_key: null
persistence:
  save_required: true
  resume_policy: revalidate
anti_repeat:
  cooldown_scope: cause
  recurrence_limit: null
dependencies: []
mvp_0_1: excluded
canon_approval: none
```

This is a design illustration only. It is not an approved runtime schema. Engineering must align it with the actual save architecture and authoritative state owners before implementation.

## 10. Scenario compatibility and content substitution

Each record must state whether it is:
- **Required:** The scenario cannot instantiate the card without this exact dependency.
- **Optional:** The card may instantiate if the dependency exists.
- **Substitutable:** A role or object can be replaced by a scenario-approved equivalent without changing the meaning.
- **Excluded:** The card is unavailable in this scenario.

Substitution rules:
- Replace roles by function, not by arbitrary named character.
- Never create a faction solely to satisfy a quest card.
- Never move an event to a different district family if its geography or resources no longer make sense.
- If a prerequisite is absent, skip the card; do not fabricate a substitute event.
- A scenario's starting population, relationships, and local history remain authoritative over generic catalog assumptions.

## 11. Anti-repetition and pacing

- Track event family, causal source, location, participants, and recent player exposure.
- Suppress identical unresolved prompts.
- Vary presentation only when the underlying state supports it; cosmetic text variation must not imply a different event.
- Use cooldowns to prevent notification spam, not to force an event into existence after a timer.
- Respect quiet periods and player focus during combat, stealth, menus, dialogue, and critical traversal.
- Avoid clustering multiple urgent requests around the player unless the world state genuinely supports simultaneous pressure.
- Repeatable activities require a clear repeat rationale, changed state, and non-exploitable reward rules.
- Do not respawn unique lost cargo, evidence, people, or one-time rewards.

## 12. QA and acceptance framework

### 12.1 Content-level acceptance

A card is ready for implementation review only when:
- Its player-facing purpose is clear.
- Trigger and eligibility are testable.
- All participants and information sources are plausible.
- Approaches have distinct costs and are actually supported.
- Refusal, delay, failure, absence, death, and expiry are handled.
- Consequences are bounded and owned by explicit systems.
- Canon status and MVP exclusion are visible.
- IDs, localization keys, and save fields are complete.

### 12.2 Runtime and continuity tests

- Trigger fires only when its causal condition exists.
- Ineligible cards never instantiate.
- No duplicate event or reward after save/load.
- Repeated evaluation is deterministic where required.
- Actor death, absence, role transfer, and return are handled.
- Route closure, item loss, resource depletion, and service outage invalidate or adapt content correctly.
- Time/weather changes do not bypass prerequisites.
- Player refusal and non-intervention produce fair, bounded results.
- Conflicting information retains provenance.
- Event chains terminate and do not recursively reproduce themselves.
- Off-screen summaries reconcile without duplication.
- Localization, Persian RTL, controller navigation, subtitles, and accessibility are validated in context when content is implemented.

### 12.3 Performance and scale tests

- No per-frame evaluation of the full catalog.
- Event evaluation is bounded and profiled on target hardware.
- Inactive regions do not require full actor simulation.
- Event queues have defined limits and cleanup rules.
- Save size and load time remain measured as content volume grows.
- Stress tests include simultaneous eligible candidates, not only one event at a time.

### 12.4 Example acceptance matrix

| Test dimension | Required coverage |
|---|---|
| Scenario | Every supported scenario tag and excluded dependency |
| Player choice | Accept, decline, delay, abandon, partial, alternate approach |
| Actors | Present, busy, away, missing, confirmed dead, role changed |
| World | Route open/blocked, resource available/depleted, threat low/high, weather changed |
| Knowledge | Witnessed, recorded, reported, rumor, contradiction, unknown |
| Persistence | Before start, active, mid-step, resolved, expired, reload/recovery |
| Exploit | Duplicate reward, duplicate cargo, repeated notification, event-chain loop |
| Performance | Catalog size, concurrent candidates, inactive-region update |

## 13. Relationship to existing AFTER ZERO documents

- `GDD.md`: establishes that full-game content combines authored side stories with world-state-driven opportunities and events.
- `MVP.md`: controls the first playable slice and overrides any broader content ambition.
- `DECISIONS.md`: records approved product/technical decisions; this catalog cannot amend them.
- `NARRATIVE_CONTENT_BIBLE.md`: governs narrative purpose, world-derived events, knowledge, and content status.
- `WORLD_TIMELINE_TRUTH_LEDGER.md`: governs historical facts, unknowns, event dating, and information certainty.
- `WORLD_DISTRICT_BIBLE.md`: governs district families, geography, regional identity, and bounded local change.
- `FACTION_DOSSIERS.md`: supplies proposed faction concepts only; no faction is guaranteed to exist in every scenario.
- `CHARACTER_BIBLE.md`: governs character identity, presence, death, memory, and role continuity.
- `MAIN_NARRATIVE_OUTLINE.md`: governs proposed macro narrative and main-story integration.
- `MAIN_QUEST_CATALOG.md`: governs authored main quests and their dependencies.
- `DIALOGUE_CONVERSATION_BIBLE.md`: governs dialogue, knowledge provenance, voice, and conversation continuity.
- This catalog governs proposed side-quest and dynamic-event content patterns only. It does not override any authority above.

## 14. MVP 0.1 exclusion — explicit

The following are excluded from MVP 0.1:
- The 16 side-quest concepts in this document.
- The 16 dynamic-event patterns and their scheduler/lifecycle.
- Multi-stage optional quest chains and persistent social consequences.
- Faction event/reputation/obligation simulation.
- Regional off-screen simulation and event-driven population movement.
- Dynamic caravans, trade networks, crop seasons, medical capacity events, and infrastructure networks unless independently present in the approved MVP specification.
- Event history, rumor investigation, and persistent NPC memory as new MVP systems.
- Any new save schema or migration solely to support this catalog.

The MVP may contain only the minimal interactions and feedback explicitly allowed by `MVP.md`. A future proposal to move any card or system into MVP requires a separate scope review and explicit Product Owner approval.

## 15. Open production questions (delegated unless scope/Canon changes)

### 15.1 Default-scenario content selection

The integrated baseline selects eight side-quest candidates:
- SQ-001 — A Place to Sleep
- SQ-002 — The Missing Load
- SQ-003 — A Clear Passage
- SQ-004 — The Quiet Generator
- SQ-005 — A Patient's Choice
- SQ-007 — Terms of Exchange
- SQ-011 — The Workbench Ledger
- SQ-013 — The Last Safe Crossing

The integrated baseline selects eight dynamic-event families:
- DE-001 — Local Shelter Distress
- DE-002 — Route Disruption
- DE-004 — Local Zombie Pressure
- DE-005 — Weather Window
- DE-006 — Resource Shortfall
- DE-008 — Medical Capacity Pressure
- DE-011 — Internal Disagreement
- DE-016 — Consequence Comes Due

Selection means eligible content, not guaranteed simultaneous activation. A side quest requires a real actor, location, need and feasible player action. An event requires a valid causal world condition. Neither weights nor random rolls may bypass eligibility. Other cards remain optional/alternate content and should not be promoted merely to increase activity volume.

### 15.2 Remaining production gates

- Finalize authored dialogue, scene staging, objective text, localization and accessibility metadata.
- Convert selected cards into exact data records with item quantities, actor capability, service capacity, expiry and durable consequence ownership.
- Tune event evaluation cadence, concurrency caps, cooldowns, history retention and regional scheduling through profiling.
- Validate that repeated events cannot duplicate items, obligations, trust changes or quest rewards.
- Test scenario compatibility, actor absence/death, route/resource invalidation, save/load, off-screen resolution and event-chain termination.
- Ensure player-facing UI communicates source, uncertainty, urgency and expiry without turning the game into a constant alert feed.

These are content authoring, prototype, performance and QA gates. Escalate only if a proposal changes player freedom, objective historical truth, mandatory faction/leadership participation, generational/succession rules or MVP scope.

### 15.3 Selected side-quest resource and transaction contract — Proposed

The eight selected side quests use the following default resource rules. These rules deliberately avoid fixed payments where the story's actual need should determine the transaction.

| Quest | Resource/transaction contract | Prohibited shortcut |
|---|---|---|
| SQ-001 — A Place to Sleep | No mandatory payment. If the chosen solution is a window barricade, use `recipe.shelter.window_barricade`; for door reinforcement use `recipe.shelter.door_reinforcement`. A relocation/negotiation solution consumes only the goods explicitly recorded in its agreement. | Do not require both recipes for one shelter or guarantee every material is nearby. |
| SQ-002 — The Missing Load | Recover only the item IDs and quantities recorded in the source shipment manifest; partial recovery is valid and custody transfers once. | Do not spawn replacement cargo, duplicate a recovered stack or invent a reward crate. |
| SQ-003 — A Clear Passage | The obstruction record defines the required tool, labor and any consumed material. A detour/marking solution may require no item. Update only the affected route segment. | Do not use a generic “clear route” resource cost or mark an entire district safe. |
| SQ-004 — The Quiet Generator | Fuel uses `item.material.fuel` in liters. Device condition, output capacity and consumption rate belong to the generator's own definition; the quest cannot invent a second fuel type or free power. | Do not run the generator without fuel/valid condition or create an unbounded service radius. |
| SQ-005 — A Patient's Choice | Care uses the authoritative Medical/Health treatment job and its valid provider, station and item requirements. Dressings/general medicine may be consumed only when the treatment record calls for them; special infection medicine is never a generic injury reward. | Do not promise a cure, bypass capacity or consume supplies twice. |
| SQ-007 — Terms of Exchange | Every agreement records both parties, exact item IDs/quantities, service terms, delivery stages, deadlines and breach/renegotiation rules. Barter/obligations are the default; no universal currency is assumed. | Do not create value from a hidden reputation score or silently transfer unowned stock. |
| SQ-011 — The Workbench Ledger | A hand-tool repair uses `recipe.repair.hand_tool` (1 metal component + 1 fastener, 90 min, +15 condition) when that is the actual target. Other targets require an existing compatible recipe/work order. | Do not repair beyond the recipe cap or grant free parts/condition. |
| SQ-013 — The Last Safe Crossing | No mandatory item cost. Any required protective gear or route preparation must be justified by the current environment/route state and recorded as an ordinary inventory or work transaction. | Do not create bespoke weather hazards, guarantee a safe crossing or make the alternative route secretly impossible. |

Every transaction must use the shared Item Catalog IDs and the owning system's idempotency contract. A quest may request a transfer or work order; it cannot write inventory, medical, route, weather or service state directly. The above are Proposed defaults and do not authorize any of these systems in MVP 0.1.

### 15.4 Selected dynamic-event payload contracts — Proposed

The selected eight event families use one shared event envelope. The event catalog owns presentation/lifecycle identity only; the originating system remains the single writer for the underlying world state.

**Required event envelope**
- `event_instance_id`, `event_family_id`, `definition_version`, `scenario_id`, `source_cause_id`, `source_system`.
- `location_id` or route-segment ID; affected entity IDs; participant IDs with explicit present/away/missing/dead/unknown state.
- `trigger_fact_id`, source timestamp, evidence/provenance, confidence and current source version.
- `created_world_time`, optional `due_world_time`, optional `expiry_condition`; never invent a deadline when the source has none.
- `player_knowledge_state`, delivery channel, urgency, last-presented time, player response and response timestamp.
- `resolution_state`, owner-system transaction references, applied-effect keys and superseding event ID where applicable.

**Selected-family payload map**

| Family | Trigger fact / required payload | Valid player-facing action | Resolution owner and terminal states |
|---|---|---|---|
| DE-001 Local Shelter Distress | Shelter owner reports a new structural/protection risk, or the building system records a newly crossed safety state; include shelter ID, occupants, damaged component, cause and current protection/access facts. | Inspect, supply a valid repair, assist relocation, report/decline. | Building + Character/Population; mitigated, worsened, withdrawn, expired only when the source condition ceases or occupants leave. |
| DE-002 Route Disruption | Navigation records a route-segment version change to degraded/blocked; include segment ID, obstruction entity/cause, known alternatives, affected destinations and observed/verified status. | Detour, inspect, mark, clear through a valid work order, wait. | Navigation/Infrastructure; bypassed, repaired, cleared, reopened, or unresolved. |
| DE-004 Local Zombie Pressure | Zombie/World Simulation records a real increase or decrease in a known local threat cluster; include entity/cluster references, source stimuli or movement cause, last-known positions, affected route/shelter and confidence. | Avoid, hide, reduce noise, defend, lure only if already supported, or leave. | Zombie AI + World Simulation; dispersed, contained, avoided, encounter ended, or unresolved. The event may never spawn or teleport zombies. |
| DE-005 Weather Window | Environment records a forecast/observed transition that materially changes a currently relevant route, exposed task or visibility condition; include weather state/version, affected area, start/end window and confidence. | Travel, shelter, reschedule, change valid equipment, or ignore. | Environment/Weather; window ended, opportunity used, forecast invalidated, or unresolved. No new damage/exposure rule is created by the event. |
| DE-006 Resource Shortfall | Economy computes a valid coverage band crossing into Scarce/Critical/Unavailable, or a committed reserve becomes insufficient for an actual due demand; include item/resource ID, usable stock, reservations, demand horizon, confidence and valid alternatives. | Deliver, barter, release stock if authorized, ration, substitute if explicitly allowed, or decline. | Economy/Inventory/Service; replenished, rationed, substituted, reserve-authorized, or unresolved. |
| DE-008 Medical Capacity Pressure | Medical owner records a valid patient request with no available treatment slot, or a queue conflict that would delay an urgent case; include case ID, urgency, provider/station availability, consent, wait estimate and alternatives. | Supply a required item, arrange transfer, defer non-urgent care, or respect refusal. | Medical/Health; capacity restored, alternative care accepted, patient declines, case invalidated, or unresolved. No diagnosis or death is invented. |
| DE-011 Internal Disagreement | Community decision owner records two incompatible claims/positions over one concrete decision, resource or access right; include conflict ID, parties, attributed claims/evidence, authority scope, decision deadline only if real, and available mediation routes. | Hear parties, verify evidence, propose compromise, support/decline participation. | Community/Governance; agreement, authorized decision, deferred, withdrawn, escalated under an existing rule, or unresolved. |
| DE-016 Consequence Comes Due | A prior promise, shipment, repair, delegation, warning or hazard record reaches its authored due condition; include source decision ID/version, original terms, due condition, current evidence and prior applied-effect keys. | Respond, renegotiate, investigate, accept consequence, or remain absent. | Original owner system; fulfilled, delayed with a newly agreed condition, breached, invalidated, or unresolved. Consequences remain exactly those declared in the source record. |

**Presentation, scheduling and idempotency defaults**
- The simulation records every valid causal event whether or not the player is nearby. Player-facing presentation requires a credible information channel; no omniscient alert is permitted.
- One unchanged `source_cause_id + event_family_id` produces one active instance. A material source-version change may append a new event version or superseding instance; it must not create parallel duplicates.
- A presentation cooldown suppresses repeat prompts for the same unresolved cause for 6 in-game hours. This cooldown never delays simulation, repair, care, threat, resource or deadline processing.
- The notification surface presents at most one urgent and two ordinary unresolved prompts at once. Excess prompts remain in a FIFO priority queue ordered by urgency, deadline proximity, player relevance and creation time; equal-priority ties use stable event ID order. This is a UI queue limit, not a cap on world events or consequences.
- Urgency is derived from the source owner's explicit severity/deadline facts. Event family alone never assigns urgency.
- Expiry occurs only when the source condition becomes false, the source actor/entity becomes unavailable, or an explicitly authored offer/deadline expires. A dismissed prompt does not expire its underlying event.
- Re-evaluation is idempotent. The event processor records the source version and applied-effect key before acknowledging a committed consequence; save/load must not duplicate inventory, trust, population, route, medical or service changes.
- If source data is missing or contradictory, the event becomes `unverified` or `unresolved`; it must not be completed using inferred facts.

These payloads close the selected event families at the content-contract level. Exact authored scenario instances, dialogue, locations, actor availability and localization strings are separate data-authoring work and must be validated against each scenario manifest.

**Shared event lifecycle invariants**
- Authored named cast references use the stable `CHR_NPC_###` IDs in Character Bible; generated survivors use persistent runtime entity IDs. Display names are never persistent quest/event keys. Location references use stable `district.def.*`, `building.def.*`/`building.inst.*`, `landmark.def.*`/`landmark.inst.*` and `route.def.*`/`route.inst.*` IDs, not localized labels.
- Each event instance has one immutable causal source ID and one idempotency/effect key. Re-evaluation may update eligibility or presentation but cannot create a second instance for the same unresolved cause.
- A notification is not the event itself. Player awareness, notification state and objective world state are separate records.
- Events with no credible player action may resolve off-screen, but the player is informed only through a plausible knowledge path.
- The six-hour cooldown and one-urgent/two-ordinary prompt limit apply only to player-facing presentation. They do not cap world-event simulation, delay consequences or replace scheduler/profiling controls.
- A failed or expired event never manufactures a harsher consequence after the fact; its outcome is bounded by the causal record and owner-system state.


### 15.5 Default-scenario event seed templates — Proposed

این جدول، seedهای قابل‌استفاده در هر سه سناریوی آغازین را مشخص می‌کند؛ هیچ‌کدام رویداد تضمینی یا spawn اجباری نیستند. هر instance فقط از یک علت واقعی و ثبت‌شده در سیستم مالک ساخته می‌شود.

| Event family | Causal eligibility | Actor requirement | Location anchor | Resource / outcome owner |
|---|---|---|---|---|
| DE-001 — Local Shelter Distress | ظرفیت امن سرپناه از حد معتبر عبور کند، آسیب واقعی ایجاد شود یا مسیر دسترسی آن مختل شود | یک یا چند occupant واقعی؛ نام‌دار بودن لازم نیست | `district.def.north_homes` و یک `building.inst.<world_id>.<stable_placement_key>` از archetype خانه/ساختمان جمعی | Building و Economy؛ تعمیر فقط با recipe/مواد واقعی یا تخلیه/انتقال؛ هیچ پناهگاه جدیدی رایگان ظاهر نمی‌شود |
| DE-002 — Route Disruption | یک blocker واقعی، تخریب، آب‌گرفتگی یا خطر ثبت‌شده دسترسی مسیر را تغییر دهد | گزارش‌دهنده یا کاربر مسیر اختیاری؛ بدون actor هم معتبر است | `route.inst.<world_id>.old_bridge` یا `route.inst.<world_id>.south_edge_alternate_crossing` | Building/Environment/Threat علت را می‌نویسند؛ Navigation فقط availability را مشتق می‌کند؛ پاک‌سازی/تعمیر از work order واقعی استفاده می‌کند |
| DE-004 — Local Zombie Pressure | تراکم/فشار واقعی زامبی در اطراف یک مکان شناخته‌شده از آستانه Proposed همان encounter عبور کند | بازمانده یا جامعه‌ای که واقعاً در معرض فشار است | `route.inst.<world_id>.<stable_route_key>` یا `building.inst.<world_id>.<stable_building_key>` دارای ارتباط علّی با encounter | Zombie AI مالک فشار و جابه‌جایی تهدید است؛ بازیکن می‌تواند اجتناب، فریب، مسدودسازی یا درگیری را انتخاب کند؛ پاک‌سازی خودکار ممنوع |
| DE-005 — Weather Window | وضعیت واقعی هوا یک بازه کوتاه امن/مناسب برای کار بیرونی ایجاد کند | کارگر یا گروهی با وظیفه/قابلیت مرتبط؛ بدون کار فعال، رویداد ساخته نشود | `landmark.inst.<world_id>.south_edge_allotment` یا یک `building.inst.<world_id>.<stable_site_key>` واقعی کشاورزی/تأسیسات | Environment مالک پنجره هوا؛ Agriculture/Construction/Logistics مالک کار و نتیجه؛ هیچ محصول یا پاداشی بدون اجرای کار ایجاد نمی‌شود |
| DE-006 — Resource Shortfall | پوشش موجودی قابل‌دسترس برای یک نیاز واقعی به band کمبود برسد | مالک stock یا جامعه/فردی که از کمبود اثر می‌گیرد | `storage.inst.<world_id>.<stable_site_key>` در `district.def.market_ward` یا محل واقعی ثبت‌شده stock | Economy/Storage مالک stock و coverage؛ اقلام باید item ID واقعی داشته باشند؛ انتقال/تجارت/تولید transaction واقعی است |
| DE-008 — Medical Capacity Pressure | یک case درمانی معتبر با ظرفیت پزشک/ایستگاه موجود رقابت کند یا صف درمان واقعی ایجاد شود | بیمار واقعی و provider واجد صلاحیت؛ Mara فقط اگر زنده/در دسترس/واجد صلاحیت باشد | `landmark.inst.<world_id>.local_clinic` یا یک medical-site instance واقعی | Survival/Health مالک case و queue؛ triage بر پایه فوریت/فایده درمان، نه ثروت یا عضویت؛ ابزار و دارو جداگانه از Economy مصرف می‌شوند |
| DE-011 — Internal Disagreement | دو یا چند عضو واقعی بر سر stock، route، labor یا تعهد مشخص موضع متفاوت داشته باشند | حداقل دو actor با موضع/منافع قابل‌ردیابی؛ شخصیت نام‌دار اجباری نیست | `landmark.inst.<world_id>.town_square_civic_hall`, یک `building.inst.<world_id>.<stable_placement_key>` از archetype communal، یا محل واقعی موضوع اختلاف | Community/Faction مالک توافق/تعهد و رابطه نهادی؛ هیچ hidden morality score یا رأی خیالی ساخته نمی‌شود |
| DE-016 — Consequence Comes Due | یک agreement/obligation واقعی به deadline، شرط اجرا، breach یا نتیجه قابل‌بررسی برسد | دقیقاً طرف‌های ثبت‌شده در agreement؛ actor جایگزین فقط با انتقال معتبر مسئولیت | location و asset ثبت‌شده در همان agreement | Community/Faction مالک وضعیت تعهد؛ Economy/Building/Logistics مالک تحویل فیزیکی/خدمت/دارایی؛ fulfillment، renegotiation یا breach باید provenance داشته باشد |

**قواعد seed و idempotency**
- این seedها برای SCN-01/02/03 فقط candidate هستند؛ سناریو manifest می‌تواند هرکدام را `eligible`, `delayed` یا `unavailable` ثبت کند، اما نباید علت یا actor را جعل کند.
- Event instance ID، event family ID و `source_cause_id` سه شناسه جدا هستند. یک علت واحد نباید دو instance فعال از یک خانواده بسازد.
- actor/location دقیق در زمان ساخت instance از world seed و owner system خوانده می‌شود؛ الگوهای stable key در جدول بالا مشخص‌اند و فقط `<world_id>` و کلید placement همان seed resolve می‌شوند. این سند عمداً مختصات یا نام نمایشی ثابت تحمیل نمی‌کند.
- اگر actor واجد صلاحیت، مکان معتبر یا resource واقعی وجود ندارد، رویداد ساخته نمی‌شود یا `unavailable` می‌ماند؛ generic survivor فقط در صورت داشتن skill/knowledge/consent/location معتبر جایگزین می‌شود.
- هر outcome باید به owner system commit شود؛ event presentation یا quest journal حق ایجاد stock، route access، درمان، اعتماد یا مرگ را ندارد.
- رویدادهای بی‌مداخله می‌توانند از طریق همان علت طبیعی resolve شوند، اما هیچ consequence سخت‌تری صرفاً برای تنبیه بازیکن پس از expiry ایجاد نمی‌شود.
## 16. Definition of done

This catalog is ready for a production planning review when:
- Every card has a stable ID and explicit Proposed status.
- Side quests and dynamic events are structurally distinct.
- Triggers, eligibility, outcomes, expiry, and persistence are specified.
- Actor, scenario, truth, and knowledge constraints are explicit.
- Anti-repeat and event-chain safeguards exist.
- Save/load, idempotency, and owner-system responsibilities are defined.
- QA coverage includes player freedom and continuity failures.
- MVP 0.1 remains unchanged.
- No proposed name, event, actor, or historical claim has been silently promoted to Canon.

**Guiding principle: An optional story should feel like something that could happen in this world, whether or not the player chooses to become part of it.**
