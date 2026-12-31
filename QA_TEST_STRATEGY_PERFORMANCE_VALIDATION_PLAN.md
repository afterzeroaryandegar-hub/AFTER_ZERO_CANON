# AFTER ZERO — QA, Test Strategy & Performance Validation Plan

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: GDD.md, MVP.md, DECISIONS.md, TECHNICAL_ARCHITECTURE.md and P0_EXECUTION_PLAN.md.
- Scope: full-product quality strategy with an explicit MVP 0.1 test boundary and target-machine validation protocol.
- Target: Windows 10 PC, fully offline; Godot 4.8 Stable, Compatibility Renderer, GDScript.
- This plan defines verification methods and evidence. It does not claim that any unexecuted test has passed or expand MVP scope.

## 1. Purpose

This plan establishes how AFTER ZERO requirements are translated into reproducible tests, how evidence is recorded, how defects are prioritized, and how release readiness is evaluated.

QA must verify not only that features work in isolation, but that:
- player-facing behavior matches approved product decisions;
- systems have clear ownership and do not duplicate state;
- world and player state survive save/load correctly;
- simulation remains causal and bounded;
- controls, UI, localization and accessibility are usable;
- the game runs within the practical limits of the target machine;
- the complete experience remains fully offline;
- content and third-party assets have valid rights and provenance.

A design document, source file, successful parse, isolated test or prototype screenshot is not evidence that the full game is complete.

## 2. Authority and scope

### 2.1 Controlling sources

- GDD.md defines product behavior and final-product acceptance direction.
- MVP.md defines the approved MVP 0.1 scope and ten acceptance criteria.
- DECISIONS.md defines approved decisions and governance.
- TECHNICAL_ARCHITECTURE.md defines the approved P0/MVP technical architecture.
- P0_EXECUTION_PLAN.md defines P0 work packages and recorded P0 evidence.
- Specialist system specifications define proposed testable behavior but do not supersede approved sources.

### 2.2 Test scope classes

Every test must be labeled:
- **MVP 0.1:** required for the approved vertical slice.
- **Full product:** required later, outside MVP 0.1.
- **Technical foundation:** P0 architecture, startup, lifecycle and project validation.
- **Exploratory:** investigation or prototype evidence; not a release gate.
- **Regression:** protects previously accepted behavior.

### 2.3 Evidence status vocabulary

Use only:
- Not Run
- Blocked
- In Progress
- Pass
- Fail
- Not Applicable
- Superseded

A test cannot be Pass without a recorded result and evidence. A test cannot be Not Applicable without a documented scope reason. A source-code inspection alone cannot prove a runtime behavior unless the requirement is explicitly static.

## 3. Quality principles

1. **Traceability:** every acceptance requirement maps to one or more tests.
2. **Risk-based coverage:** test irreversible, persistent, security-sensitive and high-impact behavior first.
3. **Repeatability:** test cases have controlled setup, steps, expected results and environment records.
4. **Single source of truth:** tests verify ownership boundaries and prevent duplicated state.
5. **Fail closed:** invalid saves, unknown IDs and incompatible content must not partially corrupt a live session.
6. **Target-hardware realism:** performance is measured on the actual baseline laptop, not inferred from a stronger machine.
7. **Offline proof:** no required gameplay path may depend on network availability.
8. **Scope discipline:** tests for full-game systems do not become MVP implementation commitments.
9. **Player-centered quality:** usability, clarity, fairness and accessibility are tested alongside code correctness.
10. **Honest reporting:** test coverage, pass rates and performance claims include limitations.

## 4. Quality model

Quality is evaluated across these dimensions:

| Dimension | Primary question |
|---|---|
| Functional correctness | Does the feature produce the approved result? |
| Integration correctness | Do connected systems agree on state and ownership? |
| Persistence integrity | Does saved state restore exactly once and safely? |
| Determinism | Do controlled inputs and seeds produce reproducible outcomes where required? |
| Performance | Does the game remain responsive within target constraints? |
| Stability | Does it avoid crashes, hangs, runaway memory or unrecoverable states? |
| Usability | Can players understand and operate the experience? |
| Accessibility | Are essential cues and controls usable through supported alternatives? |
| Localization | Do text, layout, fonts and RTL behave correctly? |
| Content quality | Are assets, narrative and world rules coherent and licensed? |
| Offline integrity | Does the full intended session function without network access? |

## 5. Test architecture and levels

### 5.1 Static validation

Use automated checks for:
- project structure and required configuration;
- GDScript parse/static errors where supported;
- stable ID uniqueness;
- content schema validity;
- localization key completeness;
- asset reference integrity;
- prohibited dependencies or accidental network calls;
- formatting and documentation consistency.

Static validation does not prove gameplay behavior or performance.

### 5.2 Unit tests

Test pure rules and bounded components independently:
- health and need calculations;
- inventory stack and capacity rules;
- interaction eligibility;
- item consumption;
- zombie perception thresholds and stimulus classification;
- deterministic random streams;
- transaction idempotency;
- save-envelope validation;
- version and content ID checks;
- time-step and pause rules.

Unit tests should avoid requiring a full scene unless the behavior fundamentally depends on engine objects.

### 5.3 Integration tests

Test system contracts:
- Player movement with camera and collision;
- interaction controller with doors, containers and Safehouse;
- inventory with scavenging and consumption;
- combat hit validation with health and zombie state;
- world time with needs and rest;
- SaveCoordinator with all registered snapshot providers;
- UI state updates from authoritative gameplay signals;
- sound stimulus production with zombie perception;
- economy/storage with production and transport in later phases.

### 5.4 Scene/runtime tests

Validate:
- clean project import;
- main-scene startup;
- scene-tree entry and teardown;
- actor instantiation and dependencies;
- collision and navigation in representative geometry;
- focus loss/minimize pause behavior;
- input and camera behavior;
- repeated scene/session start and stop.

### 5.5 End-to-end tests

An end-to-end test executes a meaningful player journey from initial state to outcome. MVP requires at least one complete approved loop:
start → explore → scavenge → encounter threat → choose combat/stealth/escape → manage Hunger/Thirst → return to Safehouse → save → reload → continue.

The test must verify state at each boundary, not merely reach the final screen.

### 5.6 Exploratory and usability tests

Use structured play sessions to identify:
- confusing prompts;
- unreadable threats;
- poor camera framing;
- unclear resource consequences;
- unfair perception behavior;
- excessive UI friction;
- unclear failure feedback;
- repetitive or exhausting survival pressure.

Record observations separately from reproducible defects. A subjective preference is not automatically a bug.

## 6. Requirements traceability

Maintain a traceability register with:
- requirement ID;
- source document and exact section;
- authority status (Approved/Proposed);
- scope class;
- owning system;
- test case IDs;
- latest status;
- evidence reference;
- known limitation;
- approving reviewer.

### 6.1 Traceability rules

- Approved requirements must have test coverage before release acceptance.
- Proposed requirements may have exploratory tests, but cannot be treated as release obligations until approved.
- One test may cover multiple requirements only if each result is explicitly asserted.
- A test that merely starts the game does not cover all gameplay requirements.
- Any requirement change must update linked tests and expected results.
- Orphan tests without a requirement or investigation purpose should be reviewed for removal.


### 6.1.1 Test-case label scope and central traceability — Proposed

The IDs printed in specialist test tables in this document (for example DIA-KNOW-*, SURV-INF-*, ENV-AGR-*, LOG-ENV-*, LOG-STK-*, CRAFT-TXN-*, CONS-TXN-*, TRADE-TXN-*, RESERVE-TXN-*, BLD-CLR-*, BLD-GRAPH-*, ACT-MOVE-* and ACT-CLEAR-*) are **document-local test-case handles**. Their prefixes group test intent within this QA plan; they do not independently register global content namespaces, persistent game IDs, or new central acceptance-ID families.

The central acceptance traceability families remain MVP-AT-* and QA-FT-* as mapped by CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md §3.2 and MVP_ACCEPTANCE_TEST_TRACEABILITY.md. A specialist test handle becomes part of a release/acceptance trace only when an explicit traceability-register row links it to a requirement ID, exact owner/source section, authority/scope status, central acceptance case where applicable, evidence and reviewer. A local handle alone does not make a Proposed full-product test an MVP obligation or an executed test.

Other test-design documents may use their own scoped handles (for example MVP-TX-*, MVP-TIME-*, MVP-SAVE-*, CONTENT-ID-*). Their owning document defines the local grammar and purpose; cross-document use must cite the owner and exact case, not infer a globally registered prefix. If a future governance decision requires a new central QA family, update the QA owner, identity contract and full roster register together, enumerate every use site, and define compatibility/retirement behavior before treating it as registered.


