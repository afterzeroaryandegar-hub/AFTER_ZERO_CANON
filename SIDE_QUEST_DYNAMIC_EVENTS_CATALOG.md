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

- **Stable ID / Definition Version:** Every SQ/DE definition has a stable ID and a positive integer definition version scoped to that ID. Never derive IDs from translated names or reuse retired IDs.
- **Record Schema Version:** The persisted quest/event lifecycle record schema is a separate version dimension; do not overload definition version, catalog/manifest revision, save-schema version or game build.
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
- **Persistence:** State saved, definition ID/version, separate record-schema version, applied-effect ledger with stable effect IDs and owning-domain references, reward-entry/transaction references, idempotency key, resume behavior, and migration policy. Classify references as required for the selected outcome/physical transaction or optional ancillary dependencies with an explicit deterministic skip/fallback.
- **Scenario compatibility:** Required and excluded scenario tags; substitutions must remain plausible.
- **Anti-repeat:** One-time flag, cooldown, recurrence cap, suppression conditions, and variation strategy.
- **Dependencies / Scope impact:** Required systems and explicit MVP impact.
- **QA acceptance:** State, scenario, actor, save/load, exploit, and player-comprehension tests.
- **Approval:** Named approving authority and decision reference for any Canon or scope change.

**Applied-effect and reference integrity:** The Narrative record is an idempotency/provenance index, not the owner of physical stock, character knowledge, relationships, access or world-state consequences. Each consequence is committed by its owning domain under a stable effect ID and is referenced by the quest/event record. Required references must resolve before a pending outcome or physical reward commits. Optional dialogue, knowledge enrichment, relationship follow-up, presentation or later-content references may be skipped only under their explicit deterministic fallback. If an optional reference becomes unavailable after a physical reward has committed, restore the reward from its authoritative Inventory/Economy transaction and skip only that optional consequence; do not invalidate, revoke, duplicate or roll back the physical reward. A source lot/stock or production/recovery output claim, destination, reward entry and committed transaction remain required integrity references.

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

**Retained as distinct authored side-quest templates:** SQ-002, SQ-004, SQ-009, SQ-015 and SQ-016. The other eleven IDs remain below for traceability but are merged as stated in their disposition notes; they must not be produced as separate authored quests or counted toward the five-template roster.

The 16 IDs below preserve the original brainstorm for traceability. Only the five retained templates identified above are distinct authored side quests; eleven are folded into main-quest approaches or reusable interactions. All remain PROPOSED and outside MVP 0.1.

### SQ-001 — A Place to Sleep

> **Catalog disposition — merged:** FOLDED INTO MQ-01 — shelter inspection/repair is an optional approach or reusable shelter interaction, not a separate authored side quest.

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

> **Catalog disposition — merged:** FOLDED INTO MQ-06 and DE-002 — route clearing is an approach to the route-access thread or a route-state response, not a separate authored side quest.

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

> **Catalog disposition — merged:** FOLDED INTO MQ-07 and DE-008 — patient-care choices are part of the care thread and medical-capacity event.

- **Purpose:** Present a care problem with constrained resources and patient agency.
- **Trigger / prerequisites:** An injured person is present, their condition is known to an appropriate observer, and a plausible care option exists.
- **Scenario / actors:** Requires a patient role and available caregiver or supplies; no guaranteed doctor.
- **Approaches / objectives:** Provide supplies, arrange transport, seek qualified help, assist with basic care where supported, or respect refusal.
- **Resolution:** Care delivered, stabilized but unresolved, transferred, declined by patient, worsened, or unavailable.
- **Consequences:** Patient state and consumed supplies update; no guaranteed cure or arbitrary death timer.
- **Persistence / QA:** Save injury state, care plan, consent/refusal, provider capacity, and treatment progress. Test caregiver absence and save/load.
- **Dependencies / status:** Health/injury, inventory, optional dialogue. PROPOSED; full care systems outside MVP.

### SQ-006 — Seeds for the Next Season

> **Catalog disposition — merged:** FOLDED INTO MQ-09 — seed acquisition is an optional food-production objective, not a separate authored side quest.

