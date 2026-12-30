# AFTER ZERO — World Simulation & Regional Activity Design

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Scope: Full-game simulation architecture, regional state ownership, and off-screen activity design.
- Product authority: GDD.md and DECISIONS.md.
- MVP authority: MVP.md and D-012 in DECISIONS.md.
- Related production references: TECHNICAL_ARCHITECTURE.md, WORLD_DISTRICT_BIBLE.md, WORLD_TIMELINE_TRUTH_LEDGER.md, FACTION_DOSSIERS.md, CHARACTER_BIBLE.md, NARRATIVE_CONTENT_BIBLE.md, MAIN_NARRATIVE_OUTLINE.md, MAIN_QUEST_CATALOG.md, DIALOGUE_CONVERSATION_BIBLE.md, SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md.

> **Status and authority warning:** This document translates approved high-level product intent into a proposed production architecture. It does not approve new Canon, exact simulation rates, regional counts, faction rosters, map geography, historical facts, or implementation details. The opening roster is PROPOSED at 18–28 organized members across the three initial primary communities (planning value 22), as defined in FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md §3.3.1. This is an opening scenario envelope, not a global/lifetime population cap; later arrivals, independent groups and player-created communities require recorded population transitions and valid capacity/support.

> **MVP 0.1 exclusion:** This document does not expand MVP 0.1. Full regional simulation, off-screen population activity, distant zombie ecology, faction simulation, migration, regional economy, macro event processing, and Chunk Streaming remain outside MVP 0.1. The approved MVP remains the authored small connected vertical slice in MVP.md.

---

## 1. Purpose

AFTER ZERO is intended to feel like a world that continues to change for credible reasons beyond the player's immediate view. Communities depend on routes, supplies, services, people, environmental conditions, and decisions made earlier. The player can influence this network but is not required to supervise every part of it.

This specification defines a proposed model for:

- Representing the persistent state of districts and bounded regions.
- Separating high-fidelity local simulation from lower-cost inactive-region updates.
- Modelling regional activity without simulating every distant entity continuously.
- Connecting people, resources, infrastructure, routes, threats, weather, and events through explicit dependencies.
- Preserving causality, continuity, uncertainty, and save integrity.
- Keeping simulation workload bounded for the intended PC performance baseline.

It is a design contract for future systems work, not evidence that any of these systems have been implemented or benchmarked.

## 2. Design principles

1. **World state has an owner.** Each persistent fact is written by one authoritative subsystem; other systems request changes rather than maintaining competing copies.
2. **Cause precedes consequence.** Regional changes must derive from a recorded action, resource flow, environmental condition, threat process, or explicit scenario rule.
3. **Resolution follows relevance.** Active, nearby, and distant regions receive different simulation fidelity according to player relevance and gameplay needs.
4. **Coarse does not mean arbitrary.** Inactive simulation may aggregate outcomes, but must preserve constraints, provenance, and plausible uncertainty.
5. **No omniscient player.** The simulation may know a state that the player has not observed; UI, dialogue, maps, and reports expose only justified knowledge.
6. **No free resources or actors.** Movement, consumption, production, loss, and transfer must reconcile against source and destination ledgers.
7. **No invisible punishment.** Off-screen losses or escalations must have a plausible cause, fair scale, and discoverable evidence when relevant.
8. **No forced management.** Communities can operate within established capabilities without requiring constant player micromanagement.
9. **No simulation for its own sake.** A subsystem exists only when it creates meaningful survival, exploration, social, strategic, or narrative consequences.
10. **Determinism where it matters.** Reprocessing, saving, loading, and changing simulation fidelity must not duplicate or erase important outcomes.
11. **Graceful degradation.** Missing optional dependencies should reduce detail or disable an activity safely, not fabricate success.
12. **Performance is a product constraint.** Simulation budgets are measured on the target hardware; conceptual completeness does not justify unbounded CPU, memory, or save growth.

## 3. World hierarchy and simulation boundaries

The proposed hierarchy is a logical ownership model. It does not prescribe a final scene tree, node hierarchy, map partition size, or streaming implementation.

### 3.1 World

The persistent world contains scenario identity, global time, global environmental context, canonical facts, world-level configuration, and references to regional state.

World-level state should be limited to facts that genuinely apply across regions. Local stock, local threat, or local access must not be copied into a global variable without an explicit aggregation rule.

### 3.2 District

A district is a meaningful geographic and gameplay region described by WORLD_DISTRICT_BIBLE.md. It has an identity, district family, connected routes, buildings, landmarks, local services, resource opportunities, human presence, threat observations, and environmental context.

The city has exactly four connected map areas: Residential, Central/Commercial, Industrial/Services and Outskirts. Medical, security, agriculture and logistics are building/service-use categories inside those areas, not separate geographic districts. Their placement and exact street geometry remain authored at compact city scale.

### 3.3 Local simulation area

A local simulation area is the currently loaded or otherwise high-fidelity portion of the world. Its boundaries are implementation-defined and may be smaller than a district.

It may require detailed actor movement, perception, combat, interaction, physics, animation, object state, and local navigation. It is not synonymous with a whole district.

### 3.4 Regional summary

A regional summary is a compact representation of an inactive or distant district's state. It records the variables needed for meaningful future consequences without maintaining every actor, object, and movement step.

A summary is not a second independent world. It is a bounded projection of authoritative regional state.

### 3.5 Entity and record identity

Persistent entities and records use stable IDs and explicit versions. Display names, translated labels, scene paths, and array positions are not persistent identity.

This document does not define a parallel ID namespace. All persistent definition IDs, world-scoped instance IDs, owner-scoped local keys and compatibility dispositions must follow `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` and the owning domain's record contract. The abbreviations and family labels used elsewhere in this regional design are descriptive domain labels only; they are not reserved prefixes, serialized IDs or permission to infer IDs from display names. Regional activity, shipment, population and causal-record identities require their own explicit owner-scoped contracts before implementation. World-generation revision and regional simulation revision remain distinct compatibility dimensions.

## 4. Simulation fidelity levels

The following three-level model is proposed. Transitions are state-preserving transformations, not permission to reset the world.

### 4.1 Level A — Active local simulation

Use when the player can directly interact with the area or when a gameplay-critical encounter requires detailed resolution.

Potentially detailed systems:
- Player and nearby NPC movement, perception, interaction, and combat.
- Local zombie perception, navigation, and encounter state.
- Physics-relevant objects and destructible elements already supported by the build.
- Exact local inventory transfers, item condition, and interactable state.
- Immediate sound, visibility, weather exposure, and traversal consequences.
- Character activities that must be observed or interrupted directly.

