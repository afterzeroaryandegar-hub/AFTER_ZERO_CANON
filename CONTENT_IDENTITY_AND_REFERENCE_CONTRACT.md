# AFTER ZERO — Content Identity & Stable Reference Contract

- Version: 1.0
- Status: **WORKING DESIGN CONTRACT — PROPOSED; NOT CANON**
- Authority: `GDD.md`, `MVP.md`, `DECISIONS.md`, `TECHNICAL_ARCHITECTURE.md`
- Related documents: `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md`, `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md`, `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md`, `CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md`, `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md`
- Purpose: reconcile definition IDs, placed-instance IDs, and definition-local keys before persistent content is implemented.
- Scope: future full-game content identity plus the narrow stable IDs required by MVP interactables. This document does not approve catalog entries, add MVP features, change the approved save schema, or authorize migrations.

## 1. Core identity rules

1. A **definition ID** identifies reusable authored content.
2. An **instance ID** identifies one placed occurrence in one world.
3. A **local key** identifies a child element only inside its owning definition and version.
4. A **runtime node name/path** is never a persistent identity.
5. Display names, translations, coordinates, array positions, scene-tree order, and generated instance IDs are never substitutes for authored stable identity.
6. Definitions and local keys are immutable after they are referenced by persistent content. A semantic change requires a new definition ID or an explicit compatible definition revision.
7. IDs are identifiers, not descriptions. They must not encode localization, rarity, balance values, real-world geography, or transient state.
8. The same physical object or item must not receive multiple persistent identities merely because multiple systems reference it.

All namespaces and examples in this document remain Proposed until approved through project governance.

## 2. Token grammar

Use lowercase ASCII tokens separated by periods for globally scoped IDs.

- Each token begins with a lowercase letter or digit.
- Remaining token characters may be lowercase letters, digits, underscores, or hyphens.
- Empty tokens, whitespace, uppercase characters, localized characters, and path separators are invalid.
- The full ID must begin with its declared namespace prefix.
- IDs are case-sensitive; do not normalize malformed IDs silently.

Suggested validation pattern for a complete ID is:

`^[a-z0-9][a-z0-9_-]*(\.[a-z0-9][a-z0-9_-]*)+$`

A local key uses the same token grammar but is validated only within its declared owner scope.

## 3. Global definition namespaces

| Content type | Definition namespace | Example shape | Notes |
|---|---|---|---|
| Building | `building.def.<family>.<archetype>` | `building.def.residential.starting_home` | Reusable building archetype |
| Building graph | `building.graph.<family>.<archetype>.v1` | `building.graph.residential.starting_home.v1` | Versioned semantic room/portal topology for one building definition; `.v1` is part of the graph ID and must agree with the separate positive `graph_version` field. It is not a placed building/graph instance. |
| Landmark | `landmark.def.<archetype>` | `landmark.def.tall.silhouette` | Reusable landmark role from the owning landmark catalog |
| POI | `poi.def.<type>.<archetype>` | `poi.def.resource.discovery` | Reusable POI role from the owning POI catalog |
| Item | `item.<category>.<name>` | `item.food.preserved` | Reusable item definition |
| Room archetype | `room.<function>[.<variant>]` | `room.storage` or `room.living` | Reusable semantic room type; the variant token is optional where the function token is already unambiguous |
| Level brief | `level_brief.<family>.<purpose>` | `level_brief.res.starter.home` | Production brief, not runtime instance |
| Construction project | `construction.project.def.<family>.<purpose>` | `construction.project.def.module.installation` | Authored project definition; project runtime identity is world-scoped |
| Construction module | `construction.module.def.<family>.<purpose>` | `construction.module.def.utility.water_storage` | Authored module definition; placed module runtime identity is world-scoped |
| Module repair profile | `construction.module.repair.def.<family>.<purpose>` | `construction.module.repair.def.utility.water_storage.v1` | Reusable module-specific diagnosed repair profile; distinct from a fault ID, repair work order or module instance |
| Station/capability class | `station.class.<domain>.<capability>.v1` | `station.class.food_water_processing_surface.v1` | Reusable worksite/capability class; not a placed station, construction module, job slot or guarantee of capacity |

