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
| Proposed building archetypes | 18 (8 Tier A, 8 Tier B, 2 Tier C) | WORLD_DISTRICT_BIBLE.md §7.4; BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §§18.1–18.3, 18.9–18.14 | Each has one unique Proposed building.def ID and one semantic graph template; module host/local-key/graph bindings and the placed-anchor geometry/evidence contract are documented. Placed instances, exact transforms, capacity records and validated blockout evidence remain unlinked/open. No 19th type through room, prop, landmark, POI or level brief. |
| Landmark role definitions | 9 | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §8.1 | Reusable navigation roles only; no specific real-world feature or placed landmark is guaranteed. |
| POI role definitions | 10 | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §8.2 | Reusable interaction/discovery roles; every placed POI needs a separate world-scoped instance ID. |
| Room archetypes | 23 | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §7.1–7.4 | Semantic room definitions; placed rooms use owner-scoped local keys, not independent global instances. |
| Proposed active-roster item/resource definitions | 50 across 8 categories | ITEM_RESOURCE_CONTENT_CATALOG.md §§4, 6.6, 6.14–6.15 | Functional item/resource identities; all 50 IDs have one canonical broad category tag and per-entry assignments from the 72-string functional-tag vocabulary. The 50-record Proposed JSON export exists and now includes normalized tags[] plus optional specialized arrays; execution of the repository validator, owner-consumer confirmation, localized text and production assets/rights remain open. Services, site stock and world objects are not automatically carried items. |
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

- Content definition ID/version, world-scoped instance ID, serialized record-schema version, catalog/manifest revision, generator/world-content revision and game build are distinct compatibility dimensions.\n- Item/recipe presentation references: 109 unique planned `asset.*` slot keys (100 item icon/world slots + 9 recipe icon slots) and 118 unique deterministic `loc.*` keys in the current Proposed exports. These are owner-scoped presentation references, not additional gameplay content definitions or proof of produced assets/translations. The mapping from planned asset slots to production `art.*` asset identities remains a separate unassigned production crosswalk.\n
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

This crosswalk records the current design-level field coverage for each bounded content family. It distinguishes GDD definition completeness from production evidence. A family can be design-complete while its entries remain Proposed and while localization, assets, placed geometry, balance or runtime evidence remain outstanding.

| Content family | Definition fields covered in the owner source | Current design-level coverage | Separate production / validation gates |
|---|---|---|---|
| Items and resources (50) | Stable item ID/version/revision/status, category, deterministic localization/asset keys, weight, stack, condition, domain behavior/disposition, tags, persistence and provenance. Item Catalog §§6.12–6.15. | 50/50 unique Proposed records in the JSON export; all required fields populated, 72-string tag vocabulary and per-entry functional tags assigned; standard package units and owner references defined. | Actual translated strings, created/licensed asset files and import records; downstream content import and balance review. |
| Buildings (18 archetypes) | Definition ID/version, tier/area, nominal footprint/floors, room/portal envelope, capacity/service boundary, production tier, semantic room/portal graph, host/local-key and module bindings. Building Catalog §§18.9–18.14. | 18/18 archetype profiles; 18/18 semantic graph templates; 20 candidate module-anchor bindings; placed-anchor record/evidence contract defined. | Exact placed instances/transforms, final geometry/clearance, collision/navigation, capacity instances and blockout evidence. |
| Vehicles (3 archetypes) | Stable archetype ID/version, seats, cargo, fuel/tank/consumption, speed/route envelope, handling/controller targets, collision envelope, fault/repair, occupant/cargo protection, noise, persistence, UI and distribution rules. Vehicle §§4.0.1–4.0.4 and 5–19. | 3/3 per-archetype definition profiles and quantitative role baselines; all required field families mapped. | Final meshes, measured controller/collision outcomes, acoustic falloff, instance distribution and target-hardware evidence. |
| Crops (4 archetypes) | Stable crop ID/version, role, season, cycle, yield, output item, seed policy, irrigation, labor/care, stress/failure, perishability and state ownership. Agriculture §§6.4.1–6.4.4. | 4/4 per-archetype profiles with shared stress, water, labor, deterministic yield-band, output and freshness contracts. Intentionally shared/UNKNOWN species thresholds are explicitly classified. | Local climate/soil tuning, placed plot/water-source evidence, output distribution and balance. |
| Animal groups (2 archetypes) | Group ID/revision, count, exact compatible host, nominal footprint/capacity, feed/water, daily care, readiness lifecycle, seven-day output, storage, transfer/loss and persistence. Agriculture §§8.3.1–8.5.3. | 2/2 per-archetype profiles; poultry/goat host compatibility, group capacity, input, lifecycle and output contracts are distinct and explicit. Excluded individual breeding/slaughter/veterinary simulation is recorded. | Exact placed containment geometry, host-instance evidence, output distribution and balance/save-restore validation. |
| Recipes (9 representative baselines) | Stable recipe ID/version, category/tags, typed input groups/alternatives, normalized quantity, output/effect, station/tool/capability, prerequisites, duration/labor, quality/safety, cancellation/interruption and transaction ownership. Crafting §§4.1–5.1 and 4.2.1–4.2.4. | 9/9 typed Proposed records; 23 physical quantity entries normalized to Item Catalog §6.12; all referenced item IDs resolve; outputs use explicit item/target/module/state forms. | Balance, transaction execution/idempotency, actual station instances and runtime validation. |
| Construction projects/modules (5 project families; 12 modules) | Stable project/module ID/version, nominal footprint, host/anchor, materials, labor/time, capacity/effect, prerequisites, operating inputs, integrity, repair/faults, decommission/salvage and transaction ownership. Crafting §§11.2.1–11.2.11. | 12/12 Proposed module installation profiles and 12/12 diagnosed repair profiles; candidate host/local-key/graph bindings are documented; module definitions are separated from placed instances. | Exact placed host instances, final transforms/clearance, collision/navigation, physical capacity-instance records and implementation evidence. |

### 7.1 Design-coverage disposition

**W4.2 is CLOSED at the GDD design-coverage level (3/3).** The bounded content families above now have explicit per-entry definition fields and owner references. This does not approve Proposed content and does not claim localization, assets, placed geometry, runtime schema validation, balance or production readiness.

The remaining placed-instance/geometry/asset/localization work is tracked as production or validation evidence, not as missing product-design definition. Do not raise the design score again for implementation evidence or commit volume.

**Current score projection:** W4.2 3/3; W7.1 3/3; W7.5 2/3; total documented design coverage 99/100. W7.5 independent final closure review remains open.