The active level is the most expensive and must be tightly bounded by relevance and performance.

### 4.2 Level B — Near-region simplified simulation

Use for areas close enough to influence the player's decisions but not currently requiring full actor-level detail.

Possible representations:
- Task progress and availability rather than full animation and navigation.
- Approximate travel progress between known route nodes.
- Bounded threat pressure rather than individual zombie movement.
- Service capacity and stock deltas rather than individual worker routines.
- Character schedules and state transitions rather than continuous simulation.
- Localized weather and access effects using district-level summaries.

Near-region updates must not create precise visual or sensory claims the player could not have observed.

### 4.3 Level C — Inactive regional / macro simulation

Use for distant areas where only meaningful aggregate outcomes are required.

Possible representations:
- Population counts by relevant capability or status category.
- Resource stock bands or bounded quantities.
- Service availability and capacity.
- Route condition and travel reliability.
- Threat pressure bands and known causes.
- Active commitments, shipments, work orders, and regional events.
- High-level character or group assignments where persistence requires them.

Do not simulate every distant NPC, zombie, item, crop, vehicle, or conversation. A macro update should resolve only the variables needed by current gameplay and future continuity.

### 4.4 Fidelity selection

Fidelity is selected by relevance, not merely by distance. A distant character involved in an active promise, a unique shipment, or a main-story dependency may need a persistent record even while the region remains macro-simulated.

Selection inputs may include:
- Player proximity and visibility.
- Active mission or event dependencies.
- Unique characters, objects, or commitments.
- Recent player actions and consequences.
- Threats that can affect an active area.
- Travel or communication connections.
- Save/restore and transition safety.

Exact radii, thresholds, update rates, and concurrency limits are engineering decisions requiring profiling. No numerical values are approved here.

## 5. Regional state model

Each district summary should contain only the state needed to explain and resolve regional activity. Suggested state groups:

| State group | Example fields | Authoritative owner |
|---|---|---|
| Identity | District ID, scenario, version, family | World / district registry |
| Population | Present, travelling, absent, missing, confirmed dead; derived capability groups | Character/Social owns evidence-backed roster availability; Survival/Health validates terminal death; Logistics owns journey/travel state; capability groups are derived from Character/Progression and other current readiness inputs |
| Needs | Food, water, shelter, care, security demand bands | Relevant service / needs systems |
| Resources | Available, reserved, incoming, outgoing, spoiled, lost | Economy/Storage owns site stock, reservations and stock ledger; Inventory owns carried/in-transit item quantity and custody |
| Services | Operational state, capacity, dependency, outage | Infrastructure / service |
| Routes | Open, restricted, hazardous, blocked; confidence and last verification | World/District owns route topology and durable access state; Navigation/Regional Simulation derives or updates traversability from valid observations and causes |
| Threat | Known pressure, observations, active causes, confidence | Zombie / threat |
| Environment | Weather, temperature, season, local exposure | Environment / time |
| Activities | Work orders, travel, patrol, trade, care, recovery | Activity / task |
| Commitments | Agreements, promises, shipments, deadlines/conditions | Obligation / trade |
| Knowledge and information | Reports, institutional records, rumors, verified observations | Community/Faction owns institutional source-record access and faction reports/beliefs; Character/Social owns personal beliefs/episodic interpretation; Character/Progression owns learned procedures; Narrative/World owns authoritative world/quest truth |
| History | Causal records, state deltas, event references | Persistence / world history |

A summary must distinguish:
- **Actual state:** authoritative simulation state.
- **Observed state:** what a character or system has directly observed.
- **Reported state:** what a source has communicated.
- **Inferred state:** a reasoned but uncertain conclusion.
- **Unknown state:** information not available or not resolved.

Do not store a rumor as the actual regional state. Do not let a map marker imply certainty when the underlying report is stale or unverified.

## 6. Population and community activity

### 6.1 Population accounting

Population must reconcile across locations and movement states. A character can be present in one location, travelling on one route, or in a defined off-screen state; the same person cannot occupy multiple locations or be counted twice.

Minimum distinctions:
- Present and available.
- Present but assigned / busy.
- Travelling with a known movement record and exactly one current support-responsibility owner.
- Temporarily absent with a last-known state.
- Missing / unconfirmed.
- Confirmed dead.
- Born / newly introduced, where generational systems are active.
- Retired from active simulation but retained in required history.

Missing is not dead. A departure is not a death. Role transfer does not transfer personal memory or relationships automatically.

For community accounting, each active resident or hosted guest has at most one stable sleeping-assignment reference and one current supplier/support owner. Travel does not itself change either assignment. A support handoff is accepted and recorded as a single transition; until it commits, the previous supplier remains responsible. A person in transit is counted in one population/support ledger only, never as both present at origin and present at destination. On arrival, return, cancellation, confirmed loss or guest departure, the movement and support records close or transfer together; missing status alone does not release a support obligation or bed assignment.

### 6.2 Capability-based aggregation

For distant population, aggregate only capabilities relevant to regional decisions, such as:
- Medical care.
- Repair and construction.
- Food production and gathering.
- Security and scouting.
- Transport and logistics.
- Trade and communication.
- General labor and leadership.

Capability values are not a substitute for individual identity when a named character, unique skill, relationship, promise, or narrative dependency matters.

### 6.3 Needs and autonomy

Community needs should be evaluated at a useful planning scale. The player should set priorities, policies, and assignments rather than perform every routine action.

A community's autonomous activity must obey:
- Available people and capabilities.
- Available resources and tools.
- Access to required locations.
- Time and travel cost.
- Threat and environmental constraints.
- Existing commitments and competing priorities.
- Established leadership and authority.

NPC noncompliance should remain exceptional and grounded in serious risk, inability, conflict, or established character circumstances. The system must not create arbitrary disobedience as a routine management tax.

### 6.4 Population changes

Birth, ageing, injury, recovery, departure, arrival, death, and succession are major continuity events. Their rules belong to the relevant character, health, and generational specifications.

Regional simulation may advance a valid scheduled process, but must not:
- Invent a birth or death to satisfy a target population curve.
- Resolve a unique character's fate without valid conditions.
- Copy the previous generation's personal memories to a successor.
- Make a successor eligible contrary to the approved succession rules.
- Remove a character from the population ledger without a traceable disposition.

## 7. Resource flows and regional economy

### 7.1 Stock accounting

Each resource category must define its unit, storage location, quality/condition where relevant, and owner. A resource ledger should distinguish:
- Available stock.
- Reserved stock.
- Incoming stock with source and expected route.
- Outgoing stock with destination and custody.
- Consumed stock.
- Spoiled, damaged, abandoned, or lost stock.
- Produced stock with a valid production source.