The existing item catalog contains candidate item IDs; their presence does not approve them for a shipped build or save.

### 3.1 Domain-owned identifiers versus global definition IDs — PROPOSED

Some existing specialist catalogs use compact domain-owned identifiers such as FAC_COMM_001, CHR_NPC_001, VEH_PASS_01, CROP_POTATO, ANM_POULTRY, RCP_FOOD_MEAL_01, MQ-01, SQ-002 and DE-001. Recipe IDs (RCP_*) are owned by the crafting/recipe catalog and require their own exact definition_version; they are not global item IDs. These compact identifiers are retained as owner-scoped domain identifiers in their current design documents; they are not all global definition namespaces and must not be reinterpreted as such.

- Faction/community IDs identify community records; Character IDs identify people; VEH_PASS_01 / VEH_UTIL_01 / VEH_CARGO_01 identify vehicle archetypes; RCP_* identifiers identify recipe definitions; crop and animal IDs identify domain definitions; MQ/SQ/DE IDs identify narrative content records.
- The owning specialist document remains responsible for the exact meaning, lifecycle, definition/version and reference contract of each family. A persisted reference must include sufficient owner and version context to resolve exactly.
- These compact IDs must not be used as physical instance IDs, record-schema versions, catalog revisions, game-build identifiers or presentation labels.
- Global reusable content definitions use the lowercase dotted namespaces in §3. A domain may adopt a new global namespace only through an explicit cross-document proposal and governance review; do not create a parallel prefix family locally.
- Existing uppercase/compact identifiers are not silently renamed or converted. Any future normalization requires a complete reference inventory, compatibility disposition and separate approval; no migration is implied.

Additional owner-specific rules:
- Vehicle archetype IDs (VEH_*) are owned by the Vehicle system and identify reusable vehicle roles only; each physical vehicle is a separate world-scoped instance. Do not create a second global vehicle-definition namespace.
- Recipe IDs (RCP_*) are owned by Crafting and identify reusable recipe definitions. Their positive recipe definition version is scoped to the exact recipe ID and is distinct from work-order record schema, catalog revision and game build.
- Module fault IDs (`fault.module.*`) are owner-scoped diagnostic vocabulary for Construction/Building repair profiles; they are not item IDs, reusable module definitions, repair work orders or global physical instances. A fault ID is valid only when declared by the exact module repair-profile definition/version.
- Station class IDs (`station.class.*`) identify reusable Crafting worksite/capability classes; a placed facility, module instance, concurrent job slot and access state remain separate owner-scoped records.
- A carried/equippable equipment item resolves through its ITEM_RESOURCE_CONTENT_CATALOG item_id and applicable equipment_profile_id. The profile is behavior metadata, not a second physical item identity. Do not create an equipment.def namespace for an item already represented by item_id.
- Journey, shipment/transfer, cargo-manifest, occupant-assignment, reservation and work-order records are persistent owner-scoped records, not reusable content definitions. Their reference shape is (world_id, record_owner_domain, record_key, record_schema_version). The owner assigns a stable record_key and lifecycle; schema version is not a content-definition version. Exact field names remain implementation-neutral and Proposed.



### 3.2 Domain-owned ID definition and roster authority index — PROPOSED

This index names the canonical definition owner for the existing compact/domain-specific ID families. It is an authority map, not a second roster and not approval of Proposed content. Exact active entries, aliases, retired entries and counts remain in the referenced source and in FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md.

