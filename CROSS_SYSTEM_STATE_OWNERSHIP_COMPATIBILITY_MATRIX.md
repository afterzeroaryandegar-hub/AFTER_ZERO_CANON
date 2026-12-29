# AFTER ZERO — Cross-System State Ownership & Compatibility Matrix

- Document version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: GDD.md, DECISIONS.md, MVP.md, TECHNICAL_ARCHITECTURE.md.
- Supporting reference: SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md and the specialist system documents.
- Purpose: coordinate mutable-state ownership, stable identity, transactions, persistence dependencies and compatibility.
- MVP boundary: this matrix does not add fields to the approved MVP save envelope, change restore order, authorize migrations, or expand MVP 0.1.

> This is an integration and review artifact. It does not replace detailed system designs or authorize implementation of full-game systems.

## 1. Purpose

AFTER ZERO contains systems that read and influence shared world facts. Without explicit ownership, multiple systems may persist the same quantity, run competing clocks, apply an effect twice, or restore dependent state in an unsafe order.

This matrix answers:
1. Which system is the sole writer for a mutable fact?
2. Which systems may read it or request a change?
3. What stable identity must survive save/load?
4. What transaction or event boundary prevents duplication?
5. What must be validated before dependent state is restored?

## 2. Authority and scope

### 2.1 Authority order

1. Approved product decisions in DECISIONS.md.
2. Product requirements and MVP scope in GDD.md and MVP.md.
3. Approved MVP/P0 technical architecture in TECHNICAL_ARCHITECTURE.md.
4. Proposed full-game persistence and specialist system contracts.
5. This matrix, which summarizes dependencies and flags conflicts but cannot override higher authority.

### 2.2 Status semantics

- **Approved MVP:** only the specific fields and behavior explicitly included in MVP.md and TECHNICAL_ARCHITECTURE.md.
- **Proposed full-game:** candidate state and integration contracts from specialist documents.
- **Derived:** recomputed from authoritative state; not persisted unless a durable fact would otherwise be lost.
- **Presentation:** UI/audio/visual state; never authoritative gameplay state.

### 2.3 Explicit exclusions

This matrix does not:
- create a universal event bus or ECS;
- require asynchronous saves, cloud services, databases or networking;
- approve a save schema version or migration;
- invent new ID namespaces or silently override the stable-ID contracts owned by specialist catalogs;
- define exact balance values, content rosters, geography, or release commitments;
- authorize any system excluded from MVP 0.1.

## 3. Global invariants

1. Every mutable fact has exactly one authoritative writer.
2. Every persistent entity or record has stable identity independent of node paths, display names, localization, or memory addresses.
3. Static definitions are referenced by ID and version; runtime instances store only mutable state.
4. A transaction commits once or does not commit. Partial effects must be recoverable or explicitly represented as in-transit/failed state.
5. Replaying an event cannot duplicate a pickup, consumption, damage event, delivery, reward, harvest, treatment, or job completion.
6. Time-dependent systems use one authoritative world/session clock; no subsystem creates a competing clock.
7. Derived state is recalculated from its owner after restore.
8. Presentation state never writes gameplay state.
9. Unknown required IDs or incompatible versions fail closed; they are not silently replaced.
10. Restore validates the complete snapshot before mutating the live session.
11. MVP persistence remains bounded to the payload and order already approved in TECHNICAL_ARCHITECTURE.md.
12. A Proposed field in this matrix is not an implementation requirement.

## 4. System ownership matrix