A transfer is not complete merely because a caravan departed. Custody and delivery are separate states.

### 7.2 Production and consumption

Production depends on actual capacity, inputs, labor, time, environment, and safety. Consumption depends on actual population, service operation, and relevant needs rules.

Avoid simulating every individual meal or item when aggregate accounting produces the same gameplay result. However, aggregate stock changes must reconcile with any exact inventory that becomes visible or interactable when the area is loaded.

### 7.3 Trade and exchange

Trade is dynamic according to the approved GDD: relative scarcity, local need, route security, and available supply can affect exchange conditions. It should remain understandable and moderate in complexity.

A trade record should include:
- Parties and their authority to trade.
- Offered and requested goods/services.
- Quantity, condition, and custody.
- Delivery method and route.
- Agreement state and any obligations.
- Evidence of fulfilment, delay, breach, or cancellation.

No universal currency, price formula, or faction-wide reputation score is established by this document. Such choices require their own design validation.

### 7.4 Scarcity and resilience

A shortage should arise from measurable demand, disrupted supply, production failure, or loss. The system should allow substitution, rationing, local production, trade, or reduced service where plausible.

Do not apply cascading collapse automatically. Each dependency must be explicit, and each consequence must be bounded by actual stock, reserves, alternatives, and response capacity.

## 8. Routes, travel, and logistics

Routes connect districts, services, resource sources, and communities. A route is a network element with state, not merely a line on a map.

### 8.1 Route identity and journey reference — PROPOSED

The World/District route graph is the sole owner of route topology. A regional travel record references the exact tuple (world_id, route_graph_owner_id, route_key, route_definition_version) defined in CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md §4.1, plus a route-segment local key only when that segment has independently persistent access state. Logistics is the authoritative owner of the persistent journey and shipment records within the Regional Simulation domain: it commits journey progress, elapsed time, mode/fidelity transitions and outcome provenance. The Regional Simulation scheduler may evaluate due work and provide fidelity context, but it must not create a parallel journey/shipment ledger or independently write the same record. Vehicle owns physical vehicle state and reports local movement results; World/District owns route topology. Logistics references both and does not duplicate either.

A journey has one stable journey_id and one active travel mode at a time. Local player-controlled driving and abstract regional progress are mutually exclusive for that journey. A transition between modes preserves route tuple, elapsed progress, participants, cargo custody, fuel/condition changes already committed, and pending outcome; it cannot restart or complete the journey twice. Vehicle movement may report local progress, but only Logistics commits the persistent journey transition; the same journey cannot be advanced by both modes during one interval. A route-graph version change requires explicit compatibility handling; missing required route references fail closed rather than silently selecting a nearby path.


Suggested route state:
- Traversability and restrictions.
- Known hazards and confidence.
- Travel cost band.
- Weather sensitivity.
- Threat exposure.
- Access policy.
- Last verified state and source.
- Active movement records.

Travel should be represented as a commitment with origin, destination, participants, cargo, route, progress, and outcome. A travelling group must not instantly appear at its destination because an inactive update ran. For each participant, the record must reference the stable participant identity and the current support-responsibility owner; any owner handoff must be an explicit accepted event, not an inferred consequence of route progress.

Possible travel outcomes include arrival, delay, diversion, return, cancellation, partial arrival, missing, or confirmed loss. Outcomes must be determined by supported risk factors and bounded resolution rules.

The player may learn a route condition from direct observation, a reliable report, a map record, or an uncertain rumor. These channels must remain distinct.

## 9. Zombie ecology and regional threat

The approved zombie identity is classic and instinctive, with one principal archetype and limited differences. Regional simulation must preserve this identity and must not invent fantasy powers, special infected classes, or arbitrary mass attacks.

### 9.1 Local versus regional threat

- Active local areas use the detailed AI and perception systems available to the build.
- Near regions may use bounded threat pressure and cause records.
- Distant regions may use coarse threat bands and aggregate changes.
- A regional threat value is not a count of exact zombies unless the system explicitly maintains that count.

### 9.2 Causes and movement

Threat changes may derive from:
- Real sound or visibility stimuli.
- Existing zombie concentration and supported movement rules.
- Barriers, routes, environmental conditions, and access.
- Human activity that creates detectable stimuli.
- Local encounters and recorded losses.
- Scenario-authored initial conditions.

Do not spawn zombies solely to create an event, maintain tension, punish inactivity, or fill a regional quota. A migration or concentration change must have a valid source, destination, and supported cause.

### 9.3 Reconciliation on activation

When a district becomes active:
- Reconcile the regional threat summary with persistent local entities and observations.
- Avoid duplicating or deleting entities to match a rough aggregate.
- Use a defined spawn/despawn or representation transition policy only if the architecture supports it.
- Preserve known encounter outcomes and player-caused changes.
- If exact continuity cannot be reconstructed, preserve uncertainty rather than fabricate a precise history.

## 10. Environment, weather, and seasonal effects

The GDD establishes dynamic weather, seasons, temperature, and environmental effects on visibility, movement, zombie activity, survivor health/exposure, resources, agriculture, and regional conditions.

Regional simulation should apply only effects owned by the environment system and supported by actual regional state.

Examples of relevant dependencies:
- Rain or snow may alter route condition or travel cost if the traversal model supports it.
- Temperature may affect exposure and care demand according to approved thresholds and health rules.
- Seasonal state may affect production and planting only where agriculture is active.
- Visibility and sound conditions may alter local threat observation or perception where supported.
- Weather windows may delay travel or work only when the activity is actually exposed.

Do not invent additional temperature thresholds, diseases, crop yields, or weather hazards here. Preserve the approved cold and heat boundaries in the GDD and let the relevant system own their implementation.

Inactive-region weather updates can use compact time slices or state transitions, but must not replay every missed weather frame. The resulting state must remain consistent with the authoritative world clock.

## 11. Infrastructure and service dependencies

A service is available only if its required inputs and dependencies are satisfied.

Possible service categories include water, power, care, repair, shelter, communications, storage, transport, and food production. Their final scope and mechanics require dedicated system design.

Each service record should define:
- Service ID and region.
- Operational state and capacity.
- Required inputs and dependencies.
- Consumers and priority rules.
- Failure causes and recovery conditions.
- Owner system and persistent state.

Dependency graphs must be bounded and validated. A single failure should not cause an unlimited recursive cascade. Where a service has a fallback, the fallback must have actual capacity and resources.

## 12. Regional activity model

A regional activity is a bounded, persistent unit of work or movement. It is not necessarily a player-facing quest.