- **Purpose:** Connect food security to planning and seasonal timing.
- **Trigger / prerequisites:** A credible grower or settlement has a seed shortage or a viable plot requiring seed.
- **Scenario / actors:** Requires compatible climate/season and a usable plot; crop specifics remain subject to agriculture design.
- **Approaches / objectives:** Find seeds, trade for them, protect existing stock, share a smaller quantity, or decline.
- **Resolution:** Enough seed secured, partial planting enabled, alternative food plan chosen, or opportunity missed.
- **Consequences:** Seed inventory and planting eligibility update; do not promise a harvest before the crop cycle supports it.
- **Persistence / QA:** Save seed type/quantity, storage condition, plot ID, season, and planting state. Test duplicate transfer and season transition.
- **Dependencies / status:** Inventory, agriculture, calendar, storage. PROPOSED; not MVP.

### SQ-007 — Terms of Exchange

> **Catalog disposition — merged:** FOLDED INTO MQ-04 — ordinary trade negotiation is a reusable interaction; a standalone side quest is unnecessary.

- **Purpose:** Create a negotiation task where both sides have constraints.
- **Trigger / prerequisites:** Two parties have a specific unmet need and a feasible exchange or service agreement.
- **Scenario / actors:** Requires both parties to exist and be available; proposed faction dossiers are optional references, not guaranteed participants.
- **Approaches / objectives:** Broker a trade, offer substitute goods, arrange staged delivery, request collateral, walk away, or expose a misleading claim with evidence.
- **Resolution:** Agreement fulfilled, partially fulfilled, breached, renegotiated, or refused.
- **Consequences:** Record terms, goods, obligations, and evidence; do not create a universal reputation score as a shortcut.
- **Persistence / QA:** Save agreement ID/version, parties, terms, duration, delivery, breach, and provenance. Test party death/absence and partial delivery.
- **Dependencies / status:** Trade, dialogue, optional relationship/obligation dimensions. PROPOSED; not MVP.

### SQ-008 — A Signal Worth Following

> **Catalog disposition — merged:** FOLDED INTO MQ-05 — signal investigation is an alternate discovery path in the information thread.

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

> **Catalog disposition — merged:** FOLDED INTO MQ-10 — local access disputes are a reusable conflict scenario, not a separate authored side quest.

- **Purpose:** Resolve a local access dispute through practical compromise.
- **Trigger / prerequisites:** Two credible users contest access to a bounded entrance, room, service, or route.
- **Scenario / actors:** Requires both claims and a verifiable access condition; avoid inventing a villain.
- **Approaches / objectives:** Gather evidence, propose schedules, repair an alternative entrance, mediate, support one claim, or withdraw.
- **Resolution:** Shared access, time-limited arrangement, one claim upheld, dispute deferred, or unresolved conflict.
- **Consequences:** Access rules and explicit obligations update; social response is tied to the parties' stated interests.
- **Persistence / QA:** Save claims, evidence, access policy, parties, review trigger, and agreement status. Test absent claimant and later contradiction.
- **Dependencies / status:** Access control, dialogue, optional relationship state. PROPOSED; not MVP.

### SQ-011 — The Workbench Ledger

> **Catalog disposition — merged:** FOLDED INTO MQ-08 — workbench backlog and repair are part of the workshop/repair thread.

- **Purpose:** Make repair capacity and scarce parts meaningful through an optional workshop task.
- **Trigger / prerequisites:** A workbench has a recorded backlog or a repairable item is needed by a credible user.
- **Scenario / actors:** Requires workbench, item condition, and feasible parts/tools.
- **Approaches / objectives:** Repair the priority item, source missing parts, reprioritize jobs with consent, teach/assign a helper if supported, or leave the queue.
- **Resolution:** Item repaired, partially repaired, queue reprioritized, or job impossible with available parts.
- **Consequences:** Item condition, parts, and work order update; no free crafting output.
- **Persistence / QA:** Save work-order ID, item ID, condition, parts consumed, worker assignment, and completion. Test interrupted repair and reload.
- **Dependencies / status:** Repair/crafting, inventory, task assignment. PROPOSED; not MVP.

