# AFTER ZERO — Open Questions & Validation Register

- Updated: 2026-12-29
- Status: **No immediate Product Owner question is blocking the design baseline.**
- Authority: `GDD.md`, `DECISIONS.md`, `MVP.md`.
- Consolidated design direction: `FULL_GAME_DESIGN_COMPLETION_BASELINE.md`.

## 1. Product Owner decisions

No immediate question is being raised. The Product Owner has delegated completion of remaining design recommendations to the Project Director, with the explicit constraint that approved product decisions and MVP scope must not be changed.

This delegation does not authorize silent changes to approved Canon. Recommendations that do not conflict with approved decisions are recorded in the completion baseline as proposed production direction.

## 2. Deliberate world and narrative unknowns

These are intentional mysteries or flexible content variables, not missing design work:
- The definitive origin of the infection.
- The definitive cause or single responsible party behind societal collapse.
- Conflicting accounts, rumors and incomplete personal memories.
- Scenario-specific named characters, leaders, exact relationships and survivor presence.
- Exact real-world calendar date, country and coordinates; the default in-game season/day and opening weather are proposed in the environment and narrative baselines. Scenario variants may intentionally differ.

The Truth Ledger remains authoritative for the distinction between Canon fact, belief, claim, rumor, unknown and contradiction. Do not invent a definitive answer merely to fill a blank.

## 3. Design baseline completed at the contract level

The Project Director's consolidated recommendation covers:
- A compact fictional town and five broad district identities.
- A coherent geography and a limited landmark roster.
- Three authored starting scenarios that share the same town, identity and world rules.
- The collapse timeline framework and narrative structure.
- Main-story movements, ending families and player-route freedom.
- Community roles and reusable character functions.
- Survival, infection, zombie, combat, inventory, crafting, economy, agriculture, vehicle, community, legacy and world-simulation direction.
- Minimal full-product HUD/navigation, English/Persian localization, restrained visual/audio production direction and performance constraints.
- Content production priorities, balancing policy and design completion criteria.

See `FULL_GAME_DESIGN_COMPLETION_BASELINE.md` for the integrated recommendation set. Existing specialist documents remain the detailed references for their respective systems.

## 4. Remaining evidence and production gates