Examples:
- Repair crew assigned to a damaged service.
- A patrol covering a route.
- A shipment travelling between districts.
- A crop plot progressing through an active season.
- A care provider handling a patient queue.
- A group scouting a known location.
- A community reallocating a scarce stock.
- A temporary access agreement being observed.

Every activity needs:
- Stable ID and content/data version.
- Owner system and source cause.
- Participants, capabilities, and location/route.
- Required resources and reserved resources.
- Start condition and progress rule.
- Duration or completion condition, if applicable.
- Risk and interruption policy.
- Success, partial, failure, cancellation, and invalidation outcomes.
- Persistent state and applied-effect keys.
- Player awareness and information provenance.
- Scenario compatibility and QA coverage.

An activity must not be marked successful if its required participants, resources, access, or capabilities were unavailable.

## 13. Proposed regional activity patterns

The following 18 patterns are an initial design pool, not a production quota. All are PROPOSED. They do not assert that any named faction, settlement, character, or location exists.

### RA-001 — Routine Resource Allocation
- **Purpose:** Represent a community assigning available stock to validated needs.
- **Trigger:** A scheduled planning check or a material change in stock/demand.
- **Eligibility:** Stock ledger, demand, authority, and allocation policy exist.
- **Process:** Compare available and reserved stock; allocate within policy; record unmet demand.
- **Outcomes:** Fully supplied, partially supplied, substituted, deferred, or blocked.
- **Constraints:** Never allocate reserved or nonexistent stock; do not create supplies.
- **Persistence / QA:** Save allocation transaction and idempotency key; test concurrent consumption and reload.
- **Dependencies / status:** Inventory, needs, policy. PROPOSED; outside MVP.

### RA-002 — Repair Work Order
- **Purpose:** Track a real repair task across time and fidelity changes.
- **Trigger:** A service/device is damaged and a valid work order is created.
- **Eligibility:** Required capability, tools, parts, access, and time exist.
- **Process:** Reserve inputs, assign worker, advance bounded progress, commit repair.
- **Outcomes:** Repaired, partially repaired, delayed, cancelled, or impossible.
- **Constraints:** No progress without valid inputs or assigned capability; interruptions preserve completed work.
- **Persistence / QA:** Work-order state, reservations, progress, worker, device version; test worker absence and duplicate completion.
- **Dependencies / status:** Repair, inventory, tasks. PROPOSED; outside MVP.

### RA-003 — Patrol and Route Observation
- **Purpose:** Keep route/security knowledge current through assigned observation.
- **Trigger:** A valid patrol assignment reaches its scheduled route segment.
- **Eligibility:** Participants, route access, and required capability exist.
- **Process:** Advance patrol to a checkpoint; create observations with time and source.
- **Outcomes:** Checkpoint verified, hazard reported, delayed, diverted, or check-in missed.
- **Constraints:** Patrol does not reveal unseen locations; missing members are not automatically dead.
- **Persistence / QA:** Patrol ID, members, route progress, observations, return status; test partial return.
- **Dependencies / status:** Population, travel, knowledge, threat. PROPOSED; outside MVP.

### RA-004 — Shipment and Custody Transfer
- **Purpose:** Model logistics without duplicating cargo.
- **Trigger:** An accepted shipment is packed and departure conditions are met.
- **Eligibility:** Goods are available, origin authority agrees, route and carrier are valid.
- **Process:** Reserve and load goods; update custody; progress movement; confirm delivery.
- **Outcomes:** Delivered, partial, delayed, diverted, returned, cancelled, or unresolved.
- **Constraints:** Goods exist in one custody state at a time; departure is not delivery.
- **Persistence / QA:** Manifest, quantities, condition, custody, route, movement history; test duplicate delivery.
- **Dependencies / status:** Inventory, trade, travel. PROPOSED; outside MVP.

### RA-005 — Local Production Cycle
- **Purpose:** Advance an existing production process at an appropriate scale.
- **Trigger:** A valid production cycle reaches its next evaluation point.
- **Eligibility:** Site, inputs, labor/capability, environmental conditions, and storage exist.
- **Process:** Resolve bounded production or loss from supported variables.
- **Outcomes:** Produced, reduced yield, paused, spoiled, or failed.
- **Constraints:** No production from inactive/invalid plots or absent inputs; no invented crop rules.
- **Persistence / QA:** Cycle ID, inputs, time window, output, loss cause; test season transition and reload.
- **Dependencies / status:** Agriculture/production, environment, inventory. PROPOSED; outside MVP.

### RA-006 — Care Queue Progress
- **Purpose:** Represent service capacity and patient continuity.
- **Trigger:** A care task is accepted or a patient state requires scheduled reassessment.
- **Eligibility:** Patient, provider, consent, supplies, and service capacity are valid.
- **Process:** Advance only the treatment or care stages supported by the health system.
- **Outcomes:** Care delivered, stabilized, delayed, transferred, refused, or unavailable.
- **Constraints:** No invented diagnosis or guaranteed recovery; patient consent and provider absence matter.
- **Persistence / QA:** Patient/task IDs, provider, treatment stage, resources, consent; test interrupted care.
- **Dependencies / status:** Health, character, inventory. PROPOSED; outside MVP.

### RA-007 — Community Work Assignment
- **Purpose:** Allocate available capability to a bounded task.
- **Trigger:** A task is prioritized by an authorized community process.
- **Eligibility:** Worker availability, capability, tools, access, and task priority are checked.
- **Process:** Assign, reserve required inputs, advance task, and release worker.
- **Outcomes:** Completed, partial, delayed, reassigned, or cancelled.
- **Constraints:** A person cannot hold incompatible simultaneous assignments; no task completion by placeholder labor.
- **Persistence / QA:** Assignment and task state; test worker death/absence and competing tasks.
- **Dependencies / status:** Population, tasks, inventory. PROPOSED; outside MVP.

### RA-008 — Trade Offer and Settlement
- **Purpose:** Model a concrete exchange between existing parties.
- **Trigger:** A valid offer is made or an agreed delivery becomes due.
- **Eligibility:** Both parties, authority, goods, and route/access are valid.
- **Process:** Negotiate terms; reserve goods; exchange custody; close obligation.
- **Outcomes:** Fulfilled, partial, renegotiated, refused, breached, or expired.
- **Constraints:** No goods transfer without custody update; no universal reputation shortcut.
- **Persistence / QA:** Agreement, terms, stock, parties, evidence; test party absence and partial delivery.
- **Dependencies / status:** Trade, inventory, dialogue. PROPOSED; outside MVP.

