# AFTER ZERO — Full-Game Content Roster & Reference Register

- Version: 0.1
- Status: **PROPOSED — consolidation register; not Canon approval**
- Date: 2026-12-30
- Branch: docs/documentation-organization-2026-12-29
- Authority: GDD.md, DECISIONS.md, MVP.md and the owning specialist documents below.
- Purpose: index bounded content rosters, authoritative source documents, identity owners and cross-document reference rules. This register summarizes counts and authority; it does not duplicate specialist catalogs or create new IDs.

## 1. Authority and conflict rule

1. GDD.md and DECISIONS.md control approved product direction; MVP.md controls MVP 0.1 scope.
2. The specialist document named below owns its actual roster, definition details and lifecycle.
3. This register is an index only. If a count or entry conflicts with its owning source, flag the discrepancy, preserve the specialist source pending review, and update this register only after evidence.
4. A mention in a quest, narrative, level brief, economy table or QA plan does not create a new roster entry.
5. All full-game content values and names marked Proposed remain subject to consolidated Product Owner review. Nothing here approves them or expands MVP.

## 2. Bounded roster index

| Content family | Current design baseline | Authoritative source | Identity / ownership rule |
|---|---:|---|---|
| Primary communities | 3 | FACTION_DOSSIERS.md; FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md | Common Ground FAC_COMM_001; Relay Network FAC_LOG_002; The Works FAC_WORK_004. Community owns membership/governance/obligations. |
| Integrated service/work roles | 3 legacy trace IDs | FACTION_DOSSIERS.md; MAIN_NARRATIVE_OUTLINE.md | FAC_MED_003, FAC_SEC_005 and FAC_FIELD_006 are not independent factions, leaders, territories or diplomacy tracks. |
| Named recurring character proposals | 7 | CHARACTER_BIBLE.md | CHR_NPC_001–007 are Proposed people, not guaranteed scenario participants; Character/Social owns person identity, private memory and relationships. |
| Building archetypes | 18 (8 Tier A, 8 Tier B, 2 Tier C) | WORLD_DISTRICT_BIBLE.md §7.4; BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §§18.9–18.13 | Each has one unique Proposed building.def ID and one semantic graph template; module host/local-key/graph bindings and the placed-anchor geometry/evidence contract are documented. Placed instances, exact transforms, capacity records and validated blockout evidence remain unlinked/open. No 19th type through room, prop, landmark, POI or level brief. |
| Landmark role definitions | 9 | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §8.1 | Reusable navigation roles only; no specific real-world feature or placed landmark is guaranteed. |
| POI role definitions | 10 | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §8.2 | Reusable interaction/discovery roles; every placed POI needs a separate world-scoped instance ID. |
| Room archetypes | 23 | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §7.1–7.4 | Semantic room definitions; placed rooms use owner-scoped local keys, not independent global instances. |
| Active item/resource definitions | 50 across 8 categories | ITEM_RESOURCE_CONTENT_CATALOG.md §§4, 6.6, 6.14–6.15 | Functional item/resource identities; all 50 IDs have one canonical broad category tag and per-entry assignments from the 72-string functional-tag vocabulary. The 50-record Proposed JSON export exists and now includes normalized tags[] plus optional specialized arrays; execution of the repository validator, owner-consumer confirmation, localized text and production assets/rights remain open. Services, site stock and world objects are not automatically carried items. |
| Crop archetypes | 4 | AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md §§6.4.1–6.4.4 | Potato, bean, cabbage and tomato; shared stress/water, weekly labor, yield-band and 72 h Fresh + 48 h Use Soon perishability contracts are defined. Exact climate/soil thresholds, yield distribution and placed plot evidence remain open. |
| Animal group archetypes | 2 | AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md §§8.3.1–8.5.3 | Poultry and goat groups; separate host/footprint/capacity, lifecycle/readiness, daily care, feed/water and seven-day output contracts are defined. Exact placed containment geometry and prototype/balance evidence remain open; no breeding or slaughter loop. |
| Vehicle archetypes | 3 | VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md §§4, 4.0.1–4.0.4 | Passenger car, utility pickup and light cargo van; per-archetype capacity, handling, collision-envelope, controller and acoustic-stimulus targets are Proposed; placed geometry, measured tuning and runtime/target-hardware validation remain open. Archetype definition is distinct from each physical vehicle instance. |
| Recipe/work-order families | 9 | CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §4.1 | Bounded functional families; exactly nine representative recipe baselines in §4.2, no implied additional recipes. |
| Construction project-definition families | 5 | CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §11.2.1 | Job templates only; each accepted project has a separate world-scoped project instance and work-order record. |
| Construction module definitions | 12 | CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §11.2.2 | Functional capability components; not extra building archetypes. Exact geometry/cost/capacity remain open validation tasks. |
| Main narrative threads | 8 | MAIN_NARRATIVE_OUTLINE.md §7 | MN-01–MN-08 are narrative thread families, not eight mandatory quest chains. |
| Main quest cards | 16 | MAIN_QUEST_CATALOG.md | MQ-01–MQ-16; scenario availability and real prerequisites control activation. |
| Retained authored side-quest templates | 5 | SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md §4 | SQ-002, SQ-004, SQ-009, SQ-015 and SQ-016 only. |
| Active dynamic-event archetypes | 13 | SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md §5 | DE-001–008, DE-010–012, DE-014 and DE-016. |
| Ending families | 4 Proposed | MAIN_NARRATIVE_OUTLINE.md §11; GDD.md §12 | END-A through END-D; eligible families may blend in one epilogue. |
| Continuation states | 2 | MAIN_NARRATIVE_OUTLINE.md §11; MAIN_QUEST_CATALOG.md MQ-15/MQ-16 | Generational succession and open-world continuation are not additional ending families. |
| Starting scenarios | 3 | WORLD_DISTRICT_BIBLE.md §13.1 | S01, S02 and S03 share one fictional city/map/home; differ by initial state, not a new world or guaranteed cast. |