| Domain | Sole authoritative owner | Persistent state candidates | Read-only consumers / requesters | Key identity and invariants |
|---|---|---|---|---|
| Session and world time | SimulationClock | authoritative world tick/time, session time-scale state, `world_year_index`, `world_day_of_year`, `days_since_collapse` projections | Survival, weather, AI, jobs, narrative, UI | one clock identity; calendar projections derive from the same clock; Session stores session metadata but never runs a second clock |
| World identity | World Identity | world ID, seed, authored-world/content compatibility versions | World/District, placement, persistence | world ID stable; seed and generator compatibility explicit |
| District and macro world | World/District | authored district instances and approved aggregate world deltas | Regional simulation, navigation, economy, narrative | district IDs stable; aggregates are not local stock or building state |
| Building and interiors | Building | building instance state, doors/interactables, supported destruction, installed modules and structural integrity | Navigation, AI, audio, loot, narrative, UI, Construction | Building is the sole writer of final building structure; definitions/instances and room/door IDs remain separate |
| Navigation and routes | Navigation | route graph, route discoveries, route-specific access and travel-mode availability | Player, zombie, survivor, vehicle, logistics | physical blockers remain owned by Building/Environment/Threat; route availability is derived from those facts; navmesh is rebuilt/validated |
| Player identity and transform | Player Character | player identity/customization, transform and player-owned runtime state | Camera, UI, interaction, narrative | one player record; appearance is not skill |
| Health and survival | Survival/Health | health, hunger, thirst, injuries, infection, exposure and treatment records | UI, AI reaction, animation, audio, narrative | one owner for needs/health/conditions; each effect uses a stable event ID |
| Inventory | Inventory | carried stacks, quantity, mutable item condition, stack identity and custody reference | Survival, Combat, Crafting, UI, Trade | item definition ID/version plus stack identity; food-quality state references one batch ID, not duplicated |
| Content definitions | Content Catalog | immutable item, recipe, skill, quest/event, character/faction, building/landmark, crop/animal, vehicle, dialogue and localization definitions with versions | all runtime owners | saves store definition ID/version and manifest digest; no mutable stock or world state is owned here |
| Economy and storage | Economy/Storage | site stock, reservations, transfers, freshness/spoilage batches, food/water safety state and transaction ledger | Crafting, agriculture, trade, community, vehicle refueling | physical stock counted once; custody has one current location; quality batch has one owner |
| Combat hit resolution | Combat | transient attack/hit validation result and unique hit-event identity where replay protection is needed | Player, Zombie, Health, Animation, Audio | Combat validates contact and hit once; it does not own durable health or injury values |
| Durable damage outcomes | Survival/Health | committed health/injury state and recovery/treatment status | Combat, Player, Zombie, Animation, UI | hit result is applied once; animation/VFX/audio never apply damage |
| Zombie AI | Zombie AI | active encounter state, current behavior and bounded last-known sensory clues | Navigation, World, gameplay stimuli, Combat, UI | stable actor ID; no live tracking without direct perception; no persistent audio playback state |
| Gameplay sound stimuli | Originating gameplay source system | transient source-positioned stimulus event; persist only if a long-lived gameplay consequence requires it | Zombie AI evaluates; Audio presentation plays | source system emits once; event ID is unique; audio volume/mix never changes perception |
| Audio presentation | Audio | no transient playback voices; user audio preferences live in Preferences | Player-facing audio output, subtitle/accessibility presentation | playback never writes gameplay state and is not the source of zombie perception |
| Environment and weather | Environment | weather state and local environmental conditions | Survival, AI, Agriculture, Audio, Art | one weather source; exposure accumulation is owned by Survival/Health |
| Personal skills and knowledge | Character/Progression | personal skill state, learned knowledge, traits and training progress | Community, Crafting, Combat, Medical, UI | personal capability/knowledge is not duplicated as community stock or global truth |
| Individual social state | Character/Social | personal relationships, individual memory, absence/death and personal belief state | Narrative, Community, UI | individual record has one owner; rumor provenance is separate from belief |
| Community and factions | Community/Faction | membership, leadership, policy, assignments, shared obligations and institutional records/knowledge | Economy, Character, Narrative, Regional simulation | does not duplicate individual needs, inventory, private memory or personal skill |
| Crafting and work orders | Crafting | recipe/version reference, work order, progress and declared output request | Inventory/Economy, Character, Time, UI | Crafting owns job progress; Economy owns input reservations/stock and commits output once |
| Construction work orders | Construction | site work order, labor/progress basis and completion request | Economy, Building, Character, Time, UI | Construction owns work progress; Economy owns material reservations; Building alone commits installed structural state |
| Agriculture and husbandry | Agriculture | crop/animal process state, work assignment, growth and care basis | Environment, Time, Character, Economy, UI | harvest output is a transaction into Economy once; Agriculture never owns duplicate food stock |
| Vehicle state | Vehicle | vehicle instance, condition, tank fuel, seats and operational state | Navigation, Audio stimuli, Logistics, Economy | Vehicle owns the tank and mechanical condition; fuel stock before transfer belongs to Economy |
| Logistics and cargo journeys | Logistics | journey state, route assignment, in-transit custody transition and delivery result | Vehicle, Navigation, Economy, Community, Narrative | cargo is in exactly one custody state; local and abstract travel cannot both complete |
| Narrative and quests | Narrative | quest/event lifecycle, authored story facts, evidence records and rumor source chain | UI, Character, Community, World, Faction | Narrative does not write personal belief/knowledge or world-system facts; discovered knowledge is not global truth |
| User preferences | Preferences | language, input, audio, accessibility and display options | UI, Input, Audio | separate from gameplay save and world progression |

