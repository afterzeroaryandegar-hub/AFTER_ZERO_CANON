# AFTER ZERO — Fixture, Interaction Anchor & Module-Placement Readiness Audit

- Status: **PROPOSED DOCUMENTATION AUDIT — NOT CANON**
- Audit date: 2026-12-31
- Scope: fixture/interaction contract, all 20 proposed module-to-host/graph/anchor bindings, all 18 building graph templates, placed-anchor evidence contract, interaction selection, access/egress, and persistence ownership.
- Sources: `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` §§11, 17, 21, 23–25; `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` §§18.9–18.14 and §§10.24–10.30; `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json`; `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` §§11.2.2, 11.2.8, 11.2.10 and 11.6; `TECHNICAL_ARCHITECTURE.md` §§5, 8–10; `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` §§2.2, 3.2, 4 and 9; `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md` §§3–5; QA plan §§13.1–13.4.
- Static document/catalog review only. It does not establish that any fixture or module has been physically placed, can be reached in-game, or has passed runtime interaction/persistence tests.

## 1. Executive disposition

The source contract is structurally strong at the semantic identity and evidence-schema level, but it is not a placed-fixture catalogue and does not yet establish production-ready fixture placement.

Verified:
- 18 building graph templates exist.
- 20 proposed module-to-host/graph/local-key/fixture-anchor binding records exist.
- 18 bindings name one explicit host building and resolve to an existing graph and declared room/site key expression.
- 2 bindings are intentionally polymorphic: perimeter barrier segments require a specifically authored perimeter endpoint; reinforced gates reuse an existing compatible portal and must not create a portal of their own.
- All 20 bindings remain `PROPOSED`.
- No duplicate full binding tuple was found in the 20-record export.
- The small-apartment bedroom binding uses the declared stable-unit-key expression and resolves when the unit namespace is normalized to a representative unit key.
- The placed-anchor evidence contract explicitly requires exact instance identity, coordinate frame, transform, footprint, vertical and clearance envelopes, support, collision/navigation, access/egress and camera evidence.

Not verified:
- No placed fixture/anchor instance, coordinate, transform, footprint, approach vector, interaction radius, capacity instance, collision profile or QA evidence is linked for any of the 18 archetypes.
- The 20 records are module eligibility bindings, not a complete inventory of all ordinary doors, cupboards, drawers, shelves, refrigerators, switches, panels, work surfaces or searchable containers.
- No runtime interaction, actor reachability, prompt arbitration, container transaction, save/load or module-placement behavior was executed.

## 2. Scope distinction: three different records

These concepts must not be conflated:

1. **Fixture definition** — reusable type and version (for example, searchable cupboard or utility panel), including interaction type, visual/audio states, persistence policy and prompt metadata.
2. **Semantic fixture/module anchor** — stable definition-level key associated with a room, portal or exterior-site endpoint. It grants a possible attachment/interaction location only; it is not a placed object or a capacity grant.
3. **Placed anchor / fixture instance** — world-scoped instance with stable ID, exact host tuple, coordinate frame, transform, geometry, approach and clearance envelopes, collision/navigation references, owner references and evidence.

A room node is not a fixture anchor. A module-host binding is not a module instance. A module instance is not a service capacity record. A visual prop is not automatically an interactable.

## 3. Twenty-binding static cross-check