These items cannot be truthfully closed by writing more design text:
1. Prototype-dependent balance: measure survival pacing, combat readability, zombie perception/search, economy rates and community workload in repeatable scenarios.
2. Target-machine performance: the primary Proposed benchmark profile is now 1280×720 Low on Godot 4.8 Compatibility, with 40 FPS minimum, 50 FPS preferred, 30 FPS 1% low and p95 ≤33.3 ms proposed gates. Benchmark real Windows builds on the representative low-end machine; these targets remain unverified until measured.
3. Persistence: execute save/load, interruption, recovery, compatibility and succession tests against real builds.
4. UX/accessibility: conduct usability checks for mouse/keyboard, controller, text scaling, subtitles, RTL and language switching; visual layout and Persian font fallback remain prototype-dependent.
5. Content integrity: a static cross-reference audit across all 45 Markdown files in the Canon repository checked 22 ID families and found zero unresolved literal references: 70 catalog item IDs/references, comprising 62 physical full-game item definitions with proposed mass/stack/condition data and 8 non-instantiable MVP placeholders or category/fallback references, plus one searchable-container identity and two non-item food recipe profiles, 8 recipes, 5 named characters, 6 factions, 16 main-quest cards, 16 side-quest cards, 16 event families, 8 narrative threads, 7 narrative roles, 3 scenarios, 14 Truth Ledger entries, 6 ending IDs, 5 districts, 6 route definitions, 27 building archetypes, 9 landmark definitions, 6 player skills, 4 crops, 2 animal groups and 3 vehicle archetypes. Reusable tools, canonical safe water, weapon/ammunition families, crop/animal outputs, shared vehicle fuel and route identities have explicit cross-system references. The selected eight dynamic-event families have shared payload and family-specific trigger/owner contracts, idempotency rules and a bounded notification queue. The five proposed named characters have detailed role/knowledge/absence dossiers and starting competency bands; personal knowledge/belief and institutional knowledge/claim now have separate stable ID schemas, source/provenance fields and non-propagation rules. Combat injury severity matches the Survival authority (Minor/Serious/Critical); combat exertion now reads the single approved Fatigue state and uses transient action recovery rather than a separate Stamina pool; zombie perception/search and inventory carry capacity have bounded Proposed first-playtest envelopes. Scenario calendar offsets are reconciled across all three starts under one SimulationClock owner; the neutral player skill baseline and survivor population allocation are explicit Proposed defaults. The Cross-System Matrix and Save/Load registry define single-writer boundaries for Building/Construction, Vehicle/Logistics, personal/institutional knowledge, Narrative/belief, gameplay stimuli/Audio playback and Combat/Health outcomes. A proposed full-game snapshot manifest now enumerates durable records and derived/transient exclusions for every major owner. The reusable knowledge-definition registry and Proposed per-character/faction seed matrices are authored, with stable character-anchor and route/location key templates. The eight selected dynamic-event families have default-scenario seed templates with world-scoped route, landmark, building and storage key patterns; the five named-character anchors and four default community/network anchors use the same stable world-scoped identity forms. Resolving `<world_id>`, selecting valid actors/locations/resources from a particular seed, and assigning actual SimulationClock timestamps are runtime seed-instantiation duties—not values that can be truthfully hard-coded into the GDD. Their deterministic generation, provenance and rejection behavior must be verified in the seed-builder prototype. Per-string localization key assignment/translation and executable restore behavior still require content authoring, field-level persistence audit and runtime validation before content freeze. The stable `LOC_<DOMAIN>_<OWNER_ID>_<CONTENT_ID>_<FIELD>` key format and fallback rules are now defined.
6. Release readiness: Demo, Early Access, 1.0 timing, store details and pricing require a real build, QA evidence, production capacity and later business decisions.
7. Content authoring: initial Proposed baselines now exist for item mass/stack/condition metadata, recipe inputs/times and reusable tools, crop yield/growth/water/labor bands, optional animal feed/water/output, three vehicle capacity/fuel/condition envelopes, three scenario start-state envelopes, the default quest dependency graph, selected event-family payload contracts, five named character dossiers and a five-district resource-pool crosswalk to the shared item catalog. Selected side-quest resource contracts map shelter work, cargo recovery, generator fuel, medical care, barter, repair and crossing to their owning systems and recipes. Remaining production content includes final quest/conversation dialogue, Blockout-level physical positions of the stable scenario container instances, non-starting district loot manifests, per-string localization key assignment/translation and the original audio/visual asset registry. Dynamic-event actor/location/resource instances are generated from the authored seed templates when a World ID/Seed is created; they are not a fixed hand-authored list shared by every world. These are production content and runtime validation tasks, not missing foundational system design.
8. Balance-only parameters: exposure coefficients, treatment queue timings under load, weapon damage/attack windows, the proposed food restoration profiles, zombie perception curves, crop/animal throughput, vehicle consumption under measured route/load conditions, economic scarcity coverage thresholds and regional simulation cadence require repeatable prototypes. Proposed starting ranges/defaults are authored in the relevant specialist documents, including the 1-second / 5-minute / 1-hour regional fidelity cadence; record measured changes and their rationale.

## 5. Governance

- Approved decisions remain in `DECISIONS.md`; do not promote a proposal by implication.
- `GDD.md` remains the product design authority.
- `MVP.md` remains unchanged and controls MVP 0.1 scope.
- `FULL_GAME_DESIGN_COMPLETION_BASELINE.md` consolidates delegated design recommendations; it does not amend approved Canon.
- Specialist documents remain detailed domain references and must not silently expand MVP.
- No test is PASS without an executed test and recorded evidence.
- No performance target is met without a measured benchmark.
- No feature is implementation-complete merely because its design document exists.

## 6. Closure rule

A design question is closed when the relevant rule, ownership, dependencies, failure behavior and acceptance criteria are specified, or when the topic is explicitly classified as an intentional unknown or an evidence gate. New questions should be added here only when a genuine unresolved decision or validation blocker is discovered.