### RA-009 — Route Condition Reassessment
- **Purpose:** Update a route when a real cause changes traversability.
- **Trigger:** Obstruction, weather, threat, repair, or access policy changes.
- **Eligibility:** Route segment and causal observation exist.
- **Process:** Apply bounded condition delta and update confidence.
- **Outcomes:** Open, degraded, restricted, blocked, or unknown.
- **Constraints:** A report cannot update objective route state without a validated source; no global route reset.
- **Persistence / QA:** Route version, cause, observation, confidence; test stale map data.
- **Dependencies / status:** Navigation, environment, threat. PROPOSED; outside MVP.

### RA-010 — Traveler Movement
- **Purpose:** Advance an existing individual/group journey.
- **Trigger:** A valid travel plan starts or reaches a checkpoint.
- **Eligibility:** Participants, route, destination, supplies, and travel capability are checked.
- **Process:** Advance by bounded travel segment and resolve supported risk.
- **Outcomes:** Arrival, delay, diversion, return, cancellation, partial arrival, or missing.
- **Constraints:** Never teleport participants or duplicate them at origin and destination.
- **Persistence / QA:** Movement ID, roster, route, cargo, progress, outcome; test interrupted journey.
- **Dependencies / status:** Population, navigation, logistics. PROPOSED; outside MVP.

### RA-011 — Regional Threat Reassessment
- **Purpose:** Reconcile threat pressure from real zombie state and causes.
- **Trigger:** Relevant local threat change, observation, sound stimulus, or scheduled coarse update.
- **Eligibility:** Existing threat record and valid region connection.
- **Process:** Update pressure band/confidence without fabricating exact entities.
- **Outcomes:** Pressure rises, falls, remains, or becomes unknown.
- **Constraints:** No quota spawns; preserve the approved zombie identity and causal behavior.
- **Persistence / QA:** Source cause, pressure state, confidence, active local references; test activation reconciliation.
- **Dependencies / status:** Zombie AI, threat model. PROPOSED; outside MVP.

### RA-012 — Population Arrival or Departure
- **Purpose:** Reconcile real population movement between regions.
- **Trigger:** A journey reaches its terminal condition or a scenario-authorized arrival occurs.
- **Eligibility:** Valid source/destination, roster, and disposition.
- **Process:** Transfer each character's location state exactly once.
- **Outcomes:** Arrival, partial arrival, departure, return, missing, or confirmed death if evidenced.
- **Constraints:** No duplicate population counts; missing is not dead.
- **Persistence / QA:** Roster and location ledger; test partial group movement and reload.
- **Dependencies / status:** Character, population, travel. PROPOSED; outside MVP.

### RA-013 — Service Capacity Adjustment
- **Purpose:** Reflect a service's actual staffing/input/capacity change.
- **Trigger:** Staff, supplies, infrastructure, or access changes.
- **Eligibility:** Service and dependency records exist.
- **Process:** Recompute bounded operational capacity from supported inputs.
- **Outcomes:** Normal, reduced, suspended, restored, or unavailable.
- **Constraints:** No service capacity beyond physical inputs and assigned capability.
- **Persistence / QA:** Service version, dependency snapshot, capacity delta; test fallback and cyclic dependency.
- **Dependencies / status:** Infrastructure, population, inventory. PROPOSED; outside MVP.

### RA-014 — Seasonal Preparation
- **Purpose:** Represent a community preparing for a known environmental transition.
- **Trigger:** A defined seasonal planning window begins.
- **Eligibility:** Relevant activity, storage, labor, and environmental model exist.
- **Process:** Evaluate preparation tasks and their resource/time constraints.
- **Outcomes:** Prepared, partially prepared, deferred, or missed.
- **Constraints:** Do not invent seasonal mechanics or impose mandatory chores.
- **Persistence / QA:** Season ID, preparation tasks, stock, completion; test player absence.
- **Dependencies / status:** Time, environment, agriculture/storage. PROPOSED; outside MVP.

### RA-015 — Local Recovery After Disruption
- **Purpose:** Track recovery after a confirmed outage, hazard, or loss.
- **Trigger:** A prior disruption has a valid recovery condition.
- **Eligibility:** Cause is resolved or mitigated and recovery inputs exist.
- **Process:** Restore service/route/stock in bounded stages.
- **Outcomes:** Recovered, partly recovered, stable workaround, or unresolved.
- **Constraints:** Recovery cannot precede cause resolution or exceed capacity.
- **Persistence / QA:** Parent cause, recovery stage, inputs, owner system; test duplicate restoration.
- **Dependencies / status:** Relevant service/route/inventory. PROPOSED; outside MVP.

### RA-016 — Regional Information Relay
- **Purpose:** Move a report through an actual communication or travel channel.
- **Trigger:** A character sends a message or a traveler carries information.
- **Eligibility:** Sender, recipient, channel, and route/coverage are valid.
- **Process:** Track message custody, delay, and delivery confidence.
- **Outcomes:** Delivered, delayed, lost, intercepted if supported, or undeliverable.
- **Constraints:** Recipients do not know a report before receiving it; no omniscient knowledge synchronization.
- **Persistence / QA:** Message ID, content reference, sender, recipient, channel, custody; test duplicate delivery.
- **Dependencies / status:** Knowledge, communications/travel. PROPOSED; outside MVP.

### RA-017 — Leadership and Responsibility Handoff
- **Purpose:** Preserve assigned responsibilities when a leader becomes unavailable or a role changes.
- **Trigger:** A valid succession, absence, death, or agreed delegation event occurs.
- **Eligibility:** Approved succession rules, eligible candidates, and affected responsibilities are identified.
- **Process:** Revalidate role eligibility; transfer only duties and records allowed by the governing character/succession rules.
- **Outcomes:** Handoff completed, temporary steward assigned if supported, unresolved, or community path condition reached.
- **Constraints:** Does not invent eligibility, transfer personal memory, or override the approved hybrid succession model.
- **Persistence / QA:** Role history, authority, candidate decision, responsibility map; test no eligible successor.
- **Dependencies / status:** Character, succession, community. PROPOSED; outside MVP.

### RA-018 — Regional Consequence Reconciliation
- **Purpose:** Apply a delayed consequence from an earlier validated decision.
- **Trigger:** A recorded commitment, shipment, repair, warning, or event reaches its due condition.
- **Eligibility:** Source record remains valid and consequence has not already been applied.
- **Process:** Verify evidence and owner-system state; commit a bounded delta.
- **Outcomes:** Fulfilled, delayed, breached, invalidated, or unresolved.
- **Constraints:** No retrospective penalty invented after the decision; effect is idempotent.
- **Persistence / QA:** Source ID/version, due condition, evidence, applied-effect key; test repeated evaluation and load.
- **Dependencies / status:** Persistence, relevant owner systems, event catalog. PROPOSED; outside MVP.