| # | Module definition | Candidate host | Graph key expression | Semantic anchor | Static disposition |
|---:|---|---|---|---|---|
| 1 | `construction.module.def.shelter.sleeping_area` | `building.def.residential.community_shelter` | `sleep.a OR sleep.b` | `fixture.module_anchor.sleeping_area.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 2 | `construction.module.def.shelter.sleeping_area` | `building.def.residential.small_apartment_block` | `unit.<stable_unit_key>.bedroom` | `fixture.module_anchor.sleeping_area.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 3 | `construction.module.def.storage.shelving` | `building.def.industrial.warehouse_storage` | `main OR secondary` | `fixture.module_anchor.storage.shelving.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 4 | `construction.module.def.storage.shelving` | `building.def.industrial.main_workshop` | `tools OR materials` | `fixture.module_anchor.storage.shelving.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 5 | `construction.module.def.storage.shelving` | `building.def.outskirts.small_farmstead` | `storage` | `fixture.module_anchor.storage.shelving.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 6 | `construction.module.def.utility.water_storage` | `building.def.industrial.municipal_utility` | `utility` | `fixture.module_anchor.utility.water_storage.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 7 | `construction.module.def.utility.water_storage` | `building.def.outskirts.small_farmstead` | `yard OR storage` | `fixture.module_anchor.utility.water_storage.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 8 | `construction.module.def.utility.water_storage` | `building.def.residential.community_shelter` | `storage` | `fixture.module_anchor.utility.water_storage.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 9 | `construction.module.def.utility.water_treatment` | `building.def.industrial.municipal_utility` | `utility` | `fixture.module_anchor.utility.water_treatment.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 10 | `construction.module.def.utility.water_treatment` | `building.def.outskirts.small_farmstead` | `kitchen` | `fixture.module_anchor.utility.water_treatment.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 11 | `construction.module.def.medical.treatment_station` | `building.def.medical.small_center` | `treatment.a OR treatment.b` | `fixture.module_anchor.medical.treatment_station.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 12 | `construction.module.def.workshop.workbench` | `building.def.industrial.main_workshop` | `bay` | `fixture.module_anchor.workshop.workbench.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 13 | `construction.module.def.workshop.workbench` | `building.def.industrial.garage_vehicle_repair` | `bay` | `fixture.module_anchor.workshop.workbench.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 14 | `construction.module.def.food.processing_station` | `building.def.outskirts.small_farmstead` | `kitchen` | `fixture.module_anchor.food.processing.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 15 | `construction.module.def.food.processing_station` | `building.def.residential.community_shelter` | `kitchen` | `fixture.module_anchor.food.processing.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 16 | `construction.module.def.agriculture.garden_plot` | `building.def.outskirts.small_farmstead` | `yard` | `fixture.garden_plot.primary` | RESOLVES TO DECLARED NODE/SITE KEY |
| 17 | `construction.module.def.husbandry.poultry_pen` | `building.def.outskirts.small_farmstead` | `yard` | `fixture.husbandry.poultry_pen_anchor` | RESOLVES TO DECLARED NODE/SITE KEY |
| 18 | `construction.module.def.defense.barrier_segment` | `POLYMORPHIC / AUTHORED HOST` | `Exact authored exterior perimeter segment key; no interior room key is inferred` | `fixture.module_anchor.defense.barrier_segment.<stable_local_key>` | HOST/KEY DEFERRED BY CONTRACT |
| 19 | `construction.module.def.defense.reinforced_gate` | `POLYMORPHIC / AUTHORED HOST` | `Reuse the exact existing portal local key in that building's §18.11 graph instance` | `No module-owned anchor` | HOST/KEY DEFERRED BY CONTRACT |
| 20 | `construction.module.def.defense.observation_point` | `building.def.security.small_watch_post` | `post` | `fixture.observation.primary` | RESOLVES TO DECLARED NODE/SITE KEY |

Summary:
- 18/18 explicit-host bindings resolve to a declared graph and matching local node/site expression, including the stable-unit-key-qualified apartment bedroom.
- The two host-polymorphic records remain intentionally deferred until a specific authored perimeter segment or compatible existing portal is selected.
- No duplicate full binding tuple was detected.
- Reuse of a semantic anchor-key string across different building instances or host rooms is permitted only because the full host tuple scopes its identity; a placed anchor must still receive its own stable `anchor_instance_id`.
- Alternative expressions such as `sleep.a OR sleep.b`, `main OR secondary`, and `tools OR materials` are selection sets, not permission to instantiate one module at every alternative. One selected host/key must be resolved per module instance unless the owning definition explicitly authorizes multiple instances.
- The two water-related modules in the municipal utility share the same room node but use distinct semantic anchor keys. Their physical separation, support, service access and clearance remain unverified; the room match alone does not prove coexistence.