### 6.2 Dialogue-to-knowledge effect integration — PROPOSED full-product tests

These tests provide traceability for DIALOGUE_CONVERSATION_BIBLE.md §12.5 and PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md §§6.6–7.4, 12.1. They are exploratory/full-product integration tests, not MVP 0.1 acceptance criteria, not evidence of implementation, and do not approve new gameplay scope.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| DIA-KNOW-000 | Static validation of production dialogue asset IDs and InformationGrant/InformationCheck references | All registered IDs are unique and resolve exactly once; each effect has exact target ID/version, typed class, explicit recipient/holder scope, provenance and owner route; required missing/incompatible refs are reported at asset/node/effect level, optional refs declare fallback, and no retired/legacy alias or implicit substitution is accepted. |
| DIA-KNOW-001 | Grant targets a valid named recipient and exact knowledge/claim definition version | Correct owner validates and commits only the typed record for the declared recipient; evidence includes definition/version, acquisition/effect event ID, source/provenance and owner transaction. Invalid or unresolved required references fail closed. |
| DIA-KNOW-002 | Grant is presented in a group/faction conversation with multiple nearby or rostered characters | Only explicitly named eligible recipients acquire personal knowledge; no proximity-, membership-, speaker-, or faction-wide broadcast. Institutional reports remain Community/Faction-owned and do not unlock personal procedures. |
| DIA-KNOW-003 | Re-enter, retry or replay the same dialogue grant/acquisition event | Existing committed outcome is returned/reused; no duplicate holder record, duplicate progress, or second application under the same event/effect identity. |
| DIA-KNOW-004 | Save and restore after a committed grant, including optional/missing and required/incompatible references | Exact holder, definition/version, acquisition event and provenance survive restore; required unresolved references preserve recoverable source data and fail closed, while optional effects use only their declared fallback; restore/re-entry does not duplicate the effect. |

### 6.3 Survival bite/infection state-machine integration — PROPOSED full-product tests

These cases provide central traceability to PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md §§3.7, 9.1–9.8, 12.1–12.4 and 14.6–14.7, GDD.md §8, ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md §§4.5, 9.3–9.3.1, and COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md §§9.1–9.4. They are full-product tests, not MVP 0.1 acceptance criteria or evidence of implementation.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| SURV-INF-001 | Validated bite contact, repeated collision callbacks, animation overlap and event replay | One stable bite-contact identity produces exactly one physical bite-damage application and one unresolved-infection count increment; ordinary attacks, scratches, proximity and blood contact do not create infection. |
| SURV-INF-002 | Bite aggregation across Suspicious/Active thresholds and elapsed-time progression | Counts 1/2–4/5+ map to Suspicious/Active/Critical; the first validated bite starts the single 24-hour pre-critical deadline, later bites do not reset it, and the 48-hour Critical deadline starts at the defined transition. |
| SURV-INF-003 | Doctor and special-medicine eligibility at each infection stage | Doctor treatment takes 12 hours and completes only while Suspicious/Active and before both disqualifying boundaries; special medicine immediately resolves Suspicious/Active/Critical; doctor cannot treat Critical; physical bite-wound treatment does not resolve infection. |
| SURV-INF-004 | Save/restore around bite events, warning thresholds, treatment and Critical expiry | Bite count, stage, deadlines, one-shot warnings, treatment and medicine consumption restore deterministically; no event, damage, warning or treatment is duplicated; expired Critical remains irreversible/fatal. |

### 6.4 Environment–Agriculture–Regional Simulation integration — PROPOSED full-product tests

These cases trace WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md §§4.1–4.3, 5.2, 6.4, 7.1–7.5, 13.2 and 16.4; AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md §§4.1, 6.4.3–6.4.4, 6.7, 13.1–13.2 and 17.1; WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md §§4–5, 10 and 17.5; and ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md §7.1.2. They are proposed full-product tests, not MVP 0.1 acceptance criteria or evidence of implementation.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| ENV-AGR-001 | Derive the seven-day effective-rainfall band for a crop plot from timestamped Environment precipitation history and authored plot exposure/shelter/runoff context | Environment supplies weather/time observations; World/Building supplies plot context; Agriculture alone derives the plot-cycle none/partial/adequate band and existing 0%/25%/50% offset. No duplicated weather record or global-plus-local double application occurs. |
| ENV-AGR-002 | Compare irrigation demand offset with captured rainwater and Economy stock accounting | Rainfall offset reduces crop demand only; no physical litres, inventory or WDSU are credited. Captured rain enters Economy stock only through one explicit capture/storage transaction, and the same water volume is not counted in both paths. |
| ENV-AGR-003 | Advance crop and weather state across active, near-region and inactive simulation, save/restore and fidelity transitions | The authoritative world-time interval is evaluated once; Environment weather history, Agriculture crop-cycle progress and any output claim retain their owners and provenance; active and aggregate representations never advance the same interval twice or produce divergent duplicate output. |

### 6.5 Storage freshness and weather-route journey integration — PROPOSED full-product tests

These cases trace ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md §§9.1–9.4/16.4/17.1–17.6, ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md §§7.3/9/14–15, ITEM_RESOURCE_CONTENT_CATALOG.md §§8.3–8.4/9.1.1/9.3/14, VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md §§3/9/13/15.1, WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md §§8.1/10/14–17 and WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md §§4.1–4.3/16.4. These are Proposed full-product tests, not MVP 0.1 acceptance criteria or evidence of implementation.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| LOG-ENV-001 | A perishable food batch moves from production/site stock to player or vehicle custody, into transit, between ordinary and powered cold storage, through power loss, save/restore and delivery | One Economy/Storage-owned batch identity and exposure accumulator persist across every custody/storage transition. Only the authoritative SimulationClock advances freshness; powered cold storage applies the defined rate only while valid; power loss preserves accumulated state and resumes ordinary rate without reset or instant jump. Inventory stores custody/quantity plus a batch reference, never a second freshness clock or condition copy. |
| LOG-ENV-002 | Spoilage occurs while food is carried or in transit and the shipment is partially delivered, interrupted, returned or restored | Economy/Storage commits the batch freshness transition once; Inventory custody and Logistics manifest/journey references reconcile independently. Delivered, remaining, returned, damaged or lost quantities are accounted once; no duplicate batch quantity, freshness transition, source stock or destination credit appears after replay/restore. |
| LOG-ENV-003 | Weather or surface conditions change during local driving and an abstract regional journey, including route replan and local/abstract fidelity handoff | Environment supplies weather/surface inputs; World/District remains sole route-topology owner; Navigation/Regional Simulation resolves route viability/estimates; Logistics alone advances persistent journey progress. One journey identity and route-version tuple survive handoff; local and regional modes never advance the same interval twice, and a weather/route consequence is not independently reapplied by Vehicle, Logistics and Regional Simulation. |

### 6.6 Food/water physical-stock and shipment manifest reconciliation — PROPOSED full-product tests

These cases trace AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md §§6.4.4/6.6/8.3.2–8.3.3, ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md §§6.1–6.3/7.1.2/7.1.6/9.3/17.1–17.6, ITEM_RESOURCE_CONTENT_CATALOG.md §§2.2/9.1.1/9.3/14.5 and WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md §§12.1–12.2/17. These are Proposed full-product tests, not MVP 0.1 acceptance criteria or evidence of implementation.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| LOG-STK-001 | Crop harvest and animal-output claims are committed to a valid destination, including retry, interruption, insufficient capacity and save/restore | Agriculture owns one cycle/group output claim and emits one stable production identity. Economy/Storage creates site stock, or Inventory creates carried custody, exactly once after destination validation. A retry/restore cannot create a second output; failed capacity/commit leaves the claim pending or recoverable without free or lost stock. |
| LOG-STK-002 | Safe/unsafe water and food move through reservations, production use, consumption, processing and community FDSU/WDSU projections | FDSU/WDSU are derived planning projections, never additional physical stock. A reservation removes its quantity from accessible supply once; irrigation/animal-care bulk litres remain physical Economy/Infrastructure stock and do not become drinking WDSU without validated treatment. Processing is supply-neutral; rain offsets and captured water cannot count the same volume twice. |
| LOG-STK-003 | One manifest line is split across partial delivery, further delivery, return/loss, interruption and restore; test source quantity from multiple lots/stacks | Each source lot/stack is represented by its own stable manifest line. For every line, reserved + in-transit + delivered + returned + causally lost portions reconcile to the committed declared quantity; each portion has one idempotent transaction. Logistics derives aggregate shipment status from committed results and holds references only; no duplicate mutable quantity ledger, double source debit, destination credit or cargo custody is permitted. |

### 6.7 Crafting, production and consumable transaction integrity — PROPOSED full-product tests