### SQ-012 — A Promise in Writing

> **Catalog disposition — merged:** FOLDED INTO MQ-12 and DE-016 — commitments are recorded as obligations; fulfillment/breach is a consequence event, not a separate quest.

- **Purpose:** Give a promise a clear owner, scope, and verifiable fulfillment condition.
- **Trigger / prerequisites:** Player or NPC makes a concrete commitment that can be recorded and later checked.
- **Scenario / actors:** Requires identifiable parties and a feasible promise; avoid vague promises that cannot be evaluated.
- **Approaches / objectives:** Fulfill, renegotiate before breach, transfer only with consent, disclose inability, or break the promise.
- **Resolution:** Fulfilled, renegotiated, explicitly released, breached, or invalidated by changed circumstances.
- **Consequences:** Record the promise and evidence; reactions are individual and proportionate, not an automatic global reputation penalty.
- **Persistence / QA:** Save parties, exact terms, deadline/condition, consent, evidence, and closure state. Test party death and role transfer.
- **Dependencies / status:** Obligation record, dialogue, character state. PROPOSED; not MVP.

### SQ-013 — The Last Safe Crossing

> **Catalog disposition — merged:** FOLDED INTO MQ-06 and DE-005 — crossing under weather pressure is a route choice using the weather-window event.

- **Purpose:** Explore travel planning when weather or environmental conditions alter a route.
- **Trigger / prerequisites:** A known crossing becomes risky or unavailable under an actual weather/environment state.
- **Scenario / actors:** Requires a mapped crossing and at least one plausible alternative or mitigation.
- **Approaches / objectives:** Wait for conditions to change, prepare equipment, find a detour, escort a traveler, or cancel travel.
- **Resolution:** Crossing completed under defined conditions, detour used, trip postponed, or route closed.
- **Consequences:** Update local route condition and travel cost; do not create a new global weather rule.
- **Persistence / QA:** Save weather snapshot, route state, crossing attempt, and observed hazard. Test condition change during absence.
- **Dependencies / status:** Weather, navigation, traversal. PROPOSED; not MVP.

### SQ-014 — A Familiar Voice

> **Catalog disposition — merged:** FOLDED INTO MQ-11 and DE-014 — recognition/memory stories use the evidence and contradiction framework, not a separate quest template.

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

**Active event archetypes (13):** DE-001 Shelter Distress; DE-002 Route Disruption; DE-003 Unconfirmed Patrol; DE-004 Local Zombie Pressure; DE-005 Weather Window; DE-006 Resource Shortfall (includes crop/food loss); DE-007 Equipment/Infrastructure Failure (includes local infrastructure outage); DE-008 Medical Capacity Pressure; DE-010 Traveler Arrival; DE-011 Internal Disagreement (includes access/boundary changes); DE-012 Caravan/Supply Movement; DE-014 Evidence Contradiction; DE-016 Consequence Comes Due. DE-009, DE-013 and DE-015 are merged aliases, not independently scheduled event types. A pattern may instantiate only when its trigger and eligibility checks pass; never schedule events merely to maintain a target number.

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

> **Expanded scope:** includes crop failure, stored-food loss and other verified losses that create a real resource shortfall. Use the cause and affected batch/plot in the event record; do not create a second DE-009 event for the same causal episode.

- **Purpose:** Expose a measurable mismatch between local need and available stock.
- **Trigger:** A tracked resource falls below a defined reserve relative to actual consumption/commitments.
- **Eligibility:** Stock and demand records are valid; a credible response exists.
- **Lifecycle:** Shortfall detected → alternatives considered → replenished, rationed, substituted, or unresolved.
- **Player response:** Deliver, trade, reduce use, reassign stock with authority, or decline.
- **Consequences:** Update inventory/commitments and service capacity; avoid instant starvation or arbitrary morale penalties.
- **Persistence / anti-repeat:** Resource ledger, threshold crossing, response, and next evaluation condition. Do not re-alert every tick.
- **QA / dependencies:** Test reserved stock, concurrent consumption, and duplicate transfer. Inventory/economy. PROPOSED; not MVP.