## 4. Cross-archetype fixture readiness register

All 18 archetypes remain `EVIDENCE_NOT_LINKED` in the placed-anchor ledger. The graph and module bindings provide semantic candidates only.

| # | Building archetype | Fixture/module anchor disposition | Principal blockout question |
|---:|---|---|---|
| 1 | `building.def.residential.starting_home` | 0 | No explicit module binding in this export |
| 2 | `building.def.residential.community_shelter` | 3 | 3 candidate binding(s): sleep.a OR sleep.b; storage; kitchen |
| 3 | `building.def.medical.small_center` | 1 | 1 candidate binding(s): treatment.a OR treatment.b |
| 4 | `building.def.commercial.general_grocery` | 0 | No explicit module binding in this export |
| 5 | `building.def.industrial.main_workshop` | 2 | 2 candidate binding(s): tools OR materials; bay |
| 6 | `building.def.industrial.warehouse_storage` | 1 | 1 candidate binding(s): main OR secondary |
| 7 | `building.def.industrial.municipal_utility` | 2 | 2 candidate binding(s): utility |
| 8 | `building.def.outskirts.small_farmstead` | 6 | 6 candidate binding(s): storage; yard OR storage; kitchen; yard |
| 9 | `building.def.residential.detached_row_houses` | 0 | No explicit module binding in this export |
| 10 | `building.def.residential.small_apartment_block` | 1 | 1 candidate binding(s): unit.<stable_unit_key>.bedroom |
| 11 | `building.def.commercial.local_pharmacy` | 0 | No explicit module binding in this export |
| 12 | `building.def.commercial.hardware_general_goods` | 0 | No explicit module binding in this export |
| 13 | `building.def.commercial.small_service_office` | 0 | No explicit module binding in this export |
| 14 | `building.def.industrial.garage_vehicle_repair` | 1 | 1 candidate binding(s): bay |
| 15 | `building.def.outskirts.agricultural_shed` | 0 | No explicit module binding in this export |
| 16 | `building.def.outskirts.roadside_service_stop` | 0 | No explicit module binding in this export |
| 17 | `building.def.security.small_watch_post` | 1 | 1 candidate binding(s): post |
| 18 | `building.def.industrial.large_shell` | 0 | No explicit module binding in this export |

The register is not a claim that each building needs a fixture or module in every listed room. Missing bindings mean no candidate is registered in this export; they do not prove the building has no ordinary interactive fixture requirements.

## 5. Interaction-anchor minimum contract

Before an ordinary fixture is accepted as interactable, its definition and placed instance must resolve:
- stable fixture definition ID/version and placed fixture instance ID;
- exact building definition/version, placed building instance, graph/version and room/floor local key;
- semantic anchor key and stable world-scoped anchor instance ID;
- declared coordinate frame and authored local transform;
- interaction type, approach direction and actor eligibility;
- interaction reach/clearance envelope and obstruction rules;
- target-selection priority metadata where more than one anchor can be eligible;
- visual state set, authoritative gameplay state and corresponding audio event profile;
- container/inventory owner reference when applicable;
- persistence policy and restore owner;
- player-facing prompt/accessibility metadata and localization-ready text keys;
- evidence references, acceptance cases and owner for each unresolved field.

Do not infer a universal interaction radius, reach distance, angle, offset or prompt priority from the current documents. These values require an approved interaction profile and measured blockout geometry.

## 6. Approach, reachability and spatial coexistence

Each placed anchor must have a valid approach that is compatible with the actor profile and room topology:
- Approach direction must be authored in the declared local coordinate frame and transformed consistently with the placed building instance.
- The actor must be able to reach the interaction point without crossing static collision or an unauthorized portal.
- The approach/interaction envelope must not overlap a required door swing, doorway clear width, stair landing, egress lane, vehicle/service bay or another module's required operating envelope.
- A fixture must not be accepted solely because its pivot or mesh origin lies inside a room.
- Large/grounded fixtures require support-surface and load evidence; wall-mounted fixtures require an authored support/wall reference.
- Exterior-site anchors require contained footprint, weather/exposure and access context where relevant; they must not be treated as interior-room anchors.
- Multi-floor anchors require a floor-qualified host and a valid traversal route; a world-space proximity check cannot replace floor/room identity.
- If a fixture becomes blocked by a door state, destruction or a placed module, its interaction availability and player feedback must match the authoritative state.