## 14. Time advancement and scheduling

The GDD defines an initial SimulationClock concept: normal time at 12× real time, sleep/rest at 60×, a one-second in-game fixed step, and a maximum of six steps per frame. These are product-level starting specifications and must be respected by implementation unless changed through the proper approval process.

This document does not create additional simulation rates. Systems should use the authoritative clock and schedule only work that is due.

Proposed scheduling principles:
- Use event-driven updates for state changes and low-frequency scheduled checks for processes that genuinely require elapsed time.
- Avoid updating every district and every activity every frame.
- Coalesce multiple elapsed intervals into a bounded resolution where exact intermediate states do not matter.
- Preserve exact step processing for systems where order and timing affect combat, infection, health, or other critical rules.
- Define catch-up limits and overflow behavior; never allow a long pause or frame drop to create runaway simulation.
- Make pause, focus loss, minimize, and suspend behavior consistent with the approved GDD.
- Record the time basis for every deadline: game time, calendar/season condition, or event-driven condition.

A time skip must not silently skip a required critical state transition. If the catch-up budget is exceeded, defer safely or resolve a documented aggregate step without violating invariants.

## 15. Event processing and causal ledger

World simulation and the Dynamic Events catalog are related but distinct:
- A **simulation activity** advances a persistent task or state process.
- A **world event** records a meaningful occurrence and its consequences.
- A **player-facing quest** presents authored optional content.
- A **notification** informs the player through a justified channel.

One activity may create an event; an event may expose a side quest; neither requires a notification.

Every consequential transition should have a causal record:
- Cause ID and source system.
- Source entity/activity/event.
- Previous and new state/version.
- Game-time context.
- Evidence/provenance and confidence.
- Applied effect keys.
- Related records and parent/child links.

The causal ledger should be compact and queryable. It is not intended to store every frame or every routine animation.

## 16. Player knowledge and regional information

The simulation's actual state is not automatically the player's knowledge. Information can travel through observation, records, dialogue, radio/communication if available, maps, travelers, trade, and rumor.

In this section, “knowledge” means information claims, reports and observations—not the character's learned procedural KnowledgeState, which is owned by Character/Progression. Each information item should retain:
- Subject and claim.
- Source and source reliability context.
- Acquisition channel and time.
- Confidence/status.
- Recipients.
- Whether it was verified, contradicted, superseded, or remains unknown.

A region can have a true state that no current character knows. A group may believe a report that is false. A player may possess an outdated map. These are valid states and must not be collapsed into a single omniscient UI value.

The Truth Ledger remains the authority for world-history Canon. Regional simulation records current state and evidence; it cannot independently settle historical Unknowns such as the cause of collapse or origin of the infected.

## 17. Save, load, and fidelity transitions

### 17.1 Persistent minimum

Save must preserve all state required to reconstruct the same meaningful world:
- World/scenario identity and version.
- Global clock and relevant environment state.
- District summary versions.
- Active local entity state required by the current save architecture.
- Population location and disposition.
- Resource ledgers and custody.
- Route/service state and versions.
- Active activities, events, commitments, and source causes.
- Threat summaries and local references.
- Knowledge provenance where persistent.
- Applied-effect/idempotency records.
- Random generator state per independent subsystem where deterministic restore is required.

### 17.2 Atomicity and ownership

Owner systems validate and commit changes. Cross-system transactions must either complete consistently or recover safely. A shipment cannot subtract stock from origin without a corresponding custody record. A repair cannot consume parts twice. A population transfer cannot create duplicate presence.

### 17.3 Fidelity transition

When moving from active to inactive:
1. Capture authoritative local state.
2. Resolve or checkpoint in-progress operations.
3. Build/update the regional summary from owner systems.
4. Persist transition version and last simulation time.
5. Retain unique actors, items, commitments, and mission dependencies at required fidelity.

When moving from inactive to active:
1. Load the latest regional summary and relevant persistent entities.
2. Calculate bounded elapsed changes using the approved time rules.
3. Reconcile aggregate state with exact entity records.
4. Validate uniqueness, inventory, custody, and applied-effect keys.
5. Activate local detail only after invariants pass.

Do not independently advance both a regional aggregate and its detailed local representation for the same interval.

### 17.4 Versioning and failure

- Stable IDs and explicit data versions are required.
- Unsupported save/content versions must fail safely.
- Migration is explicit, tested, and owned by the persistence architecture.
- Missing optional records should not corrupt unrelated state.
- A partially failed regional update must be recoverable or rolled back.
- Never reset an unknown region to its scenario-start state merely because its summary is missing; use a safe recovery path and report uncertainty.

### 17.5 Aggregate simulation versus local owner and transaction boundaries — PROPOSED

Regional Simulation owns coarse regional activity summaries, bounded aggregate population/resource/activity projections and the scheduling/causal record for regional transfer or activity evaluation. It does not become a second writer for the detailed facts owned by local/domain systems: World/District owns route topology and district identity; World/Building owns placed structure state; Character/Social and Zombie/AI own individual people/actors; Survival/Health owns health and injury; Inventory and Economy/Storage own physical item quantities/custody/freshness; Vehicle owns vehicle condition/fuel; Logistics owns shipment/journey lifecycle; Agriculture/Husbandry owns crop/animal process state.

An aggregate may represent a bounded projection of distant activity but must retain exact references to any individually tracked person, actor, item, commitment or shipment that cannot be safely collapsed. A fidelity transition is an atomic owner-authorized handoff: capture the detailed source state, settle/checkpoint in-flight operations, update the aggregate once, persist the transition version/time and prevent both representations from advancing the same interval. Activation resolves the latest aggregate and exact entity references before local simulation resumes.

Regional scheduling may request a transaction, but the physical source/destination owner commits stock/custody; Logistics commits journey/delivery; Character/Social or Zombie/AI commits actor location/disposition; Environment and Survival/Health apply their own time consequences. Event IDs, applied-effect records and last committed simulation time prevent replay. This section does not authorize unbounded simulation, new persistent fields for MVP 0.1 or a change to existing time/balance rules.

## 18. Performance budget and degradation strategy

The target hardware baseline and FPS goals are stated in GDD and remain unverified until benchmarked. This specification sets no fabricated CPU-time, memory, district-count, actor-count, or event-count budget.

Engineering must profile:
- Active local AI and navigation.
- Number of regional summaries evaluated per time interval.
- Number of due activities and event candidates.
- Resource ledger transactions.
- Save serialization, compression, and load reconciliation.
- Fidelity transitions and catch-up processing.
- Worst-case simultaneous regional changes.