### DE-007 — Equipment / Infrastructure Failure

> **Expanded scope:** includes a supported outage of power, water, access or communication infrastructure. Model the failed node, dependent services and repair state within this one causal event; DE-013 is a merged legacy alias.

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

> **Catalog disposition — merged alias:** MERGED INTO DE-006 — crop and stored-food loss are concrete causes/examples of a resource shortfall, not a separately scheduled event family.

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

### DE-011 — Internal Disagreement / Access Dispute

> **Expanded scope:** includes a bounded dispute that changes who may use a location, route or service. Record the access-policy outcome as part of the disagreement; DE-015 is a merged legacy alias.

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

> **Catalog disposition — merged alias:** MERGED INTO DE-007 — infrastructure outages are equipment/service failures with dependent-service consequences; use one event record per causal outage.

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

> **Catalog disposition — merged alias:** MERGED INTO DE-011 — boundary/access changes are a possible outcome of a concrete internal or inter-party disagreement, not a separate event family.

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

### 6.6 Concurrent-event arbitration, deduplication and stale-eligibility handling — PROPOSED

The evaluation pipeline in §§6.1–6.5 must remain correct when multiple causes, events, quests or owner transactions become eligible in the same simulation interval. Event selection is not permission to reserve a person, route, item or service implicitly.

**Identity and duplicate suppression**
- Each event instance has a stable event_instance_id; each triggering occurrence has a stable source_cause_id owned by the system that observed the cause.
- A candidate deduplication key is the tuple (world_id, event_definition_id, definition_version, source_cause_id, target_scope_ref). target_scope_ref is the smallest authoritative scope needed to distinguish independent occurrences (for example one shipment, one building or one community), not a display label or timestamp.
- Re-evaluating the same cause/key returns the existing eligible, active or terminal event record. It does not create a second instance or reset its progress.
- A new event may be created for the same definition and target only when its source cause is genuinely new and the definition's recurrence/cooldown rules permit it. Cooldown never deletes or rewrites an existing event.
- Merged aliases and parent/child chain records resolve to one retained event identity; they cannot independently schedule the same causal episode.

**Competing candidates and shared dependencies**
- Eligibility is evaluated first. Priority/weight is applied only among candidates whose required actors, locations, route/access, resources and scenario conditions currently exist.
- Candidates that require the same exclusive actor, unique item/stock lot, service slot, vehicle or one-time source claim are marked as competing claims. The scheduler may rank or defer candidates, but only the owning domain can reserve or commit the resource.
- The scheduler must not reserve by ranking. A selected event requests a reservation from the authoritative owner; if reservation fails, it records a blocked/deferred outcome and arbitration proceeds to the next eligible candidate without consuming the resource.
- Non-exclusive facts (a rumor being known, a route being visible, or a weather condition) may support multiple events. Do not impose artificial global exclusivity where the owner has no exclusive capacity rule.
- No event can claim the same production output, reward entry, shipment portion, unique actor assignment or one-time evidence source after another committed transaction has consumed it.

**Revalidation and atomic outcome**
- Revalidate all required eligibility and references immediately before accepting a player choice, delegation, reservation, physical reward or world-state consequence. An eligibility snapshot from initial presentation is informative, not a permanent guarantee.
- If a hard prerequisite disappears before commit, resolve through the card's declared invalidation, partial, delayed, refusal or fallback path. Do not silently substitute an absent actor, destroyed building, depleted stock or inaccessible route.
- If a dependency changes after a transaction has committed, preserve the committed result and process only a new causal follow-up; never roll back a completed physical transfer because an optional presentation or narrative reference later disappears.
- A multi-owner result is presented as complete only after all required owner acknowledgements reconcile under the shared transaction ID. Otherwise retain a recoverable pending state and block dependent follow-on events.
- Simultaneous candidates are evaluated in a deterministic order derived from authored priority class, stable cause identity and stable candidate ID. Random weighting may break a tie only when the candidate set and seed are fixed and the result is persisted before any consequential commit.