No placement dimensions or clearance values are proposed in this audit.

## 7. Interaction arbitration and feedback risks

The current contract specifies a short camera-center ray query, a distance check and a shared typed interaction interface; the building fixture contract also requires priority based on distance, facing, visibility and action priority.

Required implementation decisions/evidence still needed:
- Define one owner for candidate discovery and final target arbitration; avoid independent UI and fixture scripts selecting different targets.
- Use a stable tie-break rule for nearly equal candidates and a hysteresis policy to prevent prompt flicker at adjacent fixtures.
- Distinguish "visible to camera" from "physically reachable"; camera ray visibility alone is not proof of a valid approach.
- Define how occluded-but-reachable, visible-but-blocked, out-of-range and unauthorized targets are filtered and communicated.
- Ensure prompt text, icon and action dispatch all refer to the same selected fixture instance and current authoritative state.
- Verify that camera rotation/occlusion presentation never changes collision, access or interaction truth.
- Ensure interaction cancellation, actor interruption and repeated input cannot execute the same state-changing action twice.

These are acceptance gaps, not new player mechanics.

## 8. Searchable container transaction and persistence

The existing design assigns container contents to the inventory/loot owner and fixture location/access/presentation to Building. Preserve that ownership split.

Required invariants:
- Search completion and item transfer are atomic from the player's perspective.
- Repeated or interrupted searches cannot duplicate contents, transfer the same stack twice or silently erase items.
- The visual open/searched state reflects the authoritative container state.
- A destroyed or inaccessible fixture does not erase contents unless an explicit gameplay rule defines that outcome.
- Save only authoritative container/fixture deltas under their owning systems; do not serialize transient search animation frames or scene-node references.
- Restore the building/fixture identity before applying container state; unresolved fixture identity must fail safely and preserve recoverable loot data.
- Repeated restore is idempotent and emits no duplicate loot, audio or interaction completion event.

## 9. Module placement, capacity and ownership safeguards

For module-bound anchors:
- Resolve the exact host definition/version, placed building instance, graph/version, selected room/portal/site key, semantic anchor key, module definition/version and selected variant before reserving materials.
- Conditional candidates fail closed unless the specific placed graph and anchor are authored and compatible.
- A reinforced gate references an existing portal and access-state owner; it cannot create, rename, move or duplicate a graph portal.
- A perimeter barrier requires an exact authored perimeter segment; it cannot be freely placed or infer an interior room.
- A placed module requires its own stable module instance and accepted construction transaction.
- Capacity (sleeping slots, treatment positions, storage, work positions, crop plots, animal enclosures or throughput) is a separate owner-scoped record. Anchor presence does not create capacity.
- Validate the full operating footprint, service/maintenance clearance, actor approach and egress before installation.
- Prevent duplicate capacity references, stock ledgers and module installation transactions.
- If the anchor is absent, optional host node omitted, host version incompatible or geometry validation fails, reject placement before material reservation/consumption.

## 10. Persistence and identity edge cases

Add explicit QA coverage for:
- fixture definition version changed while a save references the prior fixture instance;
- fixture moved within the same room while retaining semantic meaning versus moved to a different room/anchor meaning;
- module anchor absent because optional room/variant is not instantiated;
- module placed and capacity transaction committed but save occurs before visual completion;
- container search interrupted before commit and after commit;
- fixture destroyed while its container still owns contents;
- two fixtures competing for one interaction target;
- repeated restore of fixture state, module state and container state;
- missing fixture/module definition version during restore;
- placed anchor transform changed by a blockout revision, invalidating prior geometry/traversal evidence.

## 11. Cross-source owner and QA reconciliation