Owner labels are proposed integration assignments unless already explicit in approved MVP architecture or a controlling system contract.

## 5. Cross-system transaction contracts

### 5.1 Item pickup

**Owner:** Inventory/Economy transaction boundary.

1. World container validates access and available stock.
2. Inventory validates item ID/version, stack compatibility, capacity, and destination.
3. A stable pickup transaction ID is reserved.
4. Source quantity is debited and player custody credited atomically.
5. Container depletion and transaction result are committed.
6. UI updates only after confirmation.

Invariant: after success, the item exists in player custody exactly once; after failure, source stock remains available or a recorded recovery state explains it.

### 5.2 Consumption

**Owner:** Inventory transaction plus Survival effect resolution.

1. Validate the item definition and use profile.
2. Validate player state and use eligibility.
3. Reserve quantity and unique use event ID.
4. Apply the survival effect once.
5. Commit quantity decrement and resulting survival state as one logical operation.
6. Emit a result for UI/audio feedback.

Invariant: neither effect nor item consumption can occur twice if the event is replayed or a save is retried. MVP food/water effects remain +35 Hunger and +40 Thirst where the approved basic items apply.

### 5.3 Damage and injury

**Owner:** Combat resolves the hit; Health/Survival owns durable health and injury state.

- One validated hit event produces one damage application.
- Animation, VFX and audio consume the resolved hit result; they do not apply damage.
- A physical bite wound and Zombie Infection are distinct state changes with separately validated eligibility.
- Death/critical state is committed once and triggers the relevant world/character lifecycle event.

### 5.4 Crafting, repair, harvest and construction

**Owners by fact:** Crafting owns craft/repair work-order progress; Construction owns construction-site work-order progress; Agriculture owns crop/animal process state; Economy owns stock and material reservations; Building alone commits installed modules and final structural state.

- Validate inputs, tools, site, labor, time and output destination before starting.
- Reserve inputs under a stable work-order ID.
- Consume or release reservations at the declared commit point.
- Commit output to one inventory/storage destination once.
- If interrupted, restore the exact work-order state; never duplicate output after reload.

### 5.5 Trade, transport and cargo

**Owner:** Economy owns stock transactions; Logistics owns journey/custody transition.

- Trade quotes do not mutate stock.
- Accepted exchange creates a transaction with explicit source/destination custody.
- Cargo in transit is not also counted at origin or destination.
- Local vehicle travel and abstract regional travel are mutually exclusive representations for the same operation.
- Failed delivery is recorded as returned, still in transit, or lost; never silently duplicated.

### 5.6 Quest and event rewards

**Owner:** Narrative owns objective completion; Inventory/Economy owns reward stock.

- Quest completion emits a unique reward transaction request.
- Reward is granted once only after inventory/economy validation.
- Repeated quest event delivery cannot duplicate the reward.
- Knowledge rewards update the relevant character/community knowledge owner, not a physical item stack unless the reward is an actual document/object.

## 6. Persistence contract by phase