These cases trace CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §§6.1–6.2/19.1/21.1, ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md §§8.1/17.1–17.6, ITEM_RESOURCE_CONTENT_CATALOG.md §§7.4/9.3/13/14.5/16.2 and PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md §§12.4/14.7. These are Proposed full-product tests, not MVP 0.1 acceptance criteria or evidence of implementation.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| CRAFT-TXN-001 | A multi-input work order reserves materials from more than one authoritative source, progresses through staged consumption, pauses, is cancelled or invalidated, and is restored | Each input reservation is owned by its source system and bound to the work-order ID. Reserved quantities cannot be spent elsewhere. Only the declared stage consumes inputs; cancellation returns only unconsumed portions, and any recoverable partial output follows the exact recipe rule. Restore resumes the same work order/reservations and never repeats a stage debit. |
| CRAFT-TXN-002 | A completed work order is retried, receives duplicate completion events, crosses local/aggregate simulation fidelity and is saved/restored around output commit | One stable output claim and transaction ID produce exactly one destination quantity after destination validation. Pending restore reuses the original transaction identity; committed restore recognizes the existing result. No duplicate output, second source debit, free output or lost committed output occurs. |
| CONS-TXN-001 | A consumable use is interrupted or fails validation/effect commit, then retried or replayed after save/restore; include Survival-owned effects and treatment resources | Exact item ID/version, quantity, custody, actor preconditions and owning-system effect are validated before commit. Failure leaves item quantity and gameplay state unchanged. Success commits one item debit and one owner-authoritative effect as one logical transaction; replay cannot consume twice, apply effect twice or apply effect without consumption. Treatment resources follow the same single-use rule. |

### 6.8 Trade agreement, shipment and credit settlement integrity — PROPOSED full-product tests

These cases trace ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md §§10.3–10.7/17.1–17.6, FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md §§5.6/6.4/14.1, VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md §§9.2/15.1 and ITEM_RESOURCE_CONTENT_CATALOG.md §§12/14.5. These are Proposed full-product tests, not MVP 0.1 acceptance criteria or evidence of implementation.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| TRADE-TXN-001 | A quote is accepted, then its validity, source stock, authority or route assumptions change before reservation/dispatch; the player retries or reloads | Acceptance creates only the commercial agreement record. No stock moves before owner-validated reservation and dispatch. Stale terms are revalidated/renegotiated. Duplicate acceptance/reservation requests do not create duplicate commitments or reserve the same quantity twice. |
| TRADE-TXN-002 | A multi-line or multi-shipment agreement is dispatched, partially delivered, interrupted, rerouted, returned or lost; destination accepts only part of a line | Each manifest line has one source/custody/destination reconciliation. Destination credit equals only accepted delivered quantity; remainder stays in transit, returns or becomes a recorded loss/dispute. Agreement totals are projections of committed shipment outcomes; no duplicated stock/cargo ledger exists. |
| TRADE-TXN-003 | A deferred barter/credit obligation is created, partially fulfilled by delivery/service, disputed, compensated and restored/replayed | Obligation identity and terms are stable. A delivery/authorized performance discharges only its evidenced fulfilled portion; reservation, dispatch or promise alone does not settle it. Replayed settlement cannot discharge a portion twice. Corrections append linked compensating events and preserve immutable history. |

### 6.9 Community reserve, allocation and rationing integrity — PROPOSED full-product tests

These cases trace FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md §§5.2–5.5/14.1/19, ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md §§12.1–12.5/17.1–17.4, CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md §§4.1/5.9 and WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md §§7.1–7.3/17.2–17.3. These are Proposed full-product tests, not MVP 0.1 acceptance criteria or evidence of implementation.

| Test ID | Scenario | Required result / evidence |
|---|---|---|
| RESERVE-TXN-001 | Two services, work orders or policy requests concurrently target the same settlement stock while a protected reserve and existing reservation are active | Economy/Storage validates one authoritative available quantity and commits unique reservations. Combined reservations cannot exceed eligible stock; policy/community records contain references only. A rejected/stale request leaves stock and existing reservations unchanged. |
| RESERVE-TXN-002 | Emergency override, rationing, policy change, expiry or cancellation occurs during save/restore and macro-to-active fidelity transition | Only authorized scoped decisions can override protected reserve; reason, beneficiary/purpose, limit and review/expiry are recorded. Release affects only the request's unconsumed reservation. Replayed evaluation/override cannot reserve or issue twice; FDSU/WDSU coverage and the existing 2/3/4-day thresholds remain projections/policy, not additional stock. |
| RESERVE-TXN-003 | Allocated food/water is partially issued, consumed, transferred, substituted or spoiled; compare physical items, safe-water validation and regional aggregate | Reservation, physical custody, delivery, consumption and spoilage reconcile once through their owner transactions. Unused allocation is released or remains reserved explicitly; physical water is not counted as safe WDSU without validation. Aggregate simulation and community reports cannot duplicate or create stock, and Survival effects apply only to committed consumption. |

## 7. MVP 0.1 acceptance test suite

The following suite maps directly to MVP.md. The requirement-to-owner/test/evidence mapping is maintained in [MVP_ACCEPTANCE_TEST_TRACEABILITY.md](MVP_ACCEPTANCE_TEST_TRACEABILITY.md). It is the required vertical-slice acceptance baseline; detailed implementation tests may be added without expanding scope.

### MVP-AT-01 — Complete session start and finish

**Setup:** clean approved MVP build and valid new-session state.

**Steps:**
1. Launch the game offline.
2. Start a new session.
3. Enter the authored neighborhood.
4. Complete the core loop.
5. Reach a valid session end/return state.

**Expected:**
- session initializes without required network access;
- player and world are instantiated correctly;
- no critical blocker prevents completion;
- session teardown is clean.

### MVP-AT-02 — Movement and camera

**Steps:**
1. Move in each configured direction.
2. Change movement direction.
3. rotate and adjust camera using implemented controls;
4. move near static geometry and through the test neighborhood.

**Expected:**
- movement is controllable and camera-relative as designed;
- player collision is consistent;
- camera remains elevated-oblique and readable;
- no unintended wall/floor penetration occurs.

### MVP-AT-03 — Building entry and scavenging

**Steps:**
1. Approach a valid building/interactable.
2. enter and exit through an available route;
3. interact with a loot container;
4. collect a supported item.

**Expected:**
- interaction prompts and eligibility are correct;
- building entry/exit is spatially coherent;
- collected item appears once in inventory;
- invalid interaction does not mutate state.

### MVP-AT-04 — Inventory and consumption

**Steps:**
1. Collect supported food/water items.
2. inspect inventory quantity;
3. consume one supported item;
4. attempt an invalid or unavailable consumption if supported.

**Expected:**
- quantities and item identity are correct;
- consumption applies the correct survival change once;
- item count changes only after success;
- failure preserves the item and explains the known reason.

### MVP-AT-05 — Zombie perception, pursuit and attack

**Steps:**
1. Start from a controlled encounter setup.
2. remain outside perception;
3. enter visual or auditory detection conditions;
4. break line of sight or move away;
5. allow search/pursuit behavior;
6. receive or avoid a validated attack.

**Expected:**
- zombie detects only through supported perception;
- pursuit follows traversable geometry;
- last-known location behavior is bounded and causal;
- attack damage occurs only after valid contact;
- no wall vision, teleportation or unsupported senses occur.

### MVP-AT-06 — Combat, stealth and escape choice

**Steps:** execute one representative route for each supported response.

**Expected:**
- at least one defense/combat method works;
- stealth can avoid or reduce detection under valid conditions;
- escape and route change remain viable;
- combat is not the only valid path.

### MVP-AT-07 — Hunger and Thirst

**Steps:**
1. advance authoritative game time;
2. observe Hunger and Thirst state;
3. consume food/water;
4. compare state before and after consumption.

**Expected:**
- both needs progress according to approved MVP rules;
- player receives understandable feedback;
- consumption updates the authoritative state;
- pause and rest behavior do not create independent clocks.

### MVP-AT-08 — Safehouse return and rest

**Steps:**
1. reach Safehouse;
2. interact using the approved contract;
3. execute supported rest behavior;
4. return to gameplay.

**Expected:**
- Safehouse interaction is valid and contextual;
- rest advances the authoritative clock using the approved rule;
- session lifecycle and pause behavior remain consistent.

### MVP-AT-09 — Save/Load reliability

**Steps:**
1. create a session with known player, needs, inventory, world and zombie state;
2. save;
3. change state;
4. load the saved generation;
5. compare all required values;
6. repeat with a damaged newest generation.

**Expected:**
- restored state matches the validated snapshot;
- no duplicate or lost items;
- invalid snapshots do not partially mutate the session;
- fallback behavior uses a valid prior generation where available;
- unknown versions fail safely.