The source-owner pass confirms the following boundaries. These are documentation reconciliations, not approvals of proposed implementation details:

- **Interaction authority:** Technical Architecture §5 places an interaction controller on the Player and calls for explicit component methods/typed signals. Building §23 assigns interaction validation to Player & Interaction; UX owns prompts, accessible feedback and translated strings. The current sources do not name a single concrete candidate-discovery/arbitration implementation owner or settle tie-break/hysteresis behavior. Keep that as an implementation decision and acceptance gap; do not assign it to UI or individual fixture scripts by implication.
- **MVP boundary:** UX §2.2 limits the MVP interaction prompt to doors, loot containers and Safehouse. The full-product fixture/module catalogue and its evidence requirements do not expand MVP 0.1. MVP acceptance remains governed by `MVP.md`.
- **Module definitions and placement:** Construction §11.2.2 defines twelve proposed module definitions; §11.2.8 states that nominal footprints are proposed clear-space targets, not proof that a candidate host has room. Exact anchors, collision/navigation, access and egress still require authored level briefs and blockout evidence. §11.6 assigns construction project/module identity and separates Building/World anchor ownership, Economy/Storage stock, Inventory custody and Crafting work-order lifecycle. These contracts support the audit's rule that an anchor does not itself grant capacity or authorize material consumption.
- **Persistence ownership:** Save/Load §4 assigns World/buildings the stable building/graph/room/portal/fixture references, placed-anchor identity and authored transform data, plus mutable building/interactable state. Loot/container contents remain with their owning inventory/loot domain. This is a proposed full-product ownership map, not an approved save schema or permission to serialize scene nodes, presentation state or duplicate owner data.
- **QA traceability:** QA §13.4 already defines 18 per-archetype `FIXTURE-ARCH-001…018` cases and 14 global `FIXTURE-GLOBAL-001…014` cases. The audit's unresolved fields should link to these IDs; none is evidence of a passed test. Physical placement, collision/navigation, interaction arbitration, container transactions and save/restore remain unexecuted.

### Static reconciliation result

A fresh structural check of the current proposed exports found 18 graph templates, 20 module-anchor bindings and 12 construction-module definitions. All 20 binding records reference an existing module definition and remain `PROPOSED`. The 18 explicit-host bindings resolve to their declared graph and local-key expression; the two intentionally polymorphic defense bindings have no fixed graph ID and remain dependent on a specifically authored perimeter segment or compatible existing portal. This does not validate placement geometry or runtime eligibility.

## 12. Change-control disposition

No graph JSON, fixture definition, anchor key, room, portal, module compatibility, capacity quantity, transform, interaction radius, placement coordinate, MVP boundary or Canon decision was changed.

The audit does not create a full ordinary-fixture inventory. It records the distinction between the existing semantic module-binding export and the still-missing placed fixture/anchor evidence.

Recommended owner follow-ups:
1. Level Design: provide one fixture/interaction schedule per archetype, distinguishing ordinary fixtures from module-host anchors.
2. World/Building: issue placed instance IDs, exact host tuples and coordinate-frame declarations.
3. Technical Art/Physics: provide footprints, vertical/clearance envelopes, support and collision profiles.
4. UX/Gameplay: resolve interaction reach, candidate filtering, arbitration, prompt metadata and cancellation semantics.
5. Inventory/Loot: define container transaction and authoritative persistence ownership.
6. Construction/service domains: validate module installation and separate capacity records.
7. QA: link evidence to the acceptance cases in QA §13.4.

## 13. Validation boundary

- Static source and JSON review only.
- 20/20 binding records are Proposed; 18 explicit-host records resolve to declared graph/local-key expressions; 2 polymorphic records remain host-specific by design.
- No duplicate complete binding tuple found.
- All 18 placed-anchor ledger rows remain `EVIDENCE_NOT_LINKED`.
- No placed geometry, transform, footprint, reachability, collision, navigation, camera, interaction, container transaction, save/load or performance test was executed.
- Status remains Proposed / Not Canon.