### 6.1 MVP 0.1 — controlling boundary

The MVP save payload remains exactly bounded by TECHNICAL_ARCHITECTURE.md:
- Player transform and relevant runtime state;
- Health, Hunger and Thirst;
- Inventory stacks;
- session/game time;
- changed MVP interactables (doors, containers, Safehouse state);
- active MVP zombie state required to restore the encounter.

The approved envelope remains:
- format_version;
- game_build;
- world_id;
- world_content_version;
- save_sequence;
- created_at;
- payload_json;
- payload_sha256.

The approved restore order remains:
1. validate the complete snapshot before mutation;
2. instantiate the authored neighborhood;
3. restore world/interactable state by stable ID;
4. restore Player state and inventory;
5. restore active Zombie state;
6. restore session time and enable gameplay;
7. refresh UI from authoritative state.

This matrix does not add fields, alter ordering, or authorize new MVP domains.

### 6.2 Full-game candidate domains

Future candidate state domains:
- world/district/building/chunk state;
- player progression, knowledge, traits and customization;
- survivor skills, relationships, memory and lifecycle;
- faction/community leadership and assignments;
- economy stock, reservations, provenance and transfers;
- work orders, construction modules, crop/animal processes;
- vehicle condition, fuel, cargo and journey state;
- weather, regional simulation, quests, rumors and dynamic events.

Each domain must publish a versioned capture/validate/restore contract before implementation.

## 7. Restore dependency graph

A future full-game restore should be dependency-driven rather than a blind serialization order.

Proposed high-level sequence:
1. validate envelope, world identity, build/content compatibility and checksums;
2. load immutable content definitions and verify required IDs/versions;
3. create world identity, authored anchors and district/building skeletons;
4. restore static-world deltas and access/navigation state;
5. restore authoritative time/environment baseline;
6. restore character/player identities and durable conditions;
7. restore inventory/economy stock and custody ledger;
8. restore community, work orders, agriculture and vehicle logistics;
9. restore active local actors and bounded AI state;
10. restore narrative/knowledge/event state and validate references;
11. rebuild derived navigation, UI projections and audio/visual presentation;
12. enable simulation only after all required domains pass validation.

This is a proposed full-game ordering. It must be refined with actual implementation dependencies and must not replace the approved MVP restore order.

## 8. Content identity and version compatibility

### 8.1 Required version dimensions

Keep separate:
- save envelope/schema version;
- game build version;
- world content version;
- item catalog revision and item definition version;
- building/interior definition version;
- recipe/work-order definition version;
- world generator version, if/when generation is implemented;
- domain-specific record schema versions.

One version number must not be overloaded to represent all content and persistence compatibility.

### 8.2 Stable identity register and validation rules

The current proposed catalogs define these namespaces. This register consolidates them; it does not promote Proposed content to Canon.

