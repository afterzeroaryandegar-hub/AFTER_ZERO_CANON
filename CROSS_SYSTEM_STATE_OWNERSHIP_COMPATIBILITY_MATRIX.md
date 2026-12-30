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
- select final item/building/skill ID syntax where source documents conflict;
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
| Session and world time | Session/Time | world time, session time, approved time-scale state | Survival, weather, AI, jobs, narrative, UI | one clock identity; no duplicate subsystem timers |
| World identity | World Identity | world ID, seed, generator/content versions | World, district, placement, persistence | world ID stable; seed and generator compatibility explicit |
| District and macro world | World/District | authored district state and approved aggregate deltas | Regional simulation, navigation, economy, narrative | district IDs stable; aggregates are not local stock |
| Building and interiors | Building/World | building instance IDs, authored shelter/bed-slot capacity definitions, door/interactable deltas, supported destruction state | Navigation, AI, audio, loot, narrative, Community, UI | definition/version separate from instance; room/door/bed-slot IDs scoped; capacity is not a carried bed item or furniture simulation |
| Navigation and routes | Navigation/World | durable route discoveries/changes where required | Player, zombie, survivor, vehicle, logistics | derived navmesh rebuilt/validated; persistent blockers have stable IDs |
| Player identity and transform | Player/Character | identity/customization, transform, player-owned state | Camera, UI, interaction, narrative | player ID stable; appearance is not skill |
| Health and survival | Survival/Health | health, hunger, thirst, injury/illness/infection case state | UI, AI reaction, animation, audio, narrative, Treatment Coordinator | underlying condition/case truth has one writer; effects use stable event IDs |
| Treatment jobs | Treatment Coordinator | treatment job identity, schedule/progress, facility/staff reservations, completion status | Survival/Health, Community/Medical, UI | owns job lifecycle only; revalidates target case and commits outcome once; does not own medical condition truth |
| Inventory | Inventory | player-carried item/stack instances and individually tracked cargo quantity, condition and custody while carried or in transit | Survival, Combat, Crafting, Economy/Storage, UI, Trade | item definition ID/version plus stack identity; site/settlement stock is owned by Economy/Storage; one authoritative custody location |
| Item definitions | Content Catalog | immutable definition metadata in content build; no runtime stock | Inventory, loot, crafting, UI, economy | static definitions referenced by ID/version; catalog digest |
| Economy and storage | Economy/Storage | site-stock accounting, storage locations, reservations, transfers, spoilage scheduling, transaction ledger | Crafting, agriculture, Inventory, trade, community, vehicle logistics | references Inventory-owned item/stack state; no duplicate item condition or stock; custody has one current location |
| Combat and damage | Combat resolves hits; Health owns durable health/injury | durable damage outcomes and target state | Player, Zombie, Health, Animation, Audio | hit event unique; animation cannot independently apply damage |
| Zombie AI | Zombie/AI | active encounter state and bounded memory where needed | Navigation, World, Audio stimuli, Combat, UI | stable actor ID; no persistent audio voice state |
| Audio and stimulus | Audio presentation / stimulus producer | usually no playback voices; durable gameplay stimulus only if required | Zombie perception, accessibility UI | audible mix is not AI input; stimulus ID emitted once |
| Environment and weather | Environment | weather state and implemented local environmental deltas | Survival, AI, Agriculture, Audio, Art | one weather/time source; exposure is owned by Survival |
| Character skills and knowledge | Character/Progression | skill state, learned knowledge, traits, training progress | Community, Crafting, Combat, Medical, UI | personal skill separate from collective knowledge and temporary condition |
| Survivor relationships/memory/lifecycle | Character/Social | relationships, individual memory, and current roster availability/absence status | Narrative, Community, UI, Survival/Health | identity and roster status have one owner; terminal death outcome is validated by Survival/Health and referenced, not independently re-decided; rumor/knowledge provenance distinct |
| Community and factions | Community/Faction | membership, leadership, policy, sleeping-slot assignments, guest-host/support responsibility, travel-supply responsibility and shared obligations | Economy, Character, Building/World, Narrative, Regional simulation | Community owns assignment/obligation records; Building/World owns authored slot capacity; Economy owns physical stock and support ledgers; no duplicate needs or inventory |
| Crafting and work orders | Crafting/Production | recipe/version reference, work order, progress, reservations | Inventory/Economy, Character, Time, UI | inputs reserved/consumed atomically; output committed once |
| Construction | Construction/Building | site/module identity, placement, work state, structural deltas | Inventory/Economy, Navigation, Building, UI | no duplicate module after restore; materials not copied into second stock |
| Agriculture and husbandry | Agriculture | crop/animal process state, work assignment, growth basis | Environment, Time, Character, Economy, UI | harvest output enters Economy once; no duplicate food inventory |
| Vehicles and logistics | Vehicle/Logistics | vehicle condition/fuel, journey, cargo custody, in-transit state | World, Navigation, Audio, Economy, Zombie AI | cargo exists in one custody state; local and abstract travel cannot both complete |
| Narrative and quests | Narrative | quest/event state, discovered facts, character knowledge links, rumor provenance | UI, Character, World, Faction | discovered knowledge is not global truth; rewards use idempotent transactions |
| User preferences | Preferences | language, input, audio, accessibility, display options | UI/Input/Audio | separate from gameplay save and world progression |