| ID family / example shape | Definition or record owner | Canonical roster / source | Identity boundary |
|---|---|---|---|
| `FAC_*` | Community/Faction | FACTION_DOSSIERS.md; FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md | Community/faction record identity; service/work-role trace IDs remain aliases/roles, not independent factions. |
| `CHR_NPC_*` | Character/Social | CHARACTER_BIBLE.md | One persistent person per world; profile/roster identity is not player-control identity or a role/membership ID. |
| `VEH_*` | Vehicle | VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md | Reusable vehicle archetype only; each physical vehicle has a separate world-scoped instance ID. |
| `CROP_*`, `ANM_*` | Agriculture/Husbandry | AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md | Reusable crop/animal-group definition; plot, crop cycle and animal-group instances are separate owner-scoped records. |
| `RCP_*` | Crafting/Production | CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md | Recipe definition; exact definition version is distinct from work-order identity and schema version. |
| `MQ-*`, `SQ-*`, `DE-*`, `MN-*`, `END-*` | Narrative / Quest | MAIN_NARRATIVE_OUTLINE.md; MAIN_QUEST_CATALOG.md; SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md | Definition/archetype identity; each instantiated quest/event and applied effect has a separate world-scoped record identity. Merged aliases are not separately schedulable identities. |
| `S0*` | Scenario / World | WORLD_DISTRICT_BIBLE.md §13.1 | Authored starting-scenario definition; a scenario does not create a new world identity or duplicate district/character identities. |
| `building.def.*`, `building.graph.*`, `construction.module.def.*`, `construction.module.repair.def.*`, `station.class.*` | Building Content / Construction-Crafting | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md; CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md | Reusable definitions and local graph/anchor bindings; placed building, module, anchor and station instances are separate world-scoped records. |
| `item.*` | Item Catalog | ITEM_RESOURCE_CONTENT_CATALOG.md | Immutable physical item definition; Inventory stack and Economy stock/batch records are separate mutable instances. |
| `landmark.def.*`, `poi.def.*`, `room.*`, `level_brief.*` | Building / World Content | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md | Reusable role/archetype/production brief; each placement or child is separately scoped and cannot be inferred from display name or transform. |
| `CONV_*`, `NODE_*`, `LINE_*`, `CHOICE_*`, `INFO_*`, `MEM_*`, `RUMOR_*` | Dialogue / Narrative | DIALOGUE_CONVERSATION_BIBLE.md §12 | Proposed language-neutral dialogue/content-node identifiers; they are not actor, quest or save-record IDs. Example schema tokens are illustrative, not a shipped dialogue roster. |
| `T-*`, `TR-*` | World Timeline / Truth Ledger | WORLD_TIMELINE_TRUTH_LEDGER.md | Timeline event/period and truth-record references with explicit Truth/Belief/Claim/Rumor/Unknown provenance; they do not replace runtime event-instance or Narrative quest IDs. |
| `art.*` | Art / Animation Production | ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md §16.2 | Production asset identity/revision; distinct from gameplay definition IDs, world instances and save-record schemas. Asset manifest entries remain UNASSIGNED_NOT_SHIP until production evidence exists. |
| `sfx.*`, `amb.*`, `ui.feedback.*`, `music.*` | Audio / Soundscape Production | AUDIO_MUSIC_SOUNDscape_BIBLE.md §15.4 | Reusable audio-presentation asset identity/revision; distinct from gameplay event/stimulus identity and from `art.*`. Manifest entries remain Proposed / UNASSIGNED_NOT_SHIP until production, rights and provenance evidence exists. |\n| `asset.icon.<item_id>.v1`, `asset.world.<item_id>.v1`, `asset.icon.recipe.<recipe_id>.v1` | Item Catalog / Crafting presentation-slot references | ITEM_RESOURCE_CONTENT_CATALOG.md §§6.13–6.14, 15; CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §4.2.2 | Owner-scoped planned presentation slots, not global gameplay definitions or actual production files; not interchangeable with `art.*`. The production mapping to a source asset/revision remains a separate unassigned crosswalk. |\n| `loc.<item_id>.*`, `loc.recipe.<recipe_id>.*` | Item Catalog / Crafting localization-key conventions; UX/UI owns presentation QA | ITEM_RESOURCE_CONTENT_CATALOG.md §§6.13–6.14, 15; CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §4.2.2; UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md §12 | Deterministic owner-scoped presentation lookup keys, not content identities; translated strings remain separate. No complete global localization-key registry is implied. |
| `D-*` | Product Governance / Decisions | DECISIONS.md | Decision-record identity and approval provenance; never a gameplay/content ID. |
| `TA-*` | Technical Architecture | TECHNICAL_ARCHITECTURE.md | Architecture requirement/decision trace ID; never a runtime gameplay identity. |
| `MVP-AT-*`, `QA-FT-*` | QA / Acceptance Traceability | MVP_ACCEPTANCE_TEST_TRACEABILITY.md; QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md | Test-case identity; not runtime content, world or save-record identity. |