## 3. Merged and retired traceability entries

### 3.1 Side-quest aliases

The original sixteen brainstorm IDs remain traceable, but only five are distinct authored templates. These eleven IDs are folded into other quests or reusable interactions and must not be independently produced or counted:

- SQ-001 → MQ-01 shelter interaction.
- SQ-003 → MQ-06 / DE-002 route-access response.
- SQ-005 → MQ-07 / DE-008 care-capacity response.
- SQ-006 → MQ-09 food continuity.
- SQ-007 → trade/agreement interaction within existing systems.
- SQ-008 → MQ-03/MQ-05 evidence and signal discovery.
- SQ-010 → MQ-10 access/conflict approach.
- SQ-011 → MQ-08 workbench/repair interaction.
- SQ-012 → MQ-12 / DE-016 commitment and consequence.
- SQ-013 → MQ-06 / DE-005 route/weather approach.
- SQ-014 → character-memory/evidence interaction; no separate authored quest.

### 3.2 Dynamic-event aliases

- DE-009 crop/food loss → DE-006 resource shortfall.
- DE-013 local infrastructure outage → DE-007 equipment/infrastructure failure.
- DE-015 boundary/access change → DE-011 internal disagreement/access dispute.

A merged alias is not an independent scheduler identity. One causal episode must not create both the retained archetype and its alias.

### 3.3 Building candidate disposition

The controlling city roster remains exactly 18 archetypes. Retired candidates and merged room/prop/visual variants are governed by BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §18.4–18.6. A new district, hospital campus, military/security compound, high-rise, transport depot or industrial campus requires explicit Product Owner scope approval.

## 4. Cross-document identity and reference rules

- Content definition ID/version, world-scoped instance ID, serialized record-schema version, catalog/manifest revision, generator/world-content revision and game build are distinct compatibility dimensions.
- Persistent IDs are not derived from translated names, display labels, array positions, timestamps, scene paths, runtime node IDs, spawn order or mutable coordinates/transforms.
- Deprecated IDs remain resolvable for supported existing records; retired IDs are never reused; required unresolved references fail closed under CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md.
- A replacement character, vehicle, building, crop or event is not an alias for the retired identity. Replacement must be an explicit new instance with provenance.
- Narrative records quest/event entitlement and applied-effect provenance; physical quantities and domain consequences remain owned by Inventory, Economy/Storage, Character/Social, Community, Survival/Health, World/Building, Vehicle/Logistics or other declared domain owners.
- Food freshness is the special cross-custody case: Economy/Storage owns one freshness record and elapsed-exposure accumulator per perishable batch; Inventory owns physical quantity/custody and references that record.
- A quest/event uses only real, present, eligible actors, sites, routes, stock and services. Missing prerequisites suppress, delay, invalidate or resolve content as specified; they never justify spawning a replacement.

## 5. Scenario and continuity constraints