**Player-facing behavior and bounded cleanup**
- The UI distinguishes available, active, waiting for dependency, blocked, resolved, expired and invalidated; it must not present a blocked candidate as accepted or completed.
- Deferral is not failure and does not consume a one-time opportunity unless the card explicitly defines a causal expiry.
- On restore, reconcile nonterminal event candidates against authoritative owner state before resuming progression. Existing committed/terminal results are immutable.
- Keep only the active record, required deduplication keys, unresolved parent/child references and a bounded terminal summary. Compaction must retain enough identity/outcome data to prevent a supported replay from creating duplicates.

**Acceptance cases to add to the runtime suite:** same cause evaluated repeatedly; two events compete for one source lot; two events request one unique actor/service slot; source stock disappears after presentation but before acceptance; actor dies during delegation; route closes after acceptance but before dispatch; transaction commits while optional dialogue reference is retired; save/load during reservation and during recovery; parent event expires while child is eligible; deterministic tie under identical seed and cause set. These are required future tests, not tests claimed as run.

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

### 9.3 Illustrative partial neutral record

The following sketch intentionally shows only a subset of fields. It is not a complete SQ/DE production record and does not waive any required field in §3. `DE-000` is a sample-only sentinel, not an active or schedulable catalog definition.

```yaml
content_id: DE-000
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


### 10.1 Active-content availability and fallback matrix

This matrix applies to the **five retained authored side-quest templates** and **13 active dynamic-event archetypes** only. The other eleven SQ IDs and three DE IDs remain folded aliases/traceability entries and must not independently schedule content. The world scenario matrix (WORLD_DISTRICT_BIBLE.md 13.1) defines starting community/actor states; the finite building roster (WORLD_DISTRICT_BIBLE.md 7.4 and the crosswalk in BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md 18) defines valid building types.

| Active content | Required world evidence / asset | If actor, community, or location is absent/unavailable |
|---|---|---|
| SQ-002 The Missing Load | A shipment/carry record with traceable custody and at least one real lead | Do not invent a shipment or carrier. If the load/location is inaccessible, preserve the record as unresolved or invalidated; allow report-only or partial recovery only when evidence exists. |
| SQ-004 The Quiet Generator | An existing generator/powered service, actual condition/fuel/noise state and a credible user | If no generator/powered service exists in the current world, omit the quest. If the device is destroyed or inaccessible, record the loss; do not respawn it for the quest. |
| SQ-009 The Watch That Did Not Return | A recorded patrol/watch assignment, expected check-in and last known location | A missing check-in is not proof of death. If no patrol was assigned, omit the quest. If the responsible coordinator is absent, use the recorded assignment/evidence; do not create a replacement patrol retroactively. |
| SQ-015 The Price of Quiet | An actual noise-producing device/activity and a supported local threat response | If no meaningful noise source or threat consequence exists, omit the quest. If the source is gone, close as resolved/invalidated from the actual state; never spawn a noise source. |
| SQ-016 What Remains | Confirmed loss provenance, a recoverable/preservable object or record, and a willing affected survivor | If death/loss is unconfirmed, do not trigger. If no consenting survivor exists, preserve the record/site or omit the personal recovery branch; no grief reward loop. |

| Active dynamic event | Eligibility anchor | Fallback / suppression rule |
|---|---|---|
| DE-001 Local Shelter Distress | Existing occupied shelter with a verified distress condition | No occupied shelter or no verified distress = no event. A destroyed shelter remains destroyed; do not create a replacement shelter. |
| DE-002 Route Disruption | Existing route segment with a verified obstruction/hazard/access change | If route/segment is not authored or no longer relevant, suppress. Do not relocate the event to another area merely to keep it active. |
| DE-003 Unconfirmed Patrol | Existing patrol record and missed check-in | If no patrol record exists, no event. Missing remains unconfirmed until evidence resolves it. |
| DE-004 Local Zombie Pressure | Actual local infected presence/pressure under zombie simulation | Never spawn infected solely because an event notification is due. If threat leaves or is cleared, resolve from simulation. |
| DE-005 Weather Window | Actual weather state crossing a defined threshold and an affected activity/route | If no relevant activity/location exists, no event card; weather itself still follows its own system. |
| DE-006 Resource Shortfall | Valid local stock, reserve/need and actual shortfall, including verified crop/food loss | No valid stock/need record = no event. If the responsible community is absent, retain the stock state and allow later discovery; do not create a faction response. |
| DE-007 Equipment / Infrastructure Failure | Existing tracked device/service node with a supported failure condition | No device/node = no event. Destroyed/inaccessible nodes cannot be repaired through a fictional replacement; use only a real backup or accept outage. |
| DE-008 Medical Capacity Pressure | Actual care demand and a real provider/service capacity constraint | No patient/provider/service record = no event. If the clinic is inaccessible, use only a real qualified caregiver or defer/leave unresolved. |
| DE-010 Traveler or Small Group Arrival | A real traveler/group, coherent origin, viable route and arrival outcome | If route or arrival fails, no arrival event. Do not materialize people at the destination to meet a quest quota. |
| DE-011 Internal Disagreement / Access Dispute | Two or more real parties with conflicting claims and a bounded subject | If a party is absent, defer communication or use a legitimate representative/process only if already supported; otherwise suspend. No invented faction or claim. |
| DE-012 Caravan or Supply Movement | Existing movement, participants, manifest/custody and route record | If the caravan/route does not exist, no event. Partial arrival/loss updates only confirmed custody; never duplicate cargo. |
| DE-014 Evidence Contradiction | Two traceable sources about the same bounded claim | If only one source exists, keep a single-source record; do not fabricate contradiction or witness. If a witness dies, prior attributed testimony remains. |
| DE-016 Consequence Comes Due | A recorded prior decision/obligation with a valid due condition and unapplied effect | No source decision = no event. If the original actor is dead/absent, apply only a previously defined institutional/asset consequence; otherwise mark unresolved/invalidated, never invent a new penalty. |

**Cross-cutting location rules:**
- A quest/event may use only one of the 18 building archetypes or an explicitly authored outdoor route/space. No quest may require a retired candidate (hospital wing, lab, security compound, mid-rise apartment, standalone depot, etc.).
- Tier A anchors are not guaranteed to be intact, occupied, powered or accessible in every scenario. Their actual state must be in the scenario/world-state record.
- Tier B buildings may be absent, repeated as modular instances, occupied, blocked or destroyed; their function cannot be assumed from the exterior alone.
- Tier C watch post and industrial shell are optional. No active content may hard-require either.
- If a location is blocked/destroyed, use another already-valid approach only if the quest's meaning remains intact; otherwise defer, invalidate or omit the content.
- A substitute actor must be an actual living entity with the required capability, authority and willingness. Role substitution never transfers personal trust, memories or identity.
- A clue, record, report or environmental trace can preserve information when its author is dead or absent, but it cannot prove that author is alive or make the information objectively true without corroboration.
- Never respawn, duplicate, teleport or silently relocate an actor, building, shipment, patrol, device, caravan or resource to satisfy authored content.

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
- The five retained side-quest templates; merged legacy IDs are not separate production commitments.
- The 13 active dynamic-event archetypes and their scheduler/lifecycle; DE-009, DE-013 and DE-015 remain merged aliases and are not independently scheduled.
- Multi-stage optional quest chains and persistent social consequences.
- Faction event/reputation/obligation simulation.
- Regional off-screen simulation and event-driven population movement.
- Dynamic caravans, trade networks, crop seasons, medical capacity events, and infrastructure networks unless independently present in the approved MVP specification.
- Event history, rumor investigation, and persistent NPC memory as new MVP systems.
- Any new save schema or migration solely to support this catalog.

The MVP may contain only the minimal interactions and feedback explicitly allowed by `MVP.md`. A future proposal to move any card or system into MVP requires a separate scope review and explicit Product Owner approval.

## 15. Open production questions (delegated unless scope/Canon changes)

The relevant narrative, quest, world, systems, UX, localization, engineering, and QA leads may resolve:
- Which cards offer the strongest variety without overlapping main quests?
- Which cards are short standalone moments versus optional chains?
- Which event families merit authored variants versus pure state-driven presentation?
- What are practical evaluation cadence, event caps, cooldown scopes, and history retention?
- Which consequences need durable records versus transient presentation?
- Which scenario variants are supported by the eventual scenario roster?
- What minimal UI communicates source, urgency, expiry, and uncertainty fairly?
- Which repeatable activities have meaningful non-exploitable rewards?

Escalate to the Product Owner before proceeding if a proposal changes player freedom, establishes new Canon/historical truth, forces faction or leadership participation, changes generational/succession rules, or expands MVP scope. Routine implementation details remain with the relevant production leads.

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

---

## Appendix A — Scenario availability matrix for retained SQ and active DE content — PROPOSED

The scenario is a starting-state profile, not an event quota. All entries below remain conditional on the real trigger and eligibility record. S01 tends to delay contact and logistics opportunities; S02 makes more services/routes discoverable; S03 raises local pressure while potentially reducing service capacity. None guarantees an event, named actor, shipment, or casualty.

| Active content | S01 — Quiet Neighborhood | S02 — Signs of Life | S03 — Local Siege | Suppression rule |
|---|---|---|---|---|
| SQ-002 The Missing Load | Deferred; requires a real shipment record | Conditional; a traceable movement may exist | Conditional; disruption may affect an existing load | Never invent cargo, carrier, source or lead. |
| SQ-004 The Quiet Generator | Conditional; device/service must exist | Conditional; an operational or constrained service may be found | Conditional; actual damage/fuel/noise may create the opportunity | No replacement generator is spawned for the quest. |
| SQ-009 The Watch That Did Not Return | Conditional; patrol/check-in record required | Conditional; real watch assignment required | Conditional; disrupted check-in may be plausible | Missing check-in is not death; no patrol record means no event. |
| SQ-015 The Price of Quiet | Conditional; actual noise source and threat response | Conditional; actual device/activity and threat | Conditional; only if source and threat overlap | No artificial noise source or zombie response. |
| SQ-016 What Remains | Conditional; confirmed loss and consenting survivor | Conditional; confirmed loss provenance | Conditional; confirmed loss only, never assumed from siege | No grief loop; no confirmed loss or willing participant means omit. |
| DE-001 Shelter Distress | Conditional | Conditional | Conditional; elevated pressure may qualify | Existing occupied shelter and verified distress required. |
| DE-002 Route Disruption | Conditional | Conditional | Conditional; route pressure may qualify | Existing route segment and causal obstruction required. |
| DE-003 Unconfirmed Patrol | Conditional | Conditional | Conditional | Real patrol assignment and missed check-in required. |
| DE-004 Local Zombie Pressure | Conditional | Conditional | Conditional; only from actual infected presence | No event-driven spawning. |
| DE-005 Weather Window | Conditional | Conditional | Conditional | Actual weather threshold and affected activity required. |
| DE-006 Resource Shortfall | Conditional | Conditional | Conditional; strained supply may qualify | Valid stock/demand ledger and measurable shortfall required. |
| DE-007 Equipment/Infrastructure Failure | Conditional | Conditional | Conditional; damaged service may qualify | Existing tracked node and supported failure required. |
| DE-008 Medical Capacity Pressure | Conditional | Conditional | Conditional; service may be strained | Real patient demand and provider capacity required. |
| DE-010 Traveler Arrival | Conditional | Conditional | Conditional | Real traveler/group and viable route/destination required. |
| DE-011 Internal Disagreement | Conditional | Conditional | Conditional | Actual parties and a bounded dispute required. |
| DE-012 Caravan/Supply Movement | Conditional | Conditional | Conditional | Real shipment/participants/route and custody record required. |
| DE-014 Evidence Contradiction | Conditional | Conditional | Conditional | Two attributable, plausibly independent sources required. |
| DE-016 Consequence Comes Due | Conditional | Conditional | Conditional | A prior recorded commitment/consequence must reach its valid condition. |

DE-009, DE-013 and DE-015 remain merged aliases under DE-006, DE-007 and DE-011 respectively. The matrix does not create extra event types or additional scenario-specific IDs. No active SQ/DE content is part of MVP 0.1.