**Explicit non-families / legacy-example disposition:** Character Bible §14 is the only source that previously showed `CHR_PLAYER_001`, `CHR_LEADER_*`, `REL_*`, `DIA_*` and `ARC_*` as generic ID examples. Those examples are retired as proposed namespace suggestions, not active IDs or approved namespaces. Player control uses `player_control_id` plus `controlled_character_ref`; a leader is an existing person ID plus Community/Faction role state; relationships remain Character/Social-owned records; dialogue uses the registered `CONV_*`/node/line/choice/info/memory/rumor families; character arcs use the Narrative thread/quest/event IDs. No parallel namespace is registered or migrated.

**Additional profile/legacy-name boundary:** `WPN_*` and `AMMO_*` in Combat/Item Catalog are owner-scoped behavior/compatibility profile keys resolved through physical `item.*` definitions; they are not additional physical-item or global definition namespaces. `FAC_REL`, `FAC_EVT`, `FAC_RUMOR` and `FAC_ASSET` are explicitly not approved ID families. Narrative Bible §13's former `CHR_<DOMAIN>_*`, `QST_*`, `EVT_*`, `LOC_*`, `DIA_*` and `STORY_*` suggestions, like Character Bible §14's former `CHR_PLAYER_*`, `CHR_LEADER_*`, `REL_*`, `DIA_*` and `ARC_*` suggestions, are retired examples and are not active namespaces. The current registered owner families and owner-scoped record tuples above control.

\n**Owner-scoped presentation-key clarification — PROPOSED:** The `asset.icon.<item_id>.v1`, `asset.world.<item_id>.v1` and `asset.icon.recipe.<recipe_id>.v1` forms are planned slot references assigned by the Item Catalog/Crafting owners. They are not a global gameplay definition family, do not prove a file exists, and are not interchangeable with production `art.*` identities. A production crosswalk from each slot to an approved source asset/revision must be authored separately. Likewise, `loc.<item_id>.*` and `loc.recipe.<recipe_id>.*` are deterministic owner-scoped localization keys, not content identities; localized strings and coverage remain UX/UI production deliverables. Lowercase `loc.*` does not revive retired uppercase `LOC_*` examples.\n\n**Registry maintenance rule:** any new family, ID rename, alias, merge or retirement must update the owning source first, then this identity contract and the full roster register. The change must enumerate every reference site and define compatibility/retirement behavior. A mention in a narrative, quest, level brief, economy row or QA case does not create a new definition. Reuse of a retired ID is prohibited. This rule does not authorize a migration or change to the approved MVP identifiers.

This distinction preserves current domain vocabulary while keeping the global identity contract unambiguous. It does not approve new namespaces or change MVP identifiers.

## 4. World-scoped instance identity

A placed instance must resolve independently of runtime scene composition.

| Instance type | Proposed ID shape | Stable source |
|---|---|---|
| Building | `building.inst.<world_id>.<placement_key>` | Authored placement record or deterministic world-generation placement key |
| Landmark | `landmark.inst.<world_id>.<placement_key>` | Authored placement record |
| POI | `poi.inst.<world_id>.<placement_key>` | Authored placement record |
| Construction project | `construction.project.inst.<world_id>.<project_key>` | Accepted authored project/worksite record |
| Placed construction module | `construction.module.inst.<world_id>.<module_key>` | Committed placement/output record; never derived from node path or array order |

The `world_id` and `placement_key` must each be valid tokens. A placement key is assigned by the authored placement/content record; it must not be derived from a mutable scene-tree index, node path, display name, or raw transform alone.

For a fixed world identity and supported world-generation/content revision, the same logical placement must resolve to the same instance ID. If a new world-generation revision materially changes placement identity, compatibility must be handled explicitly; the loader must not silently bind old saved state to a different building.