Recommended optimization order:
1. Avoid unnecessary work through event-driven scheduling.
2. Aggregate distant state.
3. Cache immutable or versioned derived data.
4. Batch ledger and state updates safely.
5. Bound catch-up and queue sizes.
6. Reduce nonessential detail before reducing correctness.
7. Profile on target hardware and record repeatable test conditions.

Graceful degradation may reduce distant update frequency or presentation detail, but may not violate resource accounting, character uniqueness, cause/effect, or save integrity.

## 19. Failure modes and invariants

The following invariants must hold regardless of simulation fidelity:

- One character has one authoritative location/disposition at a time.
- One item/quantity has one authoritative custody state at a time.
- A resource cannot be consumed, transferred, or produced twice.
- A completed effect is not applied again after reload.
- A missing character is not silently converted to dead.
- A report does not become objective truth without verification.
- A distant threat update does not invent exact entities without an approved rule.
- A route is not marked safe solely because no recent report exists.
- A service cannot exceed its actual capacity and dependencies.
- A task cannot progress without required inputs, capability, access, and time.
- A region cannot advance the same interval in both macro and detailed simulation.
- A child event cannot execute if its source condition is invalid.
- A player-facing notification cannot reveal information unavailable through a plausible channel.
- A scenario without a dependency does not fabricate that dependency to fill content.
- No full-game simulation feature is implicitly added to MVP 0.1.

## 20. QA and validation strategy

### 20.1 Functional tests

- Active → near → inactive → active transitions preserve state.
- Resource production, consumption, reservation, and transfer reconcile.
- Travel does not duplicate or teleport participants.
- Partial group arrival and missing-person states remain distinct.
- Route changes affect only connected and relevant segments.
- Threat aggregation reconciles with active entities without arbitrary spawning.
- Service capacity follows staffing, stock, and infrastructure.
- Weather and season updates respect the authoritative clock.
- Event/activity chains terminate and apply effects once.
- Player knowledge remains separate from actual world state.

### 20.2 Persistence tests

- Save/load during every activity lifecycle stage.
- Reload before and after resource custody transfer.
- Reload during travel and partial arrival.
- Reload during repair, care, production, and route reassessment.
- Corrupt or missing optional summary recovery.
- Version mismatch and explicit migration.
- Repeated update after reload does not double-apply effects.
- Fidelity transition does not double-advance time.

### 20.3 Scenario and continuity tests

- Required, optional, substitutable, and excluded dependencies.
- Character present, busy, absent, missing, confirmed dead, and succeeded.
- Faction absent from scenario.
- Route open, restricted, blocked, and unknown.
- Resource available, reserved, depleted, spoiled, and in transit.
- Weather changes during travel or work.
- Conflicting reports and stale knowledge.
- No eligible successor and role handoff edge cases.

### 20.4 Performance tests

- Many inactive districts with few due activities.
- Many due activities in one simulation interval.
- Simultaneous resource, route, threat, and service changes.
- Long time advancement with bounded catch-up.
- Large but valid save and load.
- Repeated region activation/deactivation.
- Worst-case local AI plus regional processing.
- Benchmark on the actual target laptop and record build, settings, resolution, scene, test duration, frame-time distribution, memory, and CPU observations.

A design review or passing unit test is not proof of target-hardware performance. Report measured evidence separately.

## 21. Explicit MVP 0.1 boundary

The following remain excluded from MVP 0.1:
- Multi-district world simulation.
- Inactive-region or off-screen simulation.
- Macro population and community activity.
- Regional faction behavior, migration, trade networks, and caravans.
- Distant zombie ecology and migration.
- Regional resource production/consumption and seasonal agriculture.
- Regional service dependency simulation.
- Event-driven macro scheduler and regional causal history as new systems.
- Chunk Streaming, World Generator, procedural city, and World Seed runtime.
- Any save schema expansion solely to support the systems proposed here.

MVP 0.1 remains the small authored connected vertical slice defined by MVP.md and its approved technical architecture. Do not add a simulation subsystem merely because this document describes it. Any proposed scope change requires a separate review and explicit Product Owner approval.

## 22. Production handoff and open technical decisions

The systems, AI, world, narrative, UX, persistence, performance, and QA leads may resolve implementation details within approved product decisions. Escalate before implementation if a proposal changes player freedom, world identity, zombie identity, generational/succession rules, or MVP scope.

Required technical follow-up:
1. Reconcile regional ownership and transition contracts with TECHNICAL_ARCHITECTURE.md and the actual project implementation.
2. Define authoritative data schemas and ID namespaces.
3. Prototype one representative active-to-inactive transition before broad content production.
4. Validate deterministic catch-up and save/load integrity.
5. Define measured CPU, memory, queue, and persistence budgets from target-hardware profiling.
6. Decide which regional processes require exact actor continuity and which may use aggregate state.
7. Define safe recovery for missing/corrupt summaries and unsupported versions.
8. Establish QA fixtures for resource custody, population uniqueness, and event idempotency.

These are delegated production tasks, not new immediate questions for the Product Owner. Escalate only decisions that cross approved product or scope boundaries.

## 23. Definition of done

This specification is ready for detailed systems review when:
- Simulation fidelity levels and ownership are explicit.
- Regional state has a clear authoritative owner.
- Population, resource, route, threat, service, and knowledge continuity rules are defined.
- Activities and events are distinct and causally linked.
- Active/inactive transitions are safe and deterministic where required.
- Save/load, idempotency, and recovery requirements are testable.
- Performance constraints are measurable rather than invented.
- The MVP 0.1 exclusion is explicit and unchanged.
- All proposed details remain Proposed until reviewed and approved by the appropriate authority.

**Guiding principle: The world should continue to live beyond the player's view, but it must never become a second game that the player is forced to manage.**

---

## 12.1 Persistent regional activity and shipment identity — PROPOSED