Owner labels are proposed integration assignments unless already explicit in approved MVP architecture or a controlling system contract.

### 4.1 Community membership, obligations and knowledge boundaries — PROPOSED

- Community/Faction owns one primary full-membership state per character, membership acceptance/transfer, governance authority, role assignment and shared obligations.
- Character/Social owns personal relationships, private memories, individual beliefs and personal knowledge acquisition. Community/Faction may own collective beliefs, policy records and institutional knowledge, but may not overwrite an individual's private state.
- A character may have only one primary full-community membership at a time. Service, work, trade, guest and personal ties to other communities are separate relationship/role records and do not create duplicate population, bed, food or water demand.
- Guest hosting has one host community, one existing sleeping slot and that same host as the single support-responsibility owner; the guest is counted in the host's demand but not as a full member. Recruitment, guest conversion/departure, membership transfer and player-community admission commit membership, bed assignment and supplier-ledger changes as one logical transition.
- Travel does not automatically transfer supply responsibility. The previous supplier remains authoritative until a receiving supplier accepts an atomic handoff; an interrupted/failed handoff preserves the previous owner. The same person cannot be charged to two suppliers or to none during a committed state.
- A player-created community is a later community identity with no implicit population, bed, stock, reserve, building or service allocation. Community owns its membership and obligations; Economy/Storage recognizes only physical stock transferred into its custody through a valid transaction. Source and destination ledgers update once.
- Community/Faction owns community reserve policy and allocation priorities; Economy/Storage owns physical stock, reservations, custody and transaction execution. A policy or promise is not stock and cannot bypass an Economy transaction.
- Institutional continuity is represented by records, procedures, shared knowledge, facilities and obligations. A successor retains their own personal skill and memory state; no automatic transfer of private memories or personal proficiency is permitted.
- Relationship visibility is a presentation of evidence available to the player, not a read path into hidden faction beliefs or exact internal scores.

These are Proposed full-game ownership refinements and do not alter the approved MVP persistence boundary.

## 5. Cross-system transaction contracts

### 5.1 Item pickup

**Owner:** Inventory commits physical item/stack quantity and custody; Economy/Storage validates site-stock availability and records the site-level reservation/transaction ledger. Both participate in one atomic logical transfer, with no duplicate stock record.

1. World container validates access and available stock.
2. Inventory validates item ID/version, stack compatibility, capacity, and destination.
3. A stable pickup transaction ID is reserved.
4. Inventory transfers the physical item/stack quantity and custody from the source container to the player exactly once.
5. Economy/Storage updates the source site's stock projection and transaction ledger from the committed Inventory result; it does not maintain a second physical quantity.
6. UI updates only after confirmation.

Invariant: after success, the item exists in player custody exactly once; after failure, source stock remains available or a recorded recovery state explains it.

### 5.2 Consumption

**Owner:** Inventory transaction plus Survival effect resolution.