### 4.1 Route and route-segment identity — PROPOSED

Routes are owned by the World/District route graph, not by landmark, POI, quest or vehicle catalogs. Do not introduce a parallel global `route.def` namespace merely to identify a path. A persistent route reference uses the owner-scoped tuple `(world_id, route_graph_owner_id, route_key, route_definition_version)`. `route_key` is authored by the route graph or produced from a stable domain-separated generation key; it must not be derived from display labels, array order, current path geometry or mutable coordinates alone. A route segment, when independently addressable for closure/access state, uses a distinct local key within the same route-graph owner and version. A journey or itinerary references the exact route tuple and owns its travel/transition provenance; it does not duplicate route topology. Route-graph changes that alter persistent identity or connectivity require an explicit version/compatibility disposition. This tuple is a Proposed owner-scoped reference shape, not a new global namespace or MVP requirement.

## 5. Building child identity: floor, room, portal and fixture

Floors, rooms, portals, and fixture anchors are definition-local children. They do not need globally unique IDs independent of their building.

Each child has:
- `local_key`: unique within the owning building definition and definition version;
- `kind`: one of `floor`, `room`, `portal`, or `fixture`;
- optional `archetype_id`: a reusable global definition reference where applicable;
- authored semantic role and compatibility metadata.

A persistent child reference is the tuple:

`(building_instance_id, building_definition_id, definition_version, child_kind, local_key)`

Do not flatten this tuple into a new global string unless a future storage/API contract requires it. If flattened later, use an unambiguous escaped or length-prefixed encoding, not ad-hoc string concatenation.

### 5.1 Floors

- Each floor has a stable `floor_key` unique within its building definition/version.
- Floor order/elevation may change without changing identity only if the floor retains the same semantic and compatibility role.
- A materially different floor layout requires a new definition revision and explicit compatibility review.

### 5.2 Rooms

- A room's `room_archetype_id` describes its reusable function; its `room_key` identifies that particular room in the building definition.
- Two rooms may share the same archetype but must have different local keys within the same building definition/version.
- Room keys must not be generated from display labels or array order.

### 5.3 Portals and doors

- A portal is the authoritative identity for a traversable connection between two spaces or between a space and the exterior.
- A door, where present, is a stateful component of that portal; do not create a second independent persistent door identity for the same physical opening.
- A portal local key is unique within its owning building definition/version.
- Portal endpoints must resolve to valid room/floor keys or an explicit exterior endpoint.
- Door open/closed/locked/damaged state is stored against the portal reference and is owned by the designated world/building state owner.
- Window visual or damage state does not create a zombie traversal route. The approved rule that zombies never enter buildings through windows remains controlling.

### 5.4 Fixture anchors and containers

- A fixture anchor has a stable local key within the building definition/version.
- A searchable container instance is identified by the owning building instance plus its fixture/container local key.
- Container inventory contents remain owned by Inventory; the building/fixture system owns only the authored anchor and its world interaction state.
- A container's contents must not be duplicated in both building state and inventory state.

### 5.5 Building graph, portal and module-anchor identity — PROPOSED

- A semantic room/portal graph is a reusable child definition of one exact building definition/version. Its global `graph_id` uses the `building.graph.*.v1` namespace and carries a separate positive `graph_version`; the suffix and numeric field must agree.
- A graph node's `room_local_key` and a graph edge's `portal_local_key` are building-local keys scoped by the exact building definition/version, graph ID/version and placed building instance. The reusable room archetype (for example `room.kitchen`) is not the room instance/local key.
- Shared graph nodes retain their authored local key. Repeated apartment/row-house nodes and portals require a unit-local namespace qualified by the exact stable `unit_key`; use an expression such as `unit.<stable_unit_key>.bedroom` until the level brief authors the actual unit key. Never derive a unit key from array order or generated index.
- A module's candidate host/graph/local-key/fixture-anchor binding is a Building Catalog registry entry, not a placed instance or a globally reusable content definition. Its `binding_key` is unique within that registry revision and is not persisted as an independent world identity.
- A fixture anchor key is stable within the exact building definition/version and graph scope. A placed anchor has a distinct world-scoped `anchor_instance_id` and references the exact building instance, graph revision, room/portal/site endpoint, fixture key and coordinate frame.
- A reinforced gate references an existing portal identity and access-state owner; it has no independent portal transform or module-owned portal key. An exterior/perimeter module references an authored site/perimeter endpoint. Neither may synthesize a graph edge.
- The graph and binding export does not imply a placed building instance, geometry, transform, collision/navigation result, access/egress evidence or placement permission. Missing or unresolved host/graph/local-key/anchor references fail closed before material reservation.