| Domain | Stable identity form | Owning reference / rule |
|---|---|---|
| Items | `item.<category>.<name>` | ITEM_RESOURCE_CONTENT_CATALOG.md; lowercase ASCII dotted IDs; unique and never reused for a different item |
| Recipes | `recipe.<category>.<name>` | CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md; versioned recipe IDs reference item IDs |
| Recipe compatibility groups | `food_group.fresh_ingredient`, `food_group.staple` | ITEM_RESOURCE_CONTENT_CATALOG.md; typed input profiles only, never physical item stacks or persistent stock IDs |
| Player competencies | `skill.fieldcraft`, `skill.medical_care`, `skill.melee`, `skill.firearms`, `skill.repair_fabrication`, `skill.food_production` | PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md; display names/localization do not alter identity |
| Named proposed cast | `CHR_NPC_001`–`CHR_NPC_005` | CHARACTER_BIBLE.md; display names are not persistent keys; generated survivors use persistent world-scoped runtime IDs |
| Generated survivors | `survivor.inst.<world_id>.<stable_spawn_key>` | Community/World Identity; stable across reloads and fidelity transitions; never derive identity from display name or array order |
| Community records | `community.inst.<world_id>.<stable_key>`, `agreement.inst.<world_id>.<stable_key>`, `faction_relation.inst.<world_id>.<source_faction_id>.<target_faction_id>`, `claim.inst.<world_id>.<stable_key>`, `service.inst.<world_id>.<stable_key>`, `leadership.inst.<world_id>.<stable_key>` | FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md; Community/Faction owns institutional and faction-to-faction records, not individual character beliefs |
| Personal relationships | `relationship.inst.<world_id>.<source_character_id>.<target_character_id>` | Character/Social; directed personal relationship state is separate from faction relations and institutional agreements |
| Faction/community | `FAC_COMM_001`, `FAC_LOG_002`, `FAC_MED_003`, `FAC_WORK_004`, `FAC_SEC_005`, `FAC_FIELD_006` | FACTION_DOSSIERS.md; relation/event/rumor/leader/asset records use their declared FAC_* record families |
| Main quests | `MQ-##` | MAIN_QUEST_CATALOG.md; card ID is stable across scenario substitutions |
| Side quests | `SQ-###` | SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md; card ID is stable across scenario substitutions |
| Dynamic event families | `DE-###` | SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md; event instance ID is separate from family ID and causal source ID |
| District definitions | `district.def.old_centre`, `district.def.north_homes`, `district.def.market_ward`, `district.def.riverside_works`, `district.def.south_edge` | WORLD_DISTRICT_BIBLE.md; district names are display labels, not identifiers |
| Routes | `route.def.<stable_route_key>`, `route.inst.<world_id>.<stable_placement_key>` | WORLD_DISTRICT_BIBLE.md; route instance version and causal blocker are separate from district labels |
| Rooms, portals, doors and fixtures | stable local keys qualified by building definition/version and building instance | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md and BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md; runtime node names are never persistent identity |
| Searchable containers | `container.def.<archetype>`, `container.inst.<world_id>.<stable_placement_key>` | ITEM_RESOURCE_CONTENT_CATALOG.md / Loot owner; container is not an item; its contents are physical item stacks with independent custody IDs |
| Buildings | `building.def.<archetype>`, `building.inst.<world_id>.<stable_placement_key>` | BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md; rooms/doors/portals are scoped to a stable building instance |
| Landmarks / POIs | `landmark.def.<archetype>`, `landmark.inst.<world_id>.<stable_placement_key>`; `poi.def.<type>.<archetype>`, `poi.inst.<world_id>.<stable_placement_key>` | Building/landmark catalog and WORLD_DISTRICT_BIBLE.md; instances are deterministic for a given world/content version |
| Crops / animal groups | `crop.potato`, `crop.cabbage`, `crop.carrot`, `crop.dry_bean`; `animal.group.poultry`, `animal.group.goats` | AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md; physical outputs use shared item IDs |
| Vehicles | `vehicle.compact_passenger`, `vehicle.light_utility_van`, `vehicle.heavy_service` | VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md; instance IDs are world-scoped and separate from archetype IDs |
| Knowledge definitions | `knowledge.<domain>.<topic>` | PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md; reusable immutable definition/version, not an acquisition or belief |
| Personal knowledge acquisition | `know.<character_id>.<domain>.<sequence>` | CHARACTER_BIBLE.md; each record references `knowledge_definition_id`, source/provenance, confidence, freshness and share policy |
| Personal beliefs | `belief.<character_id>.<domain>.<sequence>` | Character/Social; belief is not objective truth and may reference a `TR-###` without changing it |
| Institutional knowledge / claims | `know.org.<faction_id>.<domain>.<sequence>`, `claim.org.<faction_id>.<domain>.<sequence>` | FACTION_DOSSIERS.md; knowledge records reference definitions; claims never write Truth Ledger status |

**Cross-reference validation requirements**
- Validate all literal references against the authoritative catalog before content freeze; a mention in prose is not a definition.
- Reject duplicate IDs within a namespace and reject an ID reused for a different logical entity.
- Definition ID/version and runtime instance ID must remain separate.
- Localization, display-name edits and asset replacement do not change stable IDs.
- Scenario substitution changes actor/location references and availability records, not the underlying quest/event family ID.
- Unknown required IDs fail closed. Optional retired content may be skipped only under an explicit owner-defined fallback.
- A future validator should emit missing reference, duplicate definition, stale version, illegal namespace and dangling instance errors with file/line provenance.