For the Proposed special-medicine guarantee, the selected primary source and reserved fallback represent one logical access entitlement, not two independent guaranteed doses. The fallback may activate only if the primary becomes permanently inaccessible before a fair access opportunity. Activation, transfer and consumption must use stable transaction IDs and remain idempotent across save/load.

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

**Owner:** Crafting/Production owns work orders; Inventory owns physical item/stack quantity and condition; Economy/Storage owns site-stock accounting, reservations and transaction ledger; Construction owns placed modules; Agriculture owns crop/animal process state.

- Validate inputs, tools, site, labor, time and output destination before starting.
- Reserve inputs under a stable work-order ID.
- Consume or release reservations at the declared commit point.
- Commit output to one inventory/storage destination once.
- If interrupted, restore the exact work-order state; never duplicate output after reload.

### 5.5 Trade, transport and cargo

**Owner:** Inventory owns physical cargo item/stack quantity and current custody; Economy/Storage owns trade and site-stock transaction records; Logistics owns journey and in-transit transition records. One atomic contract coordinates all three without duplicate physical stock.

- Trade quotes do not mutate stock.
- Accepted exchange creates a transaction with explicit source/destination custody.
- Cargo in transit is not also counted at origin or destination.
- Local vehicle travel and abstract regional travel are mutually exclusive representations for the same operation.
- Failed delivery is recorded as returned, still in transit, or lost; never silently duplicated.

### 5.6 Quest and event rewards

**Ownership:** Narrative is the sole authority for quest objective completion, resolution state and reward entitlement. The physical destination system is the sole authority for reward quantity and custody: Inventory for player-carried items; Economy/Storage for shared/site stock. Economy/Storage also owns the source, reservation and transfer ledger when a reward is drawn from site stock. A quest or event record is not a second item ledger.

- A resolved quest outcome may emit a reward request only after its prerequisites and outcome are validated. The request carries a stable unique transaction key tied to the quest/event instance, content version, outcome and reward entry; retries return the committed result.
- A reward must identify a real source lot/stock, a valid production/recovery output claim, or an explicitly authored non-physical knowledge/access effect. Narrative cannot conjure physical goods or bypass the Economy/Storage source and destination checks.
- Destination ownership is determined before commit. Player custody is created/updated by Inventory; shared-store quantity is created/updated by Economy/Storage. Source debit, reservation release and destination credit commit once as one logical transaction. A failed/interrupted commit leaves the prior committed state or a recoverable transaction state; it cannot grant a partial duplicate.
- Repeated quest/event delivery, save retry, load recovery or re-entry cannot reapply a committed reward or consequence. Narrative stores the applied transaction/effect reference and outcome, not a duplicate physical quantity.
- Knowledge, relationship, reputation evidence, access and world-state consequences are committed by their respective owning systems using stable effect IDs. Narrative records the cause/provenance and resulting references; it does not become the owner of those domain states.
- Knowledge rewards update the relevant character/community knowledge owner, not a physical item stack unless the reward is an actual document/object.

### 5.8 Character lifecycle and community support transitions — PROPOSED

- Survival/Health is the sole authority for durable health, critical condition and the validated terminal death outcome. It emits one stable lifecycle event when death is committed; Character/Social does not independently infer or re-decide medical death.
- Character/Social owns the character's identity-linked roster availability record (present, travelling, absent, missing, deceased) and its evidence/provenance. The deceased state references the validated Survival/Health outcome; it is not a second medical-state writer. Unknown whereabouts remain missing/unknown, not dead.
- Community/Faction owns primary membership, guest-host status, sleeping-slot assignment, travel-supply responsibility and the transition record that accepts/rejects admission, hosting, transfer or departure. Each transition has a stable ID and commits once.
- Building/World owns the authored capacity and stable identity of available sleeping slots. Community owns which character is assigned to one valid slot. No separate furniture/bed-item simulation is implied.
- Economy/Storage owns physical stock, reservations and the support-demand ledger. It validates the stock/reserve consequences and updates support accounting from the committed Community transition; it does not own membership or sleeping assignments.
- Death closes the active membership/support obligation and releases the assignment exactly once after the validated death event. Travel or temporary absence does not close membership or transfer supply responsibility without an accepted handoff. Departure, guest expiry/conversion and community dissolution use explicit transition outcomes; failed transitions preserve the prior committed state.
- A save snapshot must occur before or after the complete logical transition, never between the Community assignment update and Economy support-ledger settlement. Replay uses the stable transition ID and cannot duplicate or erase population, bed, stock or support demand.