## 6. Definition versioning and compatibility

- `definition_version` is a positive integer scoped to one definition ID.
- A definition version is immutable after publication to a supported save.
- Content-definition version, content-catalog version, save-schema version, world-generation version, and game-build identifier are separate compatibility dimensions.
- A display-text correction may not require a gameplay definition version change; a change to child identity, room/portal connectivity, interaction meaning, or persistent fields does.
- Existing local keys may be retained across versions only when they preserve the same semantic identity and compatibility contract.
- A removed or repurposed local key must be explicitly retired; it must never be reassigned to a different room, portal, or fixture.
- No migration is implied. Any migration requires an actual compatibility need, an explicit deterministic mapping, recovery behavior, and separate approval/testing under the persistence authority.

### 6.1 Definition and reference lifecycle — PROPOSED

Every persistent reference resolves against an explicit owner scope and exact identity/version tuple. Resolution has one of these outcomes:

- **Active:** the exact ID and referenced definition version are present and supported.
- **Deprecated:** the identity remains resolvable for existing saved state, but new authoring, drops, recipes or placements are disallowed by the owning catalog policy. Deprecation alone never deletes or converts existing instances.
- **Retired:** no new references may be authored. Existing saves still require an explicit compatibility disposition: retain the old definition for read/restore, map through an approved deterministic compatibility entry, or preserve the unresolved record without activating dependent behavior. Retired IDs are never recycled.
- **Unresolved/incompatible:** the exact required identity/version cannot be resolved safely. Preserve the original save generation and raw reference/payload for recovery; do not guess, bind by display name, substitute a nearby definition, or partially apply dependent state.

A compatibility mapping, if later approved, is keyed by the complete source identity and source version (including owner scope/local key where applicable), names one exact target identity/version or an explicit no-longer-representable disposition, and declares its deterministic transformation, loss limits, provenance and recovery behavior. A mapping is not a general alias and cannot redirect one physical instance to two targets. Many-to-one mapping is permitted only when the source records are proven semantically mergeable and no unique ownership, quantity, history or narrative dependency is lost; otherwise reject and preserve unresolved records.

A local key is immutable within its definition/version. Across definition versions it may carry forward only with the same semantic role. A removed key is retired, not reassigned. If a child is split, merged, or changes meaning, a compatibility entry must explicitly state whether the old state can be mapped losslessly; absent that proof, fail closed for that dependent state. A changed scene layout or runtime node structure alone does not change a persistent key.

Optional references are not a license to ignore integrity: the owning contract must declare them optional and define deterministic skip/fallback behavior. Missing required references block the dependent pending operation before live mutation. Missing optional references suppress only their declared optional dependent behavior; they cannot invalidate already committed authoritative state in another domain.

No compatibility mapping, alias registry, automatic migration, content-pack support or MVP behavior is approved by this Proposed policy.

## 7. Reference integrity rules

A catalog validator must check:

1. Every global definition ID conforms to its namespace and token grammar.
2. Global definition IDs are unique within the catalog.
3. Every referenced definition ID resolves exactly once.
4. Every building definition/version has unique local keys per child kind.
5. Every portal endpoint resolves to an existing room/floor or an explicit exterior endpoint.
6. Every fixture/container anchor belongs to exactly one building definition/version.
7. Every placed instance references an existing definition and supported version.
8. Every placement key is unique within its world.
9. No runtime node path, scene-tree index, translated display name, or coordinate-only key is used as persistent identity.
10. Removed/retired IDs are not reused.
11. Item IDs and building IDs are not conflated with mutable runtime instance IDs.
12. Persistent references include enough owner/version context to resolve deterministically.
13. Every retired definition/local key has an explicit compatibility disposition; a deprecated identity remains resolvable for existing saves.
14. Every compatibility mapping is exact, deterministic, one-way for the declared source tuple, provenance-bearing and non-destructive; ambiguous or lossy mappings fail closed.
15. Optional references are explicitly declared and have a deterministic fallback/skip; required references are validated before dependent live mutation.