The namespace forms above are specified at the design-contract level. A static reference audit has been run across all 44 Markdown files in this repository, covering 22 ID families and reporting zero unresolved literal references at the time of the audit. This verifies document-level spelling/namespace coverage only; per-world instance resolution, runtime content loading and save compatibility still require production validation. No migration or save schema change is authorized.

### 8.3 Missing or retired content

- Unknown required IDs fail closed with a useful diagnostic.
- Optional retired content may be skipped only if the owning domain explicitly defines a safe fallback.
- Never substitute a different item, building, skill or quest because its display name looks similar.
- Preserve historical identity for every supported save version.
- Any migration must be explicit, deterministic, recoverable, and separately approved/tested under the persistence design.

## 9. Single-writer registry template

Every new system must submit a row with:
- domain/system and stable owner name;
- exact persistent field/record names;
- one sole writer;
- ID namespace and scope;
- content ID/version references;
- allowed state transitions;
- transaction IDs and commit boundaries;
- authoritative clock basis;
- capture and validation methods;
- restore dependencies;
- compatibility behavior;
- derived state to rebuild;
- unit, integration, failure and regression evidence.

No system is production-ready for persistence until this contract is complete.

## 10. QA and consistency checks

### 10.1 Static document checks

- every persistent field appears under one authoritative owner;
- no field is independently writable by multiple systems;
- every stable reference resolves to a defined ID namespace;
- content version and save schema version are not conflated;
- MVP fields match the approved architecture exactly;
- no Proposed system is marked Approved by repetition or cross-reference.

### 10.2 Transaction and runtime checks

- pickup/use/transfer/reward replay cannot duplicate stock or effects;
- interrupted transactions recover to a valid state;
- stock is counted in exactly one custody location;
- crop harvest and production output commit once;
- vehicle delivery cannot duplicate cargo;
- UI/animation/audio cannot mutate authoritative gameplay state;
- restore rejects missing required definitions before mutating live state;
- save/load does not advance time or replay completed events;
- unknown versions fail safely;
- corrupt newest generation falls back according to the approved save protocol.

### 10.3 Performance checks

- snapshot capture and validation are profiled on the actual target machine;
- no per-frame serialization or full-catalog validation occurs in gameplay hot paths;
- derived navigation and presentation are rebuilt only when needed;
- save size and restore time are measured with representative late-game state before setting budgets.

No numeric full-game save-time, payload-size, actor-count or performance target is approved here.

## 11. MVP 0.1 protection

The following remain excluded unless already explicitly listed in MVP.md:
- full character skill/progression state;
- factions, communities, survivor relationship memory and succession;
- full economy, trade and market stock;
- crafting/construction work orders;
- agriculture and animal husbandry;
- vehicle, cargo and regional journey state;
- weather/season simulation beyond any already approved MVP presentation;
- city streaming, chunks, distant simulation and procedural generation;
- full infection/treatment state machine;
- full quest, rumor and dynamic event state.

The existence of a persistence contract for these domains does not authorize their implementation in MVP.

## 12. Open work and handoff

Before implementation of any full-game domain:
1. validate the lowercase dotted item ID grammar across every candidate entry and reference;
2. align building definition/instance/room/door ID scopes;
3. review every specialist system's persistent fields against the owner matrix;
4. define exact transaction IDs and idempotency scope;
5. define one clock basis for each scheduled process;
6. build a cross-reference validator for content IDs and schema versions;
7. define migration support only for an actual shipped compatibility need;
8. add failure-injection tests for each transaction and restore dependency;
9. benchmark representative save/restore data on the target hardware;
10. update the register with evidence, not inferred completion.

**Final status:** Proposed integration matrix. It identifies ownership and compatibility requirements but does not change the approved MVP save architecture, authorize migrations, or approve full-game system implementation.