This is a Proposed cross-domain contract. It does not add bed furniture, change the initial 28-slot planning envelope, alter MVP scope or authorize a persistence schema change.

### 5.7 Service exchange and community work agreements — PROPOSED

**Owner:** Economy/Storage owns the accepted exchange agreement, reciprocal obligations and any resource reservation; the relevant service domain owns fulfillment/work-order state; Character owns the responsible person's capability, availability and condition; Time owns deadlines and elapsed duration.

- A service offer is not a physical item and cannot be fulfilled by stock transfer alone.
- Before acceptance, validate a named responsible person/team, capability, availability, location, required tools/materials, time window, scope and completion condition.
- Reserve only the physical inputs that the agreement explicitly commits. Do not reserve a person's time as an inventory quantity; the service work order owns the schedule/assignment.
- Fulfillment is committed by the owning service domain and acknowledged by the agreement ledger exactly once.
- Partial completion, interruption, refusal, incapacity, delay and breach must have explicit states and agreed consequences.
- A community cannot promise a service beyond its current capability or create an output solely because an agreement exists.
- Replayed events and save/load recovery must not duplicate completed service, consume inputs twice or clear an outstanding obligation without a recorded resolution.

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

### 8.2 Remaining integration checks before implementation

- ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md and ITEM_RESOURCE_CONTENT_CATALOG.md align on lowercase ASCII dotted item IDs. A static review of the current active set confirms 50 unique item IDs with no malformed active IDs; all 50 have matching weight/stack rows, and the reviewed Economy, Agriculture and Crafting references resolve to the active roster. A build-time validator must still reject future malformed or duplicate IDs before content is locked.
- BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md and BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md are reconciled at the documentation level by CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md: global definitions, world-scoped instances, and building-local floor/room/portal/fixture keys have separate scopes. The contract remains Proposed; runtime ID assignment and compatibility tests are still required.
- Character progression and community simulation must distinguish personal skills from collective knowledge and role assignments.
- Narrative facts, character knowledge, beliefs and rumors must remain separate.
- Vehicle cargo, economy stock and regional transit must share one custody state model.
- Agriculture harvests, food processing and storage must share one item/stock transaction boundary.
- Weather/time and survival exposure must not create parallel clocks or duplicate modifiers.

The active city roster is exactly 18 building archetypes under WORLD_DISTRICT_BIBLE.md §7.4; legacy candidates and room/visual variants are not active archetypes. The building catalog's §18 crosswalk resolves its retained briefs and legacy candidates to that finite roster. The new identity contract resolves the documentation-level local-key/version model; a validator and runtime save/load tests are still required.

These are design integration issues, not Product Owner decisions unless they alter approved product rules. A delegated technical/content owner may propose a resolution; product-level changes remain with the Product Owner.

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
1. implement a read-only validator for the proposed identity contract and assign/validate the exact stable IDs for MVP doors, containers and Safehouse state;
2. review every specialist system's persistent fields against the owner matrix;
3. define exact transaction IDs and idempotency scope;
4. define one clock basis for each scheduled process;
5. build a cross-reference validator for content IDs and schema versions;
6. define migration support only for an actual shipped compatibility need;
7. add failure-injection tests for each transaction and restore dependency;
8. benchmark representative save/restore data on the target hardware;
9. update the register with evidence, not inferred completion.

The documentation-level item/building identity and cross-reference pass is complete for the current proposed rosters: 50 active item IDs / 50 weight-stack rows and 18 active building archetypes. Automated validation and runtime compatibility remain production gates.

**Final status:** Proposed integration matrix. It identifies ownership and compatibility requirements but does not change the approved MVP save architecture, authorize migrations, or approve full-game system implementation.