A validator reports all violations with file, row/entry, offending ID/reference, and rule identifier. It must not auto-correct IDs or rewrite content.

Dialogue-content validation (full-product, Proposed) additionally checks:
16. Every production `CONV_*`, `NODE_*`, `LINE_*`, `CHOICE_*`, `INFO_*`, `MEM_*` and `RUMOR_*` reference uses its registered owner family and stable identity; no display text or retired/legacy alias is used as an identity.
17. Every production InformationGrant/InformationCheck resolves exactly one declared target definition ID and positive definition version, typed claim/report/belief or procedural-knowledge class, explicit character or institution/faction recipient scope, source/provenance reference, and owning-domain effect route. A procedural grant must resolve a named character holder and acquisition event identity; claim/report effects must not be routed to Character/Progression as procedural KnowledgeState.
18. Every referenced conversation, node, line, choice, information and memory definition resolves exactly once at its declared version; required unresolved references fail validation, while optional references declare their deterministic fallback. The validator reports the precise asset/node/effect and violated rule and never silently substitutes a recipient, target, version or owner.


## 8. MVP 0.1 boundary

MVP uses only the stable identity needed for its approved authored interactables:
- authored searchable containers;
- doors/portals whose state is saved;
- the Safehouse state that is explicitly persisted.

The exact MVP save fields and restore order remain controlled by `TECHNICAL_ARCHITECTURE.md`. This contract does not add building catalogs, landmarks, POIs, room graphs, full building persistence, content-pack migration, or any full-game domain to MVP.

## 9. Ownership and implementation handoff

- Building Content authors building definition IDs/versions, semantic graph IDs/versions, room/portal local keys, fixture-anchor keys and candidate module-binding registry entries.
- World/Building owns placed building/graph/anchor instances, portal and fixture state, coordinate-frame references and structural support; it does not own reusable room archetypes or module definitions.
- Construction/Building owns placed module instances, module host references, module placement state and repair transaction state. The module repair-profile definition and bounded fault vocabulary remain authored by the Construction/Crafting owner.
- Crafting/Production owns recipe definitions, definition versions, typed input requirement groups, output/effect specifications and work-order lifecycle; source quantities/custody remain with Inventory or Economy/Storage.
- Item Catalog owns immutable item definitions and their category/functional-tag metadata. Inventory references the exact item definition/version and owns mutable stack quantity/custody, subject to the Economy/Storage freshness exception.
- World Placement authors world-scoped instance IDs and placement keys.
- The building/world state owner persists portal and fixture interaction state.
- Inventory owns physical item/stack quantity and custody, plus condition/durability for non-food items. For perishable food, Economy/Storage owns the single batch freshness state and elapsed-exposure accumulator regardless of custody; Inventory references that batch record and must not duplicate or advance freshness. This exception does not transfer physical quantity/custody ownership away from Inventory.
- SaveCoordinator validates and serializes references but does not own gameplay state.
- A validator checks identity and references before content is eligible for persistence.
- The actual runtime implementation must be reviewed against `CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md` and `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md`.

## 10. Status and completion criteria

This contract resolves the **documentation-level shape** of definition IDs, instance IDs, and building-local child references. It does not claim that the content catalog has been fully validated or that a runtime implementation exists.

It is ready for implementation planning when:
- Product/technical authority approves the proposed identity contract;
- the selected MVP interactables have explicit IDs;
- a static validator exists and passes against the selected content;
- persistence tests prove stable resolution across save/load and scene-tree reorganization.

**Final status:** Proposed identity contract; documentation reconciliation only. No product scope or approved MVP behavior has changed.