- Regional summaries are projections of authoritative domain records, not independent copies of inventory, character, vehicle, community or district state. A regional update may change only fields owned by the domain that commits the underlying event.
- Persistent activity, shipment, route commitment, encounter and regional event records require stable owner-scoped identities. Their IDs must not be derived from district labels, display text, array order, simulation tick, runtime node IDs or current coordinates.
- A shipment has one stable shipment/transfer identity, a source-release transaction, one authoritative in-transit custody state at a time, and destination delivery/return/loss outcomes. Logistics owns the shipment record and cargo-manifest reference list, not a second quantity ledger. Each manifest line resolves to the exact Inventory stack/cargo custody record or Economy/Storage site-stock lot and quantity. Inventory owns physical item/stack quantity and custody while player- or vehicle-carried/in transit; Economy/Storage owns site stock, reservations and source/destination accounting; Vehicle owns only its physical vehicle state and derived load summary. A delivery/partial-delivery/return/loss transition uses the common transaction envelope and stable idempotency key; each committed quantity moves once. Goods are never counted at origin, in transit and destination simultaneously.
- Local player-controlled travel and abstract regional travel are mutually exclusive modes for a single journey identity. A fidelity transition preserves journey identity, elapsed progress, route decision, cargo custody and committed outcome; it cannot restart, duplicate or complete the journey twice.
- Regional event/activity definition version, persistent event-record schema, route/region definition version, world-generation revision and game build are distinct. Required unresolved journey, shipment, owner or destination references fail closed; optional presentation/rumor references may be skipped only under a declared deterministic policy.
- Deterministic macro simulation must record sufficient cause, time basis, inputs and committed result to prevent repeated evaluation from applying the same production, loss, delivery, threat or relationship consequence twice.

### 12.1 Bounded shipment and manifest lifecycle — PROPOSED

A shipment is one logical origin-to-destination custody operation; its shipment_id is distinct from journey_id, vehicle instance ID, trade-agreement ID and every transaction ID. A shipment has one active journey reference at a time. A journey may carry multiple shipment manifests subject to carrier capacity. Multi-leg transshipment, relay depots and autonomous freight-network routing are outside this bounded baseline.

A manifest is a set of reference lines, not a second inventory. Each line resolves to one exact source lot/stack/cargo record, item definition/version, quantity/unit and condition/batch reference where applicable. The same quantity cannot be referenced by two active shipments. The vehicle stores only shipment/manifest references and a derived load summary.

**Lifecycle:**
1. **Prepared:** shipment terms, origin, destination, carrier/receiver and manifest lines are recorded; no stock has moved.
2. **Reserved:** each source quantity is reserved by its owner; source stock remains at origin but is unavailable for other use.
3. **In Transit:** source release and custody transfer have committed once; physical cargo is held by the named carrier/Inventory custody record and is no longer available at origin.
4. **Partially Delivered:** one or more delivery portions have committed, while other declared quantity remains in transit or has a recorded exception.
5. **Delivered:** all declared quantity has been delivered and credited to the destination exactly once.
6. **Returned / Lost:** all remaining quantity has a committed return or causally supported loss disposition. If some quantity was already delivered, the shipment closes as **Partially Settled** with each portion's outcome preserved.
7. **Cancelled:** permitted only before any source release. After dispatch, cancellation requires a return, loss or other explicit custody disposition; it cannot erase in-transit goods.

For each manifest line, the declared quantity must reconcile across unreserved, reserved, in-transit, delivered, returned and lost portions in the owning stock/custody records. Shipment aggregate status is derived from these line outcomes, not maintained as a second independent quantity counter. A partial delivery creates a stable delivery transaction for the exact portion; it reduces in-transit custody and credits one destination once. Remaining quantity stays in transit until another delivery or an explicit return/loss transaction. Replaying any portion transaction returns its committed result and cannot credit it twice. Delay and diversion are journey/route conditions, not new cargo quantities or terminal shipment states.

**Ownership:** Economy/Storage validates and commits site-stock reservations/debits/credits; Inventory owns physical stack quantity and custody while carried or in transit; Logistics owns shipment/manifest lifecycle and transition provenance; Vehicle owns physical vehicle state and capacity; World/District owns route topology; Trade owns agreement terms and obligations. Required source, destination, carrier, route and manifest references fail closed. A missing optional presentation reference cannot block or mutate physical custody.

This is a minimal Proposed contract, not a distributed freight simulator. Exact serialized fields, line-allocation schema and transaction protocol remain implementation design work and must be failure-tested before runtime claims.

### 12.2 Manifest-line contract and custody transaction sequence — PROPOSED

The following is a logical contract, not a frozen serialized schema.

**Shipment header references:**
- world identity and stable shipment_id, plus the Logistics record-schema version;
- one exact source owner/stock reference and one destination owner/location reference;
- one carrier reference and, after dispatch, at most one active journey_id;
- optional trade_agreement reference where a commercial agreement exists;
- a collection of stable manifest-line keys unique within this shipment.

**Each manifest line identifies:**
- stable line key scoped to shipment_id (never array order);
- exact item definition ID and definition_version;
- positive declared quantity and unit;
- one exact source lot/stack/cargo reference;
- condition, quality, freshness or provenance reference where that item requires it;
- source reservation and release transaction references after those operations commit;
- current in-transit custody reference after dispatch;
- committed delivery, return or loss transaction references for any settled portions.

The declared quantity is the shipment commitment, not a second stock ledger. Delivered, returned, lost and remaining quantities are derived from committed participant transaction results; do not persist independent mutable counters in the manifest. If one item is drawn from multiple source lots/stacks, create separate manifest lines. A shipment has one destination and one active carrier/journey at a time; a different destination or multi-leg transshipment requires a separate shipment or a later approved design.

**Transaction sequence:**
1. **Prepare:** Logistics validates required identities, source availability, destination, carrier, route compatibility, item definition/version, quantity/unit and capacity. Creating a prepared record does not move stock.
2. **Reserve:** Economy/Storage reserves site stock, or Inventory reserves carried cargo, using a stable transaction identity. The quantity remains at its source but is unavailable to competing operations.
3. **Dispatch:** the source owner commits release/debit once; Inventory commits physical in-transit custody once; Logistics records In Transit only after participant results reconcile. Vehicle state changes only through its own owner and references the manifest.
4. **Partial/full delivery:** validate exact in-transit custody, destination permission and capacity. One stable delivery transaction commits the exact portion; Inventory releases in-transit custody and Economy/Storage or Inventory credits the one destination. Logistics records the committed result. Replays return that result.
5. **Return/loss:** return requires a valid receiving destination and a custody-credit transaction. Loss requires a supported causal event and an explicit terminal transaction; no silent deletion.
6. **Cancel:** before source release, abort and release reservations. After source release, cancellation alone is invalid; all remaining quantity must be delivered, returned or causally recorded lost.

A multi-owner operation follows Matrix §5.9: each participant validates and commits only its own domain state under the shared transaction identity. Logistics must not mark a shipment transition committed until all required participant results reconcile. Interrupted validated operations enter the declared recovery path; retries inspect the durable result before any write. This does not mandate a distributed transaction framework.

All required source, destination, item/version, custody and carrier references fail closed. Optional trade, rumor or presentation references may be absent only under their declared policy.