- WORLD_DISTRICT_BIBLE.md §13.1 is the sole starting-state authority for community and named-character availability in S01/S02/S03.
- The three primary communities exist in the world registry but need not be contacted, visible or operational at the start. Their status follows scenario state; no quest may re-create a dispersed/dissolved community.
- The seven named recurring characters remain Proposed and are not guaranteed to be simultaneously present. Role substitution requires a real capable, willing and authorized actor.
- The four ending families evaluate from authoritative world facts; no hidden morality score or campaign completion percentage is used.
- Player-character succession requires an actually eligible living successor. If none exists, the playable run ends with the legacy summary; no artificial successor is generated.
- NPC/institutional role succession is separate from playable character succession and transfers only the explicitly authorized responsibility.
- Historical facts, witness testimony, personal memory, belief, rumor, disputed claim and UNKNOWN remain distinct under WORLD_TIMELINE_TRUTH_LEDGER.md.

## 6. Validation and maintenance gates

Before a content roster is declared closed:
1. Every active entry resolves to exactly one authoritative definition and version.
2. Every cross-document reference resolves to that definition or is explicitly marked as a merged alias, retired entry, optional reference or unresolved gap.
3. Every instance-bearing record has a stable owner-scoped identity and lifecycle.
4. Every scenario-specific reference is checked against S01/S02/S03 start-state authority.
5. Every quest/event dependency has a real-source/actor/location fallback or a valid suppression path.
6. Counts in this register are recomputed from owning catalogs; do not validate by trusting this summary alone.
7. All discrepancies and exclusions are recorded in W7 and the Full-Game Design Completion Audit.

This register is a documentation crosswalk, not an executable validator, runtime content database, approval record or proof of production readiness.

## 7. Content-family definition-field coverage crosswalk — PROPOSED

This crosswalk records which definition-field contracts exist for each bounded content family and what remains before the family can be called content-complete. It is a design audit, not an executable schema validator. A common field template does not prove that every roster entry has a complete, valid record.