### MVP-AT-10 — Vertical-slice value

This is a structured product review, not a code assertion.

Reviewers assess:
- whether the loop creates meaningful choices;
- whether controls and camera support the intended experience;
- whether threat behavior is understandable and fair;
- whether survival pressure is meaningful without excessive micromanagement;
- whether the slice demonstrates a credible foundation for later expansion.

Record reviewer, build, play duration, observations, blockers and decision. Do not convert subjective review into a fabricated numeric score.

## 8. Persistence and recovery test strategy

Save/load is a high-risk system because it can corrupt long-running play or duplicate resources.

### 8.1 Required save cases

- save with a new session and minimal state;
- save after item pickup and consumption;
- save with doors and containers changed;
- save during a zombie encounter;
- save after damage and recovery;
- save after rest/time advancement;
- save with multiple generations present;
- save when disk write or validation fails;
- load with a truncated envelope;
- load with checksum mismatch;
- load with missing required field;
- load with invalid ID/range;
- load with unknown schema/content version;
- load after an interrupted write;
- load after the newest generation is damaged.

### 8.2 Atomicity and idempotency

- A transaction either commits fully or does not commit.
- A retry cannot duplicate a committed pickup, consumption or state transition.
- Save snapshot validation occurs before mutating the active session.
- Restore order is explicit and deterministic.
- The last known-good generation is not deleted before a new generation is validated.
- Corrupt data produces a controlled error, not a partial world.

### 8.3 Full-product community transition persistence cases — FUTURE, NOT MVP

The following cases are required when the full-product community systems are implemented. They do not expand the approved MVP save contract.

| Test ID | Transition | Required result |
|---|---|---|
| QA-FT-COM-01 | Recruitment commit / rejected admission | Accepted recruitment updates membership, one sleeping assignment and one supplier ledger once. Rejection or failed validation changes none of them. |
| QA-FT-COM-02 | Guest admission / departure / conversion | Guest is not a full member; exactly one host, slot and support owner exist. Departure releases the slot/obligation once; conversion atomically replaces guest status with membership. |
| QA-FT-COM-03 | Travel support handoff | Before acceptance, previous supplier remains responsible. Successful handoff changes owner once; retry, duplicate event or interruption cannot create double charge or an unsupported gap. |
| QA-FT-COM-04 | Player-created community formation | Only accepted members and physically transferred stock enter the new community. Source membership, bed and stock ledgers are debited once; no inherited or duplicate reserve appears. |
| QA-FT-COM-05 | Save/load across transition boundary | Restore yields the complete pre-commit or post-commit state. No partial membership, duplicate bed, duplicate stock, duplicated demand or lost support obligation is permitted. |

These cases require stable transition/event identity, deterministic restore ordering and idempotent replay. Exact ID/key schema is a technical integration deliverable; this document does not invent its implementation format.

### Future content compatibility

For full-product content:
- stable IDs and content versions must be validated;
- removed content must have an explicit policy;
- migrations require authored, tested migration code;
- unknown content must not be silently replaced by a different item or entity;
- version compatibility must be declared, not inferred.

No schema migration is authorized merely because a future design document proposes one.

## 9. Simulation and determinism tests

### 9.1 Time

- fixed-step progression remains bounded;
- pause stops gameplay time where approved;
- focus loss/minimize/suspend pauses and does not auto-resume;
- frame drops do not cause runaway catch-up;
- sleep/rest uses the approved time multiplier;
- systems share the authoritative clock.

### 9.2 Randomness

Where deterministic behavior is required:
- use independent subsystem RNG streams;
- record seed and relevant version;
- ensure unrelated systems do not consume another subsystem's random sequence;
- verify reproducibility from the same inputs and versions;
- treat content/generator version changes as compatibility-relevant.

### 9.3 Regional simulation

Full-product tests should compare active, near and distant simulation outcomes for equivalent elapsed time. Aggregated simulation may simplify detail but must preserve the meaningful cause and result. It must not create resources, teleport actors or resolve events without a valid rule.

### 9.4 Event queues

- events execute once;
- ordering is deterministic where required;
- expired events are removed safely;
- duplicate scheduling is rejected or coalesced;
- save/load does not replay committed events;
- event storms are bounded and observable.

## 10. AI, combat and fairness QA

### 10.1 Perception

Test:
- visual range and field of view;
- line-of-sight obstruction;
- hearing by stimulus class and strength;
- environmental masking;
- stale clue expiration;
- multiple stimuli priority;
- no omniscient tracking;
- no detection through unsupported geometry.

### 10.2 Navigation and movement

Test:
- reachable and unreachable destinations;
- narrow passages and door states;
- obstacle collision;
- crowd pressure only where implemented;
- movement on slopes and uneven surfaces;
- no pathing through solid obstacles;
- bounded recovery from navigation failure.

### 10.3 Combat

Test:
- attack anticipation, active window and recovery;
- contact validation;
- hit location rules;
- damage application exactly once;
- interruption and knockdown;
- player damage and death;
- weapon durability only for supported equipment;
- ammunition and noise stimulus for supported firearms.

### 10.4 Fairness review

A valid encounter should allow the player to infer:
- what caused detection;
- where the last known threat direction/source is, when reasonably observable;
- why an attack succeeded or failed;
- which escape or defensive options remain.

Do not reveal hidden information solely to make tests easier.

## 11. UI, input and accessibility QA

Use the UX/UI specification as the detailed source for screen behavior.

Test:
- all MVP controls and prompts;
- keyboard/mouse navigation;
- controller focus behavior when implemented;
- active-device switching;
- focus retention after modal close;
- no accidental action on disconnect;
- UI scaling and supported resolutions;
- color-independent status cues;
- subtitle behavior where present;
- audio category controls where present;
- Persian RTL strings and mixed-direction content;
- missing localization fallback;
- no raw localization keys in production;
- no clipped or inaccessible critical controls.

Accessibility testing must distinguish a presentation accommodation from a gameplay rule change.

**Full-product community-management UI cases — FUTURE, NOT MVP:**

| Test ID | Scenario | Required result |
|---|---|---|
| QA-FT-UI-COM-01 | Stable community with no urgent exception | Summary remains compact; routine NPC work proceeds without unnecessary player approvals. |
| QA-FT-UI-COM-02 | Food/water approaches protected reserve | UI identifies affected community, coverage estimate, known cause and feasible responses; no raw stock spreadsheet is required. |
| QA-FT-UI-COM-03 | Recruitment/guest request is blocked | UI states the missing bed/reserve condition; it does not imply admission or create capacity. |
| QA-FT-UI-COM-04 | Traveller support handoff is pending | Previous supplier remains visibly responsible until acceptance is confirmed. |
| QA-FT-UI-COM-05 | Delegated work is delayed/blocked | Owner, blocker, expected delay and actionable player decision are clear without exposing hidden AI scores. |

These cases validate the proposed full-game UX §8.3 contract and are not MVP acceptance requirements.

## 12. Audio QA

Use `AUDIO_MUSIC_SOUNDscape_BIBLE.md` for current detailed audio event, stimulus/presentation separation, accessibility, asset-rights and mix requirements. `AUDIO_MUSIC_SOUND_DESIGN_BIBLE.md` is a legacy overview and is not the controlling detailed specification.

Test:
- gameplay stimulus independent of audio volume;
- mute settings do not alter zombie hearing;
- missing sound assets do not block simulation;
- one gameplay event produces one stimulus;
- critical cues remain distinct in the mix;
- repeated voices and effects are bounded;
- persistent alarms resume without duplicate stimuli;
- weather ambience agrees with authoritative environment state;
- subtitles or visual cues do not reveal unfair hidden information;
- all shipped assets have documented commercial-use rights.

## 13. Content and world QA

Full-product content tests should cover:
- district family identity and navigation;
- building exterior/interior consistency;
- stable landmark and building IDs;
- loot/resource distribution and no unlimited restocking;
- persistent destruction and changed interactables;
- authored vs generated content constraints;
- world-seed reproducibility;
- no mandatory single resource source without a valid alternative;
- narrative knowledge, rumor and truth separation;
- faction and character continuity;
- asset license and provenance records.

Content review includes both automated validation and human inspection.

### 13.1 Building blockout and spatial traversal QA — Proposed full-product catalogue

The building brief §10.24–§10.27 defines the spatial authoring contract and candidate dimensional schedule. The following test IDs are the QA traceability handles for that work. They are **Proposed exploratory/full-product tests**, not MVP acceptance criteria, not evidence of implementation, and not a requirement that every building support every traffic pattern.