| Content family | Required definition/record fields and authoritative source | Current documented coverage | Remaining field/content gap |
|---|---|---|---|
| Items and resources (50) | Stable item_id, definition version, catalog revision, category/subcategory, localization and asset references, tags, base weight, stack/quantity policy, condition/durability/perishability policy, use/equipment/domain profiles, recipe/trade/loot/storage tags, persistence and provenance policy. ITEM_RESOURCE_CONTENT_CATALOG.md §§4.1–4.4, 6.6, 6.12–6.15, 8–9. | Common ItemDefinition schema exists; §6.13 now maps all 50 IDs to Proposed v1/status, standard unit weight, max stack, stack/condition policy and primary domain behavior, with exact wear thresholds where authored. | Proposed catalog revision, deterministic localization-key convention, stable icon/world asset reference keys, category-tag convention, direct item_id owner mappings, weapon/ammunition profile IDs and persistence/provenance classes are now specified in §6.14. All 50 functional tag arrays and the 72-string proposed vocabulary are now assigned in §6.15; actual localized text, asset files/rights, owner-consumer tag-subset confirmation, a 50-record Proposed JSON export now exists as item_catalog_full_game_v1.proposed.json; execution of the repository validator, owner-consumer tag confirmation, localized text, production assets/rights and final typed-schema acceptance remain open. |
| Buildings (18 archetypes) | Stable definition ID/version, tier, district family, functional role, placement/host constraints, entry/access states, room graph, fixture/portal/interactable references, capacity profiles, resource/narrative anchors, structural-change policy, visual/audio identity, performance budget, accessibility and QA acceptance. WORLD_DISTRICT_BIBLE.md §7.4; BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §§9.1, 18.1–18.3, 18.9–18.12. | Finite 18-archetype roster, 18 proposed definition IDs, required brief template, eight Tier A interior anchors, candidate module-host/local-key registry, nominal footprint/floor/room/portal/capacity/production-tier profiles, 18 matching Proposed semantic room/portal graph templates and a module-to-exact-graph-node/portal binding crosswalk now exist. | Exact authored dimensions/transforms, placed host/local anchors, capacity instance records, asset/performance budgets and acceptance/blockout evidence remain incomplete for all 18; the nominal profiles and semantic graph templates are not completed geometry or validated content. |
| Vehicles (3 archetypes) | Stable archetype ID/version, seats, cargo limit/enclosure, tank/fuel family, baseline consumption, route capability, handling/control profile, condition/reliability, repair/recovery, passenger/occupant safety, noise/zombie interaction, distribution/availability and asset/performance references. VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md §§4.0.1–4.0.3, 5–8, 10–15, 18–19. | Three bounded archetypes have proposed seats, cargo limits, tank capacities, consumption, route roles and trade-offs; §4.0.3 now crosswalks every archetype against identity, capacity, fuel, handling, route, occupant/cargo protection, condition, repair, ownership, persistence and UI fields. | Exact collision envelopes, controller curves, numeric fault mapping, acoustic strengths, spawn/instance distributions and final asset/performance evidence remain UNKNOWN or prototype gates; validate the remaining fields and cross-references per model. |
| Crops (4 archetypes) | Stable crop ID/version, name/category, soil/plot suitability, planting window, water/stress profile, growth duration/stages, labor, yield band, output item references, storage/perishability, processing, failure/recovery and seed/propagation policy. AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md §§6.4–6.4.4. | Four bounded crop definitions now share an explicit ADEQUATE/CONSTRAINED/FAILED stress model, 250 L/7-day irrigation with rainfall offsets, planting + weekly care + harvest tasks, deterministic yield-band selection and 72 h Fresh + 48 h Use Soon output quality. | Exact local climate/soil thresholds, placed plot geometry/water-source evidence, output-distribution weights and balance/scenario validation remain open; no species-specific hidden stress or labor multipliers. |
| Animal groups (2 archetypes) | Stable group ID, species/archetype ID/version, count, host/enclosure reference, health/condition, age/production stage, feed/water, care/handling, readiness lifecycle, last-care/production times, output and capacity constraints. AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md §§8.2–8.5.3. | Poultry and goat now have separate nominal host footprints (3 × 2 m poultry module; 4 × 3 m goat zone), one-group capacity, explicit UNASSIGNED/READY/CONSTRAINED/TRANSFER_PENDING/LOST lifecycle, daily care/input accounting, seven-day output claim and shared freshness policy. | Exact placed host transforms/containment collision/navigation/shelter evidence, detailed veterinary state (excluded unless separately approved), output distribution and balance/save-restore validation remain open. |
| Recipes (9 families; 9 representative baselines) | Stable recipe ID/version, category/tags, exact inputs/quantities/substitutions, output/effect, tools/condition, station/site, skill/knowledge prerequisites, unlock, duration, labor, environment, quality/condition outcome, interruption/cancellation, risk and compatibility metadata. CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §§4.1–5.1, 4.2.3, 7.1. | Nine families and nine representative recipes specify inputs, outputs/effects, work times, station/capability and transaction/interruption rules; Crafting §§4.2.1–4.2.2 now crosswalk each recipe against the typed schema, define one-worker labor, tool-condition handling, localization/icon reference conventions, output-quality transitions and context-owned risk; §7.1 assigns stable station/site class IDs. | Actual localized text and asset files/rights, functional tag arrays, a nine-record Proposed JSON export now exists as recipe_catalog_full_game_v1.proposed.json, but inputs/outputs still retain source expressions rather than fully normalized typed quantity/alternative objects; exact placed station instances/capacities and target-specific repair-fault references remain incomplete; validate every reference/quantity against the 50-item roster, modules and actor gates; test idempotent output and cancellation paths. |
| Construction projects/modules (5 project families; 12 modules) | Stable project/module definition ID/version, host/site classes, exact anchor/placement, footprint/clearance, material inputs, labor/time, capacity/effect, prerequisites/permissions, station/tool requirements, operating/maintenance inputs, durability/repair/decommission, salvage, output claim and interruption/cancellation. CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §§11.2.1–11.2.10. | Five project templates and twelve module IDs are bounded; §11.2.8 supplies proposed nominal installation profiles and §11.2.10 supplies one versioned diagnosed repair profile, bounded fault IDs, existing material inputs, work duration, capability requirements, one-band repair outcome, persistence/idempotency and validation gates for each of the twelve modules. | **OPEN:** Building Catalog §§18.9–18.12 and Crafting §11.2.9 define candidate host archetypes, stable semantic local anchor keys, 18 semantic room/portal graph templates, exact module-to-graph-node/portal candidate bindings and pre-reservation placement checks; exact authored host instances, blockout geometry/clearance, placed graph/capacity instances, per-entry placement/operation tests and machine-exported records remain incomplete. All proposed costs/capacities/durability/salvage values require Economy/domain-owner and Product Owner review. Do not treat the profile table as approved or runtime-validated. |

**Coverage conclusion:** the common definition templates and bounded roster counts exist for the major item, building, vehicle, crop, animal and recipe families. That is not equivalent to complete per-entry field validation. Construction-module readiness remains explicitly OPEN, and building/vehicle/animal per-entry data still require completion. W4.2 therefore remains partial until the required fields are populated and validated across all active definitions. The focused checker validate_gdd_content_crosswalks.py has been added to test selected building/module/item/recipe counts and references; Python syntax passed, but execution against a local checkout remains pending. No additional content ID, archetype, recipe, module, building or MVP feature is created by this crosswalk.