| Test ID | Source / requirement | Test focus | Required evidence |
|---|---|---|---|
| BLD-CLR-001 | Building brief §10.26–§10.27 | Largest applicable actor through the narrowest doorway and single-file corridor | Actor profile/version, portal state, measured effective clear width/height, collision overlay, bidirectional route trace |
| BLD-CLR-002 | Building brief §10.27 | Player–zombie opposing passage where authored | Both profile versions, margin/separation inputs, repeated trials, contact/deadlock observations, route trace |
| BLD-CLR-003 | Building brief §10.27 | Player–survivor shared passage where authored | Survivor route requirement, both profiles, repeated trials and evidence that passing is or is not required |
| BLD-CLR-004 | Building brief §10.26–§10.27 | Tightest turn, junction and door-to-corner approach | Swept-envelope overlay, approach/stop/turn trace, no trapping or wall penetration |
| BLD-CLR-005 | Building brief §10.26–§10.27 | Adjacent door leaves, portal access and interaction states | Door-state matrix, leaf/collision sweeps, interaction envelope and no access-state overlap |
| BLD-CLR-006 | Building brief §10.26–§10.27 | Fixture interaction approach while preserving mandatory egress | Fixture/access overlay and continuous egress route in the restrictive authored state |
| BLD-CLR-007 | Building brief §10.26–§10.27 | Threshold, ramp, stair, landing and headroom | Measured rise/run/grade, landing/section evidence and ascent/descent/turn results |
| BLD-CLR-008 | Building brief §10.26–§10.27 | Interior-to-exterior approach and retreat | Continuous route trace with door states, yard props and no prop-created pinch point |
| BLD-CLR-009 | Building brief §10.26–§10.27 | Camera readability in constrained interiors | Supported camera configuration, recorded view sweep, player/threat/portal/interactable legibility observations |

Execution rules:
- Select only test cases applicable to the building's graph, placed variant, actor traffic and authored routes. A test marked NOT APPLICABLE requires a recorded design reason.
- Treat all §10.27 margin/separation calculations as sensitivity inputs until the relevant actor profile owner approves them; never convert a calculated width into a pass criterion without its profile/version and route context.
- Record build hash, blockout revision, graph/placed-variant IDs, stable room/portal IDs, actor profile versions, posture, door state, route direction, measured dimensions, camera setup where relevant, outcome, evidence and defect owner.
- A static plan, graph-connectivity check, screenshot or dimension table alone cannot pass a traversal test. Runtime collision/navigation/camera claims require execution in a versioned build.
- These tests do not create an MVP requirement, authorize a new actor capability, approve a building for production, or change the product scope.

### 13.2 Per-archetype graph and blockout readiness QA — Proposed full-product catalogue

The companion `BUILDING_ARCHETYPE_BLOCKOUT_READINESS_AUDIT.md` defines archetype-specific pre-blockout risks and decision gates. These IDs provide one traceability handle per proposed graph. They are exploratory/full-product tests, not MVP acceptance criteria and not evidence that any graph or blockout has passed.

| Test ID | Building graph | Test focus | Required evidence |
|---|---|---|---|
| BLD-GRAPH-001 | Starting home | Entry/living retreat; bedroom and optional-storage branches; opening-camera readability | Graph/variant identity, door states, bidirectional route trace, camera sweep |
| BLD-GRAPH-002 | Community shelter | Shared-hub orientation, all branches, sleeping-room privacy and exterior egress | Instantiated branch list, access matrix, route/camera evidence; treatment room remains absent |
| BLD-GRAPH-003 | Medical small center | Reception branches, treatment variants and restricted medical storage | Optional node/edge pairing, access states, interaction approach and route evidence |
| BLD-GRAPH-004 | General grocery | Public sales route, shelf aisles and restricted stock/optional office | Aisle route traces, stock access, door states and camera sweep |
| BLD-GRAPH-005 | Main workshop | Bay work envelope, tools/materials/service branches and pedestrian egress | Measured work/egress envelope, route trace, fixture and camera evidence |
| BLD-GRAPH-006 | Warehouse storage | Loading/storage return, rack aisles and pedestrian/handling separation | Aisle measurements, route traces, restriction states and storage identity |
| BLD-GRAPH-007 | Municipal utility | Control-to-utility/storage traversal and apparatus egress | Approved semantic disposition, apparatus clearance, restricted access and return trace |
| BLD-GRAPH-008 | Small farmstead | House/yard routes, authored exterior access and omission of isolated utility candidate | Placed graph revision, site endpoint classification, stable anchors and egress evidence |
| BLD-GRAPH-009 | Detached/row houses | Per-unit identity, party walls, optional storage/stair and floor mapping | Stable unit keys, variant matrix, no cross-unit route and stair/egress evidence |
| BLD-GRAPH-010 | Small apartment block | Shared core, every unit entry, stair landing and symbolic unit expansion | Stable unit-key expansion, floor/door matrix, route/camera sweep and profile variant disposition |
| BLD-GRAPH-011 | Local pharmacy | Public counter route and restricted medical-storage access | Access matrix, interaction approach, storage ownership and no unintended treatment interaction |
| BLD-GRAPH-012 | Hardware/general goods | Customer route, stock egress and optional service-node variant | Service-node role disposition, optional pairing, shelf clearance and camera evidence |
| BLD-GRAPH-013 | Small service office | Reception egress, records restriction and optional corridor/office pair | Optional pair identity, access matrix, records ownership and route trace |
| BLD-GRAPH-014 | Garage/vehicle repair | Bay-to-yard site route and pedestrian egress independent of vehicle placement | Site endpoint classification, pedestrian route, and vehicle envelope only if vehicle workflow is authored |
| BLD-GRAPH-015 | Agricultural shed | Entry/bay/work/storage route and work-area semantic role | Work-node disposition, bay/storage role, measured clearance and egress trace |
| BLD-GRAPH-016 | Roadside service stop | Public/service/stock route, optional bay and exterior retreat | Service-node disposition, stock relationship, optional bay pairing and approach/retreat trace |
| BLD-GRAPH-017 | Small watch post | Shelter/post composition, observation sightline and safe retreat | Chosen placed variant, sightline sweep, access states and retreat evidence |
| BLD-GRAPH-018 | Large industrial shell | Exterior-only envelope versus limited-access interior representation | Approved graph/schema disposition, node-kind evidence and explicit portal/return route if interior exists |

Execution rules:
- Select the test only when its building variant is actually authored. NOT APPLICABLE requires a design-grounded reason.
- Record graph/definition version, placed instance and variant IDs, stable room/portal keys, actor profile versions, door/access states, route direction, measured dimensions, camera configuration, build hash, outcome, evidence and defect owner.
- A graph-connectivity or JSON-reference check is static evidence only. It cannot pass physical traversal, collision, camera, interaction, save/restore or performance acceptance.
- All dimensional inputs remain Proposed until the actor-profile owner approves the profile and the versioned blockout passes the applicable BLD-CLR tests.
- These tests do not create an MVP requirement, authorize a new room archetype, or approve any building for production.

### 13.3 Building portal access, egress and persistence QA — Proposed full-product catalogue

The companion `BUILDING_PORTAL_ACCESS_EGRESS_PERSISTENCE_AUDIT.md` defines the graph-level bridge and access-state findings. These tests are future/full-product exploratory coverage, not MVP acceptance criteria and not executed evidence.

| Test ID | Building graph | Required focus | Required evidence |
|---|---|---|---|
| BLD-ACCESS-001 | building.def.residential.starting_home | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-002 | building.def.residential.community_shelter | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-003 | building.def.medical.small_center | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-004 | building.def.commercial.general_grocery | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-005 | building.def.industrial.main_workshop | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-006 | building.def.industrial.warehouse_storage | Exterior return through `loading.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-007 | building.def.industrial.municipal_utility | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-008 | building.def.outskirts.small_farmstead | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-009 | building.def.residential.detached_row_houses | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-010 | building.def.residential.small_apartment_block | Exterior return through `exterior.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-011 | building.def.commercial.local_pharmacy | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-012 | building.def.commercial.hardware_general_goods | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-013 | building.def.commercial.small_service_office | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-014 | building.def.industrial.garage_vehicle_repair | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-015 | building.def.outskirts.agricultural_shed | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-016 | building.def.outskirts.roadside_service_stop | Exterior return through `entry.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-017 | building.def.security.small_watch_post | Exterior return through `exterior.access`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |
| BLD-ACCESS-018 | building.def.industrial.large_shell | Exterior return through `exterior.main`; every mandatory bridge portal; restricted/optional portal state coverage as applicable | Resolved portal keys, state matrix, both-direction route traces, actor permissions, collision/navigation sync, save/restore identity |

Global persistence and recovery tests:

| Test ID | Scenario | Required evidence |
|---|---|---|
| BLD-PERSIST-001 | Save while a door is mid-animation | Restored canonical access state; no partial animation state serialized |
| BLD-PERSIST-002 | Save after committed damage but before visual completion | Authoritative collision/access state and visual convergence |
| BLD-PERSIST-003 | Save/restore a restricted portal | Requirement owner, authorization result, feedback and egress remain consistent |
| BLD-PERSIST-004 | Save optional branch present and omitted | Variant identity, optional node/edge pairing and child references remain unambiguous |
| BLD-PERSIST-005 | Restore after blocker/damage changes local navigation | Local navigation reconciliation; no unbounded world rebuild |
| BLD-PERSIST-006 | Apply the same restore twice | Idempotency; no duplicate debris, loot, sound or state transitions |
| BLD-PERSIST-007 | Load missing/incompatible building definition version | Preserve recoverable save data; explicit unresolved compatibility; no silent substitution |
| BLD-PERSIST-008 | Restore a building whose world placement is invalid | Recoverable placement failure; complete save remains preserved |

Execution rules:
- Select an archetype test only when the corresponding placed variant exists; NOT APPLICABLE requires a design-grounded reason.
- The graph's `access_condition: null` is not evidence that a portal is open, unlocked or public.
- `RESTRICTED` must be mapped to an explicit access owner/requirement; do not invent a key/tool or equate role restriction with a locked door.
- Every single-ingress building must prove an actual return route through its authored portal states, or document an explicitly approved one-way exception.
- Record graph/definition versions, placed instance/variant, stable portal key, source/destination, traversal type/direction, initial and resulting states, actor permissions, interaction/arrival anchors, collision/navigation/audio behavior, save payload, restore result, build hash and evidence.
- These tests do not create an MVP requirement, approve alternate exits, or establish runtime readiness.

### 13.4 Fixture, interaction-anchor and module-placement QA — Proposed full-product catalogue

The companion `BUILDING_FIXTURE_INTERACTION_ANCHOR_AUDIT.md` defines the static semantic-binding findings and placed-anchor evidence gap. These are proposed full-product tests, not MVP acceptance criteria and not executed results.

| Test ID | Building | Required focus | Required evidence |
|---|---|---|---|
| FIXTURE-ARCH-001 | `building.def.residential.starting_home` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-002 | `building.def.residential.community_shelter` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-003 | `building.def.medical.small_center` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-004 | `building.def.commercial.general_grocery` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-005 | `building.def.industrial.main_workshop` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-006 | `building.def.industrial.warehouse_storage` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-007 | `building.def.industrial.municipal_utility` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-008 | `building.def.outskirts.small_farmstead` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-009 | `building.def.residential.detached_row_houses` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-010 | `building.def.residential.small_apartment_block` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-011 | `building.def.commercial.local_pharmacy` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-012 | `building.def.commercial.hardware_general_goods` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-013 | `building.def.commercial.small_service_office` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-014 | `building.def.industrial.garage_vehicle_repair` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-015 | `building.def.outskirts.agricultural_shed` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-016 | `building.def.outskirts.roadside_service_stop` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-017 | `building.def.security.small_watch_post` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |
| FIXTURE-ARCH-018 | `building.def.industrial.large_shell` | Fixture and module-anchor inventory, host-key resolution, approach/clearance, interaction state and owner evidence where applicable | Exact fixture/anchor IDs, room/floor, coordinate frame, transform, footprint, approach envelope, collision/support, access/egress, interaction owner, persistence and evidence links |

Global fixture/interaction/persistence tests:

| Test ID | Scenario | Required evidence |
|---|---|---|
| FIXTURE-GLOBAL-001 | Fixture definition and placed instance identity | Stable definition/version, instance ID, exact host tuple and no coordinate-derived identity |
| FIXTURE-GLOBAL-002 | Coordinate-frame and transform validation | Declared frame, origin, axes, handedness, unit, transform and source artifact revision |
| FIXTURE-GLOBAL-003 | Approach and interaction reachability | Valid actor approach, clear interaction envelope, no collision or unauthorized route crossing |
| FIXTURE-GLOBAL-004 | Overlapping interaction candidates | Deterministic target selection, stable tie-break and no prompt oscillation |
| FIXTURE-GLOBAL-005 | Visible-but-blocked and occluded-but-reachable targets | Correct candidate filtering and player feedback; camera visibility does not override collision/access truth |
| FIXTURE-GLOBAL-006 | Fixture/door/module clearance conflict | Door swing, egress, stair landing, service access and module operating envelopes remain clear |
| FIXTURE-GLOBAL-007 | Search interrupted before and after commit | Atomic item transfer, no duplicate or lost contents, correct authoritative visual state |
| FIXTURE-GLOBAL-008 | Destroyed/inaccessible fixture with owned contents | Contents preserved unless an explicit owner rule authorizes loss; restore remains recoverable |
| FIXTURE-GLOBAL-009 | Fixture and container save/restore | Stable identity, authoritative state restored, no transient animation serialization, repeated restore idempotent |
| FIXTURE-GLOBAL-010 | Optional/missing/incompatible module anchor | Fail-closed before material reservation; no silent host substitution |
| FIXTURE-GLOBAL-011 | Module installation and capacity transaction | Unique module instance, separate owner-scoped capacity, no duplicate stock/capacity ledger |
| FIXTURE-GLOBAL-012 | Reinforced gate and perimeter barrier identity | Gate reuses existing portal; barrier requires exact authored perimeter segment; no graph edge synthesis |
| FIXTURE-GLOBAL-013 | Blockout/anchor revision changes | Prior geometry/traversal evidence invalidated when host, key meaning or compatibility changes |
| FIXTURE-GLOBAL-014 | Fixture target changes during actor interruption | Cancellation and state commit remain atomic; no stale target dispatch or duplicate action |

Execution rules:
- Each archetype test inventories actual placed fixtures and semantic module anchors separately; do not treat the 20 module-binding rows as the complete fixture list.
- If an archetype has no placed fixture in the tested variant, record NOT APPLICABLE with a variant/source-grounded reason; do not convert missing evidence into a pass.
- Every UNKNOWN field must name its owner, required evidence and acceptance case.
- No universal interaction radius, approach offset, prompt priority or placement clearance is assumed by this QA catalogue.
- The 14 global cases do not expand MVP scope or authorize implementation of full-product modules.

### 13.5 Building camera, lighting, occlusion and floor-readability QA — Proposed full-product catalogue

The companion `BUILDING_CAMERA_LIGHTING_VISIBILITY_AUDIT.md` reconciles the camera/Art Bible/environment contracts and identifies the missing placed-variant, floor and runtime evidence. These are Proposed full-product tests, not MVP acceptance criteria and not executed results.

| Test ID | Building | Required focus | Required evidence |
|---|---|---|---|
| CAMVIS-ARCH-001 | `building.def.residential.starting_home` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-002 | `building.def.residential.community_shelter` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-003 | `building.def.medical.small_center` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-004 | `building.def.commercial.general_grocery` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-005 | `building.def.industrial.main_workshop` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-006 | `building.def.industrial.warehouse_storage` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-007 | `building.def.industrial.municipal_utility` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-008 | `building.def.outskirts.small_farmstead` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-009 | `building.def.residential.detached_row_houses` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-010 | `building.def.residential.small_apartment_block` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-011 | `building.def.commercial.local_pharmacy` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-012 | `building.def.commercial.hardware_general_goods` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-013 | `building.def.commercial.small_service_office` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-014 | `building.def.industrial.garage_vehicle_repair` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-015 | `building.def.outskirts.agricultural_shed` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-016 | `building.def.outskirts.roadside_service_stop` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-017 | `building.def.security.small_watch_post` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |
| CAMVIS-ARCH-018 | `building.def.industrial.large_shell` | Full camera/lighting/occlusion review for the authored tier and variant; use NOT APPLICABLE only for absent interior/floor scope with reason | Build/blockout hash, graph/variant, camera sweep, floor map where applicable, occluder IDs, lighting scenarios, threat/player/route/interaction readability and independent gameplay-visibility evidence |

Global camera, lighting and visibility tests:

| Test ID | Scenario | Required evidence |
|---|---|---|
| CAMVIS-GLOBAL-001 | Full 360-degree camera rotation at near/far supported zoom | Versioned camera rig, recorded sweep, player/threat/route/portal/interactable legibility |
| CAMVIS-GLOBAL-002 | Camera collision and obstruction response | No wall/ceiling clipping; valid obstruction fallback; no camera penetration concealed by fade |
| CAMVIS-GLOBAL-003 | Wall/partition/prop occlusion group transition | Stable semantic group IDs, smallest useful fade set, no flicker/residue or target switching |
| CAMVIS-GLOBAL-004 | Roof/ceiling and upper-floor fade | Physical floor/collision/navigation retained; no unrelated room reveal; correct floor identity |
| CAMVIS-GLOBAL-005 | Multi-floor room/floor/vertical-transition mapping | Stable floor IDs, every room assigned, exact lower/upper endpoints, landing and navigation links |
| CAMVIS-GLOBAL-006 | Daylight and low-angle/dusk readability | Walkable surface/wall separation, silhouette and portal/route legibility |
| CAMVIS-GLOBAL-007 | Night with practical interior lights | Player/threat/interaction readability, plausible light sources, bounded local light/shadow cost |
| CAMVIS-GLOBAL-008 | Dark-to-lit interior/exterior threshold | No sudden exposure jump, crushed silhouette or loss of threat/route readability |
| CAMVIS-GLOBAL-009 | Rain/wet-surface reflection | Wet highlights do not erase floor boundaries, portals, props or actor silhouettes |
| CAMVIS-GLOBAL-010 | Fog, dense smoke and atmospheric visibility | Rendering and Environment/AI visibility remain separately owned; dense smoke may limit/block zombie sight under the approved rules; no false AI line of sight |
| CAMVIS-GLOBAL-011 | Visual fade versus zombie line of sight | Faded geometry remains an AI occluder where physically present; independent perception evidence |
| CAMVIS-GLOBAL-012 | Camera visibility versus interaction reachability | Visible-but-blocked targets remain non-interactable; prompt and dispatch target remain identical |
| CAMVIS-GLOBAL-013 | Camera visibility versus sound propagation | Fade/hide never changes acoustic transmission or gameplay stimulus |
| CAMVIS-GLOBAL-014 | Undiscovered-room and information fairness | Camera/roof fade does not expose unrelated undiscovered rooms, actors, loot or routes |
| CAMVIS-GLOBAL-015 | Color-vision and value-contrast accessibility | Critical cues use shape/value/edge/posture/iconography; no red/green-only or color-only state |
| CAMVIS-GLOBAL-016 | Target-machine lighting/occlusion performance | Target build, renderer, resolution, camera state, frame-time distribution, memory and fallback comparison |
| CAMVIS-GLOBAL-017 | Visibility transitions under actor/camera movement | No flicker, stale fade, prompt jumping or actor disappearance during rapid movement/rotation |
| CAMVIS-GLOBAL-018 | Distant LOD/culling and gameplay-critical visibility | Decorative culling allowed; actors, doors, routes and targets never incorrectly culled |

Execution rules:
- Run the archetype case against an actual placed, versioned variant. Do not treat a graph or level brief as a runtime pass.
- Multi-floor cases are applicable only when a multi-floor variant has explicit floor and vertical-transition records. A floor cap alone is not evidence.
- Exterior-only/limited-access tiers may mark interior-lighting tests NOT APPLICABLE with a source-grounded reason; exterior silhouette, approach and camera tests remain required.
- Keep rendering visibility, AI line of sight, interaction reachability, collision/navigation, sound propagation and discovery state as separate assertions and evidence.
- Test a bounded risk-based combination of lighting/weather/camera scenarios; do not require every possible combinatorial combination.
- No camera, exposure, light, shadow, fade or occlusion numeric becomes Canon through this QA matrix.


### 13.6 Actor movement, collision and camera profile QA — Proposed profile-linked catalogue

The companion `ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md` defines the actor-profile fields, physical invariants, camera/presentation boundary and required validation matrix. The following IDs provide central QA traceability for that matrix. They are design-level acceptance definitions, not executed tests or evidence of implementation.

| Test ID | Scenario | Required evidence / pass condition |
|---|---|---|
| ACT-MOVE-001 | Player walk / fast / stealth on representative surfaces | Approved/applicable profile version; mode speed, posture, sound and collision agree with their authoritative owners |
| ACT-MOVE-002 | Player start, stop, reverse and tight turn | Repeatable route/input record; no overshoot, jitter, wall penetration or unintended collision shrink |
| ACT-MOVE-003 | Zombie shuffle / pursuit | Zombie remains within the approved slow-walk model; no run movement or run animation |
| ACT-MOVE-004 | Zombie impaired movement at documented HP band | Health/combat state evidence; the documented 1–50 HP movement-speed and attack-recovery modifiers are applied exactly once |
| ACT-MOVE-005 | Explicit supported limb-damage state | Authored damage event and capability mapping; only justified capability changes, with visual pose and collision synchronized |
| ACT-MOVE-006 | Zombie reaches closed/locked/blocked portal | Portal/access state, collision and navigation evidence; no wall or window bypass |
| ACT-MOVE-007 | Survivor traverses a shared building route | Survivor profile/version and route trace; collision/navigation fit the authored profile and unsupported abilities are not assumed |
| ACT-CLEAR-001 | Largest applicable actor through narrowest doorway | Actor profile/version, door state, measured effective opening and collision/route evidence support traversal |
| ACT-CLEAR-002 | Opposing actor traffic | Supported actor pair and route; no deadlock, clipping or penetration where passing is intended |
| ACT-CLEAR-003 | Tightest turn and door-to-corner approach | Measured geometry, swept envelope and interaction evidence; actor can turn and interact without trapping |
| ACT-CLEAR-004 | Threshold, slope, stair and landing | Profile limits, measured rise/run/grade/headroom and bidirectional route evidence where intended |
| ACT-CAMERA-001 | Full 360-degree rotation and supported zoom | Versioned camera setup and recorded sweep; player, threat, route and required interactables remain locatable without severe clipping/flicker |
| ACT-CAMERA-002 | Wall/ceiling occlusion and multi-floor view | Presentation evidence plus independent collision, navigation, AI visibility, sound and interaction assertions; camera fade changes none of them |
| ACT-PERSIST-001 | Save/load after door/damage/profile state change | Existing persistence test evidence, stable profile/content identity and exact authoritative-state restoration; transient steering/animation is reconstructed |

Execution and scope rules:
- These cases are Proposed full-product profile-linked tests. They do not add capabilities to MVP 0.1; MVP applicability is limited to behavior already authorized by `MVP.md` and its existing acceptance tests (notably MVP-AT-02 and MVP-AT-05).
- A missing numeric profile field is UNSPECIFIED, not a pass, zero or permission to invent a threshold. Record the profile owner and dependency until a versioned value is approved.
- ACT-PERSIST-001 reuses the existing persistence ownership, corruption, idempotency and compatibility evidence rules; it does not create a second save authority or a new save schema.
- No case passes from a static graph, screenshot, document, or proposed numeric hypothesis alone. Runtime claims require execution in a versioned build with the evidence fields in §19.1.
- No test was executed by adding this catalogue. No numeric profile, camera parameter, MVP scope or Canon decision is approved here.

## 14. Offline and platform QA

The product is single-player and fully offline.

Required checks:
- launch with network disabled;
- start a new session offline;
- complete the MVP loop offline;
- save and load offline;
- verify no gameplay feature waits on an external API;
- verify no login/account/cloud dependency;
- verify missing network does not block launch or session continuation;
- identify any engine/editor first-run behavior that is not a runtime requirement;
- verify the shipped build includes required assets and runtime dependencies.

No online service, cloud save, telemetry backend or multiplayer dependency may be introduced without a separate approved product decision.

## 15. Performance validation strategy

### 15.1 Target hardware baseline

- Windows 10 Pro 64-bit.
- Intel Core i3-1005G1, 2 cores / 4 threads.
- Approximately 4 GB RAM.
- Intel UHD integrated graphics.
- Current design target: 40 FPS minimum and 50 FPS preferred.
- 1080p is not mandatory; actual tested resolution must be recorded.

The target is a validation baseline, not a guarantee. No test on a different machine substitutes for the actual target laptop.

### 15.2 Measurement rules

Record:
- exact hardware and OS;
- Godot version and renderer;
- build commit/hash;
- resolution and window mode;
- graphics settings;
- scene and actor counts;
- test route and duration;
- warm/cold run state;
- average FPS and frame-time distribution;
- 1% low or equivalent percentile if reliable;
- peak and steady-state memory;
- CPU/GPU observations available from the test environment;
- background workload and power mode;
- thermal/throttling observations where available.

Do not report only an average FPS value. Stutter and memory pressure matter.

### 15.3 Test scenes

Use a progression of representative scenes:
1. minimal startup scene;
2. small neighborhood blockout;
3. player movement with collision;
4. representative building/interior;
5. zombie encounter;
6. scavenging and UI interaction;
7. complete MVP loop;
8. later full-product stress scenes only when those systems exist.

A lightweight P0 scene passing does not prove MVP or full-game performance.

### 15.4 Performance gates

Proposed gate logic:
- **P0 gate:** startup, movement and camera remain stable on target machine; exact evidence is recorded in P0 plan.
- **MVP gate:** representative full loop meets the approved target under documented settings, with no severe recurring stalls or memory exhaustion.
- **Full-product gate:** representative dense world, AI, UI, audio, save and regional simulation workloads are profiled independently and together.

The exact resolution/settings combination for the 40/50 FPS target must be explicitly stated before a release performance claim. Do not change the target silently to make a benchmark pass.

### 15.5 Frame-time analysis

Use frame time as the primary diagnostic:
- 40 FPS corresponds to a 25 ms frame budget;
- 50 FPS corresponds to a 20 ms frame budget.

These are arithmetic equivalents, not evidence that the build meets either target. Identify CPU, rendering, physics, scripting, asset streaming, audio and garbage/memory pressure where measurable.

### 15.6 Memory and stability

- Monitor startup and steady-state memory.
- Test repeated scene/session transitions.
- Test long sessions and repeated save/load.
- Test repeated inventory/panel opening and closing.
- Watch for resource leaks, unbounded arrays, retained scene references and asset duplication.
- Record process memory and any available engine memory metrics.
- No full-product memory target is invented here; set a budget after representative profiling.

## 16. Compatibility and regression matrix

At minimum, maintain test dimensions for:
- clean install vs updated build;
- new save vs existing supported save;
- keyboard/mouse vs supported controller;
- windowed vs supported fullscreen mode;
- supported display resolutions and UI scales;
- audio device present vs unavailable;
- English/source language vs supported localized language;
- network connected vs disabled;
- normal exit vs forced/interrupted exit;
- default settings vs modified preferences.

Do not claim broad compatibility from a single configuration.

## 17. Defect management

### 17.1 Severity

Proposed severity levels:

- **S0 — Critical:** data corruption, unrecoverable save loss, security/privacy breach, release-blocking crash or inability to launch.
- **S1 — High:** core MVP loop blocked, repeated crash, severe exploit/duplication, major unfair gameplay failure.
- **S2 — Medium:** feature works inconsistently, significant UX defect, non-critical state mismatch or reproducible performance issue.
- **S3 — Low:** cosmetic, minor clarity or low-impact content issue.
- **S4 — Trivial:** polish suggestion or non-blocking presentation inconsistency.

Severity is based on player/system impact, not developer effort.

### 17.2 Defect report template

Every reproducible defect should include:
- defect ID and title;
- severity and priority;
- affected build/commit;
- source requirement and test case;
- machine/OS/settings;
- preconditions;
- exact reproduction steps;
- expected result;
- actual result;
- reproduction rate;
- logs, screenshot or recording where useful;
- suspected subsystem, if known;
- workaround, if any;
- fix commit;
- retest result;
- regression coverage.

### 17.3 Triage

- S0/S1 defects block relevant acceptance.
- S2 defects require explicit impact review and may block release depending on affected flow.
- S3/S4 may be deferred with documented rationale.
- No defect is closed solely because code was changed; retest evidence is required.
- A defect that cannot be reproduced should remain unresolved/investigating, not silently marked fixed.

## 18. Release quality gates

### Gate A — Build integrity
- clean checkout/build;
- no missing required assets;
- startup and shutdown pass;
- offline launch passes.

### Gate B — Core functionality
- all applicable MVP acceptance tests pass;
- no open S0/S1 defect;
- required interactions and session loop work.

### Gate C — Persistence
- save/load and recovery tests pass;
- no known item duplication or state loss;
- version incompatibility fails safely.

### Gate D — Performance
- target-machine benchmark completed;
- resolution/settings documented;
- frame-time and memory evidence reviewed;
- no unresolved severe recurring stall or exhaustion.

### Gate E — Usability and accessibility
- core controls discoverable;
- critical UI readable;
- supported input paths pass;
- required localization and accessibility checks pass for the release scope.

### Gate F — Content and rights
- critical content complete;
- no placeholder assets misrepresented as final;
- all shipped third-party/commissioned assets have verified rights;
- localization and narrative content reviewed.

### Gate G — Offline release
- no network/account/cloud dependency;
- clean installation and first launch tested offline;
- save location and recovery behavior documented.

A gate uses the same controlled evidence vocabulary as §2.3: **Pass**, **Fail**, **Blocked** or **Not Applicable**, with a recorded reason and evidence. A gate that has not been evaluated remains **Not Run**; do not use the alternate labels `Passed` or `Failed`. Do not average gates into a misleading overall score.

## 19. Test evidence and reporting

### 19.1 Evidence record

Each test run should record:
- test run ID;
- date/time and timezone;
- tester/agent;
- build commit and package hash;
- Godot version and renderer;
- machine specification;
- test case ID and requirement;
- result;
- exact steps and observed output;
- logs or artifacts;
- known limitations;
- reviewer sign-off where required.

### 19.2 Reporting rules

- Separate design readiness from implementation readiness.
- Separate static checks from runtime tests.
- Separate P0 evidence from MVP evidence.
- Separate test coverage from pass rate.
- Never infer completion from number of files or commits.
- Any progress percentage must use a defined scope denominator and verified acceptance evidence.
- If a test was run on a different machine, label it and do not present it as target-machine validation.

### 19.3 Automated test stability

- Tests must be deterministic where possible.
- Avoid arbitrary sleeps; wait for explicit state or bounded timeout.
- Keep fixtures isolated and disposable.
- Tests must not mutate production saves or user data.
- A failing test should preserve enough logs to diagnose the cause.
- Flaky tests are defects in the test suite and must not be counted as reliable passes.

## 20. Full-product test domains

The following domains require dedicated suites as systems are implemented:
- player survival, injury, infection and medical treatment;
- combat, weapons, equipment and damage;
- zombie perception, navigation, crowd behavior and environmental response;
- world time, weather and seasons;
- districts, buildings, streaming and persistence;
- inventory, economy, trade, crafting and construction;
- agriculture, food production and animal husbandry;
- vehicles, transportation and logistics;
- survivor AI, community management, faction relations and leadership;
- narrative, quests, dialogue, dynamic events and succession;
- UI, controls, accessibility, audio and localization;
- mod support, demo, Early Access and full release packaging.

Each domain's test plan must define its own requirements and evidence. Listing a domain here does not imply it exists or is approved for MVP.

## 21. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Startup smoke test mistaken for gameplay acceptance | False completion claim | Separate test levels and gates |
| Average FPS hides stutter | Poor real experience | Frame-time distribution and repeatable route |
| Save/load tested only on valid saves | Data loss/duplication | Corruption and interruption matrix |
| Proposed docs treated as approved | Scope drift | Authority labels and traceability |
| Strong PC used as target evidence | Invalid performance claim | Actual target laptop required |
| Offline mode not tested | Release dependency failure | Network-disabled end-to-end run |
| Tests depend on arbitrary delays | Flakiness | Explicit state waits and timeouts |
| UI/audio tests ignored | Inaccessible or unclear experience | Dedicated acceptance domains |
| Asset rights undocumented | Legal/release risk | Rights gate and provenance register |
| Progress inferred from commits | Misleading reporting | Evidence-based scope denominator |

## 22. Open QA and production tasks

Delegated tasks:
- create a requirements-to-test traceability register;
- convert MVP.md acceptance criteria into executable test IDs;
- maintain unit/integration/scene/end-to-end test suites;
- define save corruption and recovery fixtures;
- define target-machine benchmark scene and capture procedure;
- maintain defect triage and regression records;
- create localization and RTL test fixtures;
- establish audio, art and asset-rights QA checklists;
- define release build and offline-install validation;
- maintain an evidence-backed production status report.

Product Owner review is required only for a proposed change to approved acceptance criteria, product scope, quality target or release promise.

## 23. MVP protection and change control

- This plan does not add features to MVP 0.1.
- MVP acceptance remains exactly as defined in MVP.md and D-012.
- Full-product test domains become applicable only when their systems are separately scheduled and authorized.
- A test suite cannot create a product requirement by asserting an unapproved feature.
- Technical architecture and QA implementation may be refined within delegated authority, but changes affecting product behavior or scope require the appropriate approval.
- A passed P0 test is not a passed MVP acceptance test.

## 24. Definition of completion

This plan is ready for production use when:
- all MVP acceptance criteria have linked executable or structured tests;
- each critical system has explicit ownership and integration tests;
- persistence and failure recovery cases are covered;
- target-machine benchmark protocol is repeatable;
- defect severity and evidence standards are in use;
- offline, accessibility, localization and rights gates are included;
- release gates have named evidence sources and reviewers.

Document completion is not test execution, QA sign-off, performance certification or release approval.