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
| Building and interiors | Building/World | building instance IDs, authored shelter/bed-slot capacity definitions, door/fixture/interactable state and persistent building damage/destruction deltas | Navigation, AI, audio, loot, narrative, Community, UI | definition/version separate from instance; room/door/bed-slot IDs scoped; capacity is not a carried bed item or furniture simulation |
| Navigation and routes | Navigation/World | durable route discoveries/changes where required | Player, zombie, survivor, vehicle, logistics | derived navmesh rebuilt/validated; persistent blockers have stable IDs |
| Player control and actor transform | Player/Character | player-control identity, controlled-character reference, player-actor transform and player-specific control state | Camera, UI, interaction, narrative | control identity is distinct from the persistent `character_id`; the controlled-character reference resolves to one Character/Social person; appearance is not skill |
| Health and survival | Survival/Health | health, hunger, thirst, injury/illness/infection case state | UI, AI reaction, animation, audio, narrative, Treatment Coordinator | underlying condition/case truth has one writer; effects use stable event IDs |
| Treatment jobs | Treatment Coordinator | treatment job identity, schedule/progress, facility/staff reservations, completion status | Survival/Health, Community/Medical, UI | owns job lifecycle only; revalidates target case and commits outcome once; does not own medical condition truth |
| Inventory | Inventory | player-carried item/stack quantity, custody and non-food item durability/condition; food freshness is referenced from the Economy-owned batch record | Survival, Combat, Crafting, Economy/Storage, UI, Trade | item definition ID/version plus stack identity; site/settlement stock is Economy/Storage-owned; carried custody is Inventory-owned; no second freshness timer or duplicate food batch |
| Item definitions | Content Catalog | immutable definition metadata in content build; no runtime stock | Inventory, loot, crafting, UI, economy | static definitions referenced by ID/version; catalog digest |
| Economy and storage | Economy/Storage | site-stock accounting, storage locations, reservations, transfers, food-freshness batch records and elapsed exposure accumulators, spoilage scheduling, transaction ledger | Crafting, agriculture, Inventory, trade, community, vehicle logistics | owns the authoritative food-freshness state for each batch regardless of custody; Inventory owns carried quantity/custody and references that batch state; no duplicate physical stock or freshness clock |
| Combat and damage | Combat owns attack/hit resolution and causal combat-event identity only; Inventory owns weapon condition/ammunition; Survival/Health owns player injury/health/infection; Zombie/AI owns persistent zombie damage/capability state; World/Building owns environmental structural damage | no duplicate durable weapon, player-health, zombie-capability or building-integrity ledger in Combat | Player, Zombie/AI, Inventory, Survival/Health, World/Building, Animation, Audio | hit/damage event unique; each consequence is committed by its domain owner exactly once; animation/audio cannot independently apply damage or mutate condition |
| Zombie AI | Zombie/AI | active encounter state and bounded memory where needed | Navigation, World, Audio stimuli, Combat, UI | stable actor ID; no persistent audio voice state |
| Audio and stimulus | Audio presentation / stimulus producer | usually no playback voices; durable gameplay stimulus only if required | Zombie perception, accessibility UI | audible mix is not AI input; stimulus ID emitted once |
| Environment and weather | Environment | weather state and implemented local environmental deltas | Survival, AI, Agriculture, Audio, Art | one weather/time source; exposure is owned by Survival |
| Character skills and learned knowledge | Character/Progression | personal skill/proficiency state, character-held procedural KnowledgeState and acquisition-event deduplication, instructor/learner eligibility, training progress and recipient-specific acquisition outcomes/events | Community, Crafting, Combat, Medical, UI | owns individual learned competence and teaching outcomes; does not own task assignment, episodic memory, subjective belief, faction reports or institutional source-record custody; procedural knowledge is distinct from factual reports/beliefs |
| Character identity, relationships and lifecycle | Character/Social | stable `character_id`, authored identity/attributes and appearance state where persistent, relationships, episodic/private memories, subjective beliefs and current roster availability/absence status | Narrative, Community, Character/Progression, UI, Survival/Health | owns personal social memory and belief state; does not write learned procedural competence; report provenance remains traceable; terminal death outcome is validated by Survival/Health and referenced, not independently re-decided |
| Community and factions | Community/Faction | membership, leadership, policy, delegated task/teaching assignments, sleeping-slot assignments, guest-host/support responsibility, travel-supply responsibility and shared obligations | Economy, Character, Building/World, Narrative, Regional simulation | owns task assignment and delegation status only; Character/Progression owns learning eligibility/progress/outcomes; Building/World owns authored slot capacity; Economy owns physical stock and support ledgers; no duplicate needs or inventory |
| Crafting and work orders | Crafting/Production | recipe/version reference, work order, progress, reservations | Inventory, Economy/Storage, Character/Progression, Character/Social, Survival/Health, Community/Faction, Time, UI | inputs reserved/consumed atomically; output destination owner is explicit and committed once |
| Construction | Construction/Building | construction-project and placed-module identity, placement and work state; structural changes to authored buildings are committed through Building/World | Inventory, Economy/Storage, Navigation, Building, UI | no duplicate module after restore; materials not copied into second stock; no parallel building-structure ledger |
| Agriculture and husbandry | Agriculture | crop/animal process state, work assignment, growth basis | Environment, Time, Character, Economy, UI | harvest output enters Economy once; no duplicate food inventory |
| Vehicles and logistics | Vehicle/Logistics | vehicle condition/fuel, journey, cargo custody, in-transit state | World, Navigation, Audio, Economy, Zombie AI | cargo exists in one custody state; local and abstract travel cannot both complete |
| Narrative and quests | Narrative | quest/event state, discovered facts, character knowledge links, rumor provenance | UI, Character, World, Faction | discovered knowledge is not global truth; rewards use idempotent transactions |
| User preferences | Preferences | language, input, audio, accessibility, display options | UI/Input/Audio | separate from gameplay save and world progression |

Owner labels are proposed integration assignments unless already explicit in approved MVP architecture or a controlling system contract.

### 4.1 Community membership, obligations and knowledge boundaries — PROPOSED

- Community/Faction owns one primary full-membership state per character, membership acceptance/transfer, governance authority, role assignment and shared obligations.
- Character/Progression owns personal learned skill/proficiency and character-held procedural knowledge, including recipient-specific acquisition events. Character/Social owns personal relationships, episodic/private memories and subjective beliefs, but does not write procedural competence. Community/Faction owns institutional record custody, access policy, collective policy and faction-level reports/beliefs; it may not overwrite an individual's private state or grant every member the same knowledge. Narrative/World owns authoritative world facts and quest truth.
- A character may have only one primary full-community membership at a time. Service, work, trade, guest and personal ties to other communities are separate relationship/role records and do not create duplicate population, bed, food or water demand.
- Guest hosting has one host community, one existing sleeping slot and that same host as the single support-responsibility owner; the guest is counted in the host's demand but not as a full member. Recruitment, guest conversion/departure, membership transfer and player-community admission commit membership, bed assignment and supplier-ledger changes as one logical transition.
- Travel does not automatically transfer supply responsibility. The previous supplier remains authoritative until a receiving supplier accepts an atomic handoff; an interrupted/failed handoff preserves the previous owner. The same person cannot be charged to two suppliers or to none during a committed state.
- A player-created community is a later community identity with no implicit population, bed, stock, reserve, building or service allocation. Community owns its membership and obligations; Economy/Storage recognizes only physical stock transferred into its custody through a valid transaction. Source and destination ledgers update once.
- Community/Faction owns community reserve policy and allocation priorities; Economy/Storage owns physical stock, reservations, custody and transaction execution. A policy or promise is not stock and cannot bypass an Economy transaction.
- Institutional continuity is represented by Community/Faction-owned source records and facilities, plus the separate Character/Progression KnowledgeState records of each person who actually learned a procedure. A successor retains only their own personal skill, learned knowledge and memory state; no automatic transfer of another person's private memories, beliefs or personal proficiency is permitted.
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
- Reserve inputs under a stable `work_order_id`; the work order references the exact `recipe_id` and immutable `definition_version`, separately from its record-schema version and catalog/manifest revision.
- Consume or release reservations at the declared commit point.
- A produced construction/crafting output is represented by a stable output-claim reference scoped to its owning work order/project and output entry or stage. The claim identifies the exact committed result and provenance; it is not a second quantity ledger.
- Commit output to exactly one destination owner: Inventory when output enters player/carried or in-transit custody, or Economy/Storage when output enters site stock. The output claim references that owner and transaction once. Replaying it returns the existing result and cannot create a second physical output.
- If interrupted, restore the exact work-order/project state and reconcile its claim and transaction references; never duplicate output after reload.

### 5.5 Trade, transport and cargo

**Owner:** Inventory owns physical cargo item/stack quantity and custody while player- or vehicle-carried/in transit; Economy/Storage owns site stock, reservations and source/destination transaction accounting; Logistics (within Regional Simulation) owns the persistent journey/shipment records, cargo-manifest references and custody-transition provenance. Vehicle owns the physical vehicle and derived load/capacity summary, not cargo quantity or shipment lifecycle. World/District owns route topology. One atomic contract coordinates these owners without duplicate physical stock.

- Trade quotes do not mutate stock.
- Accepted exchange creates a transaction with explicit source/destination custody.
- Cargo in transit is not also counted at origin or destination.
- Local vehicle travel and abstract regional travel are mutually exclusive representations for the same operation.
- Failed delivery is recorded as returned, still in transit, or lost; never silently duplicated.
- A manifest is a reference/provenance index, not an independent quantity ledger. Each line resolves to one authoritative Inventory stack/cargo record or Economy/Storage stock lot and exact quantity.
- A trade agreement owns negotiated terms and obligations; any displayed In Transit/Partially Delivered/Completed delivery status is derived from its linked Logistics shipment outcomes, not a second movement/custody state machine.
- A journey may carry multiple manifest lines subject to vehicle/carrier capacity; the vehicle's displayed load is derived from the same authoritative cargo records. Local driving and abstract regional travel cannot advance the same journey concurrently.
- A shipment has one active journey reference at a time; a journey may carry multiple shipment manifests. Multi-leg transshipment and relay-depot routing are outside the bounded baseline.
- Each manifest line's declared quantity must reconcile across reserved, in-transit, delivered, returned and lost portions. A partial delivery commits one stable transaction for the exact portion; remaining quantity stays in transit or receives a separate return/loss disposition.
- Cancellation is allowed only before source release. After dispatch, cargo must be delivered, returned or recorded lost through an explicit causal transaction; it cannot be erased by cancelling the agreement.

### 5.6 Quest and event rewards

**Ownership:** Narrative is the sole authority for quest objective completion, resolution state and reward entitlement. The physical destination system is the sole authority for reward quantity and custody: Inventory for player-carried items; Economy/Storage for shared/site stock. Economy/Storage also owns the source, reservation and transfer ledger when a reward is drawn from site stock. A quest or event record is not a second item ledger.

- A resolved quest outcome may emit a reward request only after its prerequisites and outcome are validated. The request carries a stable unique transaction key tied to the world, quest/event instance, exact quest/event definition ID and definition version, outcome ID, and stable reward-entry ID. Definition version is distinct from quest/event record-schema version and catalog/manifest revision. Retries return the committed result.
- A physical reward must identify exactly one real source lot/stock record or one valid, unconsumed production/recovery output claim, including its owning work-order/project reference and committed output transaction. A claim cannot be consumed by two reward transactions. Non-physical knowledge/access effects instead identify their owning domain and stable effect reference. Narrative cannot conjure physical goods or bypass the Economy/Storage source and destination checks.
- Destination ownership is determined before commit. Player custody is created/updated by Inventory; shared-store quantity is created/updated by Economy/Storage. Source debit, reservation release and destination credit commit once as one logical transaction. A failed/interrupted commit leaves the prior committed state or a recoverable transaction state; it cannot grant a partial duplicate.
- Repeated quest/event delivery, save retry, load recovery or re-entry cannot reapply a committed reward or consequence. Narrative stores the applied transaction/effect reference and outcome, not a duplicate physical quantity.
- Each applied consequence has a stable `effect_id`, an owning-domain reference, an outcome/source reference and an application status. The owner domain is authoritative for the effect result; Narrative's applied-effect record is a provenance/idempotency index, not a second copy of the domain state.
- References are classified by consequence dependency: **required** references are prerequisites for the selected outcome or its physical transaction (including exact reward entry, source claim/stock, destination and owning transaction) and must resolve before commit. **Optional** references enrich ancillary knowledge, dialogue, relationship, presentation or follow-up content and may be absent/retired only under an explicit deterministic skip/fallback policy.
- Once a physical reward transaction is committed, its committed result and physical custody/stock ledger remain authoritative even if an optional Narrative effect, dialogue, knowledge, relationship or follow-up reference later becomes unavailable. Such optional loss may suppress only that optional consequence; it must not revoke, duplicate, roll back or mark the committed physical reward invalid. Required source, destination, transaction and definition references remain integrity-critical.
- On restore, validate required references before applying a pending outcome; resolve optional references independently and record a bounded skipped/fallback result. Never block a previously committed physical reward from restoring solely because an optional narrative dependency is missing.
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

### 5.9 Common transaction envelope and recovery semantics — PROPOSED

This is a minimum cross-domain record envelope, not a universal event bus, database schema, or requirement that every domain persist every optional field. Domain-specific payloads remain owned and defined by the system that owns the operation. Field labels below are logical contract names; final serialization spelling and types require technical review before implementation.

| Logical field | Requirement | Meaning / rule |
|---|---|---|
| `transaction_id` | Required | Stable opaque identity for one logical operation. Retries, callbacks and restore replay reuse it; timestamps, array positions and node paths are not identity. |
| `transaction_kind` | Required | Bounded operation type resolved by the owning domain (for example pickup, consume, harvest, delivery, reward or membership handoff). |
| `contract_version` | Required | Version of this transaction record contract, separate from save schema, game build and content-definition versions. |
| `owner_domain` | Required | Domain that owns the durable operation result and its terminal state. Coordinating systems do not become duplicate writers. |
| `idempotency_scope` | Required | Declares the uniqueness scope in which the transaction ID is checked (at minimum the owning world and domain). A retry with the same identity returns the prior result. |
| `source_ref`, `destination_ref` | Conditional | Typed references to the authoritative source and destination where the operation moves or creates a resource. Omit only when the operation has no such endpoint. |
| `input_refs`, `output_refs` | Conditional | References to the exact inputs and committed outputs, not duplicate copies of their quantities or state. |
| `state` | Required | One of the bounded states below; only the owning domain may advance it. |
| `requested_world_time` | Required | Authoritative world-clock time at request/acceptance; not wall-clock time and not an identity key. |
| `committed_world_time` | Conditional | Authoritative world-clock time at successful commit; absent until commit. |
| `result_ref` | Conditional | Stable reference to the committed result or rejection record. |
| `recovery_policy` | Required | Names the owning domain's deterministic recovery action for an interrupted nonterminal operation. |
| `domain_payload` | Conditional | Domain-owned details required to validate and complete this operation. It must not duplicate another domain's authoritative mutable state. |

**Bounded state model:**
- `requested`: intent recorded; preconditions not yet accepted.
- `validated`: preconditions and source/destination reservations have been accepted, but no terminal effect is committed.
- `recovery_pending`: an interruption left a durable nonterminal record; restore must invoke its declared recovery policy before simulation resumes.
- `committed`: terminal success; replay returns the existing result and applies no effect again.
- `aborted`: terminal no-effect outcome with a reason; replay returns the same outcome.

Allowed transitions: `requested → validated → committed`; `requested → aborted`; `validated → committed`; `validated → aborted`; interruption may mark a nonterminal record `recovery_pending`, which must deterministically resolve to `committed` or `aborted` before dependent simulation continues. A committed or aborted record is immutable. No partial destination credit, source debit, survival effect or membership change may be treated as committed independently of its logical transaction.

**Cross-domain commit rule:** all participating owners validate their own state and acknowledge the same transaction identity. The authoritative owner records the terminal outcome and references to each domain's committed result. A retry must query that outcome before attempting any write. If the implementation cannot guarantee one logical commit boundary, it must define a recoverable prepare/commit protocol and failure tests before implementation; this document does not prescribe a distributed transaction framework.

**Reconciliation requirements:** source debit + destination credit, physical custody, resource reservations, and domain consequence references must reconcile to the same transaction ID. A physical quantity exists in exactly one custody location at a time. A failed or aborted transaction leaves the prior committed state intact; an interrupted transaction remains explicitly recoverable and must never be guessed successful. Transaction history may be compacted only after the owner can still prove idempotency for every supported replay window.

**MVP exclusion:** this proposed envelope does not alter the approved MVP save payload, synchronous save behavior, or restore order. It is a full-game design handoff only.


### 5.10 Shipment manifest-line and participant commit contract — PROPOSED

A shipment header is Logistics-owned and identifies world/shipment identity, record-schema version, one source, one destination, one carrier, an optional trade-agreement reference, and an optional active journey/route reference. Each manifest line has a stable key scoped to the shipment, exact item definition/version, positive declared quantity/unit, one exact source lot/stack reference, required condition/batch provenance, and references to reservation, release, delivery, return or loss transactions as they commit.

The manifest's declared quantity is an obligation/reference value, not physical stock. Delivered/returned/lost/remaining quantities are derived from committed Inventory and/or Economy/Storage participant transaction results, according to the exact source and destination custody; do not maintain duplicate mutable quantity counters. Multiple source lots require multiple lines. One shipment has one destination and one active carrier/journey at a time; multi-leg transshipment is outside the bounded baseline.

**Participant sequence:**
1. Logistics prepares the shipment and validates all required references/capacities; no stock changes.
2. Economy/Storage or Inventory reserves the exact source quantity under the shared transaction identity.
3. At dispatch, the source owner commits release/debit and Inventory commits in-transit custody; Logistics records In Transit only after all required participant results reconcile.
4. Each partial/full delivery, return or loss is a distinct idempotent transaction for an exact portion. Inventory commits carried/in-transit custody and quantity; Economy/Storage commits site-stock/reservation changes; Logistics records the resulting shipment portion/outcome only after the required participant results reconcile.
5. Before source release, cancellation aborts and releases reservations. After source release, cargo must receive an explicit delivery, return or causal loss disposition.

The owner of each participant writes only its own domain state. Logistics owns the operation lifecycle/result reference, not physical quantity. Recovery follows §5.9; terminal results are immutable and replay returns the stored result. Exact serialized fields remain implementation-neutral until technical review.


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
7. restore Economy/Storage site-stock records, reservations, transfer ledger and authoritative food-freshness batch records after the authoritative time baseline is available;
8. restore player identity and Inventory carried stacks/cargo custody, resolving each perishable-food reference to the already-restored Economy-owned batch record;
9. reconcile cross-domain custody and transaction records so each physical quantity has exactly one location and every carried food batch has exactly one freshness record;
10. restore survivors/communities and their ownership, membership, sleeping-slot and support-responsibility relations;
11. restore Treatment Coordinator jobs only after their target Health cases, authoritative time, facility/staff identities and required reservations have been restored and validated; resolve each job's completion/idempotency reference without reapplying a medical outcome;
12. restore work orders, agriculture and vehicle logistics against the validated stock/custody state;
13. restore active local actors and bounded AI state, then narrative/knowledge/event state and validate their references, including committed reward-transaction references;
14. rebuild derived navigation, UI projections and audio/visual presentation; enable simulation only after all required owners pass validation.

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
- quest/side-quest/dynamic-event definition version;
- world generator version, if/when generation is implemented;
- domain-specific record schema versions.

One version number must not be overloaded to represent all content and persistence compatibility.

### 8.2 Remaining integration checks before implementation

- ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md and ITEM_RESOURCE_CONTENT_CATALOG.md align on lowercase ASCII dotted item IDs. A static review of the current proposed active roster confirms 50 unique item IDs with no malformed roster IDs; all 50 have matching weight/stack rows, and the reviewed Economy, Agriculture and Crafting references resolve to this proposed roster. A build-time validator must still reject future malformed or duplicate IDs before content is locked.
- WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md §3.5 defers all persistent regional entity/record IDs to CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md and the owning domain's record contract. Descriptive family labels are not reserved prefixes or serialized IDs; regional records must not create a parallel namespace or infer IDs from display labels.
- BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md and BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md are reconciled at the documentation level by CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md: global definitions, world-scoped instances, and building-local floor/room/portal/fixture keys have separate scopes. The contract remains Proposed; runtime ID assignment and compatibility tests are still required.
- Character progression and community simulation must distinguish personal skills from collective knowledge and role assignments.
- Narrative facts, character knowledge, beliefs and rumors must remain separate.
- Vehicle cargo, economy stock and regional transit must share one custody state model.
- Agriculture harvests, food processing and storage must share one item/stock transaction boundary.
- Weather/time and survival exposure must not create parallel clocks or duplicate modifiers.

The proposed city archetype roster contains 18 building archetypes under WORLD_DISTRICT_BIBLE.md §7.4; legacy candidates and room/visual variants are not additional archetypes. The building catalog's §18 crosswalk resolves its retained briefs and legacy candidates to that finite roster. The new identity contract resolves the documentation-level local-key/version model; a validator and runtime save/load tests are still required.

These are design integration issues, not Product Owner decisions unless they alter approved product rules. A delegated technical/content owner may propose a resolution; product-level changes remain with the Product Owner.

### 8.3 Missing or retired content

- Unknown required IDs fail closed with a useful diagnostic.
- Optional retired content may be skipped only if the owning domain explicitly defines a safe fallback.
- Never substitute a different item, building, skill or quest because its display name looks similar.
- Preserve historical identity for every supported save version.
- Any migration must be explicit, deterministic, recoverable, and separately approved/tested under the persistence design.



### 8.4 Reference-resolution and compatibility decision rules — PROPOSED

Resolve persistent references against an explicit compatibility tuple before restoring any dependent live state. The tuple is conceptually composed of: save-envelope/schema version; game build compatibility; world identity and authored/world-content version; generator version when generation is used; domain-record schema version; content-catalog/manifest revision; and the referenced definition ID plus definition version. These dimensions remain separate and must not be collapsed into one version integer.

Resolution rules:
1. **Exact supported match:** resolve the exact stable ID and version when the saved reference is declared compatible.
2. **Explicit compatibility mapping:** accept a different supported definition version only when a version-specific compatibility declaration preserves the same persistent meaning and required local identity. The mapping must be deterministic, reviewed and testable; no migration is implied.
3. **Required missing/ambiguous reference:** fail the complete restore before mutating live state. Do not substitute by display name, category, proximity, array order or “latest” version.
4. **Optional reference:** skip only when the owning domain explicitly marks it optional and defines a safe deterministic fallback. Otherwise treat it as required and fail closed.
5. **Instance/local-child reference:** validate the full owner tuple, including world-scoped instance ID, definition ID/version, child kind and local key where applicable. A valid local key under a different owner/version is not a valid match.
6. **Retired identity:** retain the historical identity for supported saves. A retired ID is never reassigned to a different logical entity.
7. **Manifest integrity:** validate that every required definition/version is present exactly once in the declared content manifest before any dependent record is restored.

A compatibility decision must record the source version tuple, target version tuple, affected IDs/fields, exact mapping or rejection reason, owner and test evidence. Product/technical approval remains separate from Proposed design coverage. The loader must not auto-upgrade a save merely because newer content is installed.

Lifecycle interpretation is explicit: **Deprecated** means no new authored references under the owning content policy, while the exact historical ID/version remains resolvable for existing saves. **Retired** means no new references and requires one recorded disposition for every supported source version: retain the historical definition for restore, apply an explicitly approved exact compatibility mapping, or preserve the affected record unresolved and reject dependent activation. `replaced_by_*` metadata alone is never a redirect or migration.

A compatibility mapping must identify the complete source tuple (owner/world scope, definition ID/version, record schema and local key/child kind where applicable), one exact target tuple or explicit rejection, deterministic transformation, provenance, loss analysis and recovery behavior. It cannot be inferred from a matching label or archetype. If split/merge or many-to-one mapping cannot prove preservation of unique identity, quantity, custody, history and narrative dependencies, fail closed. Keep the original source save/generation untouched; do not partially restore unrelated state as though the complete declared snapshot succeeded.

An unresolved optional reference may be skipped only for the specific optional behavior it owns, with a recorded deterministic fallback. It cannot weaken required references for another transaction or invalidate already committed authoritative state. An unresolved required reference blocks the dependent operation/restore before live mutation.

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



### 9.1 Populated logical field-owner register — PROPOSED

The following register makes the existing ownership table actionable at field-family level. These are logical field paths for review, not a frozen serialized schema. Food freshness is a batch-level Economy/Storage fact independent of the current custody location; Inventory carries a reference to that batch state and does not maintain a second freshness clock. Each domain must refine exact types, nullability, bounds, schema version and capture/validate/restore method before implementation. No row adds an MVP field.

| Domain | Candidate persistent field families | Sole writer | Required validation / restore dependency |
|---|---|---|---|
| Session/Time | `world_time`, `session_time`, approved `time_scale_state` | Session/Time | finite/range checks; restore before scheduled work and environment evaluation |
| World identity | `world_id`, `seed`, `world_content_version`, `generator_version` when used | World Identity | identity and compatibility tuple validated before world instances |
| World/District summary | `district_instance_id`, `district_definition_ref`, `district_summary_version`, `regional_control_state`, `approved_aggregate_delta[]` | World/District | district definition/version resolves; aggregate deltas have causal provenance; summaries do not duplicate local site stock, building instances, active actors or journey progress; unload/reload does not reset persistent state |
| Environment | `season_phase_ref`, `regional_weather_state[]`, `weather_transition_record[]`, non-derivable `environment_summary`, `environment_event_application_ref[]`, deterministic weather reference where required | Environment | time basis resolves to Session/Time; active transitions and event applications are idempotent; derived local presentation is rebuilt; exposure/health and crop outcomes remain owned by their domain systems |
| World/Building | `building_instance_id`, `building_definition_ref`, `graph_id`, `graph_version`, `room_local_key[]`, `portal_local_key[]`, `portal_state[]`, `fixture_anchor_key[]`, `anchor_instance_id`, `coordinate_frame_id`, `local_transform`, `collision_profile_ref`, `navigation_profile_ref`, `capacity_instance_ref[]`, `fixture_state[]`, `building_structural_delta[]` | World/Building for placed instances, graph placement, portal/fixture state and structural deltas; Building Content owns immutable definition/graph/local-key data | exact building definition/version and graph ID/version resolve; room/portal/fixture keys resolve within the same building/graph scope; placed anchor instance resolves to one building instance and declared coordinate frame; authored world skeleton exists first; collision/navigation/access/egress evidence is required before placement; persistent damage/destruction deltas are unique and versioned |
| Player/Character control | `player_control_id`, `controlled_character_ref`, `player_actor_transform`, player-specific `control_state` | Player/Character | control identity is distinct from `character_id`; controlled-character reference resolves to one Character/Social person; transform bounds and authored spawn/world references validate |
| Survival/Health | `health`, `hunger`, `thirst`, `injury_case[]`, `infection_case[]`, validated `terminal_health_outcome` | Survival/Health | ranges, case state machine, unique effect IDs and authoritative time validated |
| Treatment | `treatment_job_id`, `target_case_ref`, `schedule`, `progress_basis`, `staff_facility_reservation_ref`, `completion_state` | Treatment Coordinator | target case exists; job cannot commit an outcome twice; health owner restored first |
| Inventory | `stack_instance_id`, `item_definition_ref` (item ID + definition version + catalog revision), `quantity`, `durability_condition`, `custody_location_ref`, `food_freshness_batch_ref` when applicable | Inventory | exact item definition/version/catalog revision resolves; category and functional tags remain immutable Item Catalog metadata, not mutable stack state; quantity/durability bounds; unique custody; food freshness reference resolves to one Economy-owned batch record; no duplicate site stock |
| Economy/Storage | `stock_record_id`, `resource_ref`, `quantity`, `quality`, `site_location_ref`, `reservation[]`, `transfer_record[]`, `provenance_ref`, `food_freshness_batch_id`, `freshness_state`, `elapsed_exposure_time` | Economy/Storage | nonnegative reconciled stock; reservations and transfer IDs unique; player/in-transit physical custody excluded from site-stock totals; each food batch has one freshness record and one authoritative elapsed-exposure accumulator |
| Character/Social | `character_id`, persistent `character_attribute_state`, `appearance_state` where applicable, `relationship_record[]`, `episodic_memory_record[]`, `personal_belief_record[]`, `roster_availability`, `availability_evidence_ref` | Character/Social | identity unique; deceased availability references validated Health outcome; missing is not dead; does not persist skill/proficiency or procedural KnowledgeState |
| Character/Progression | `character_id`, `skill_state[]`, `knowledge_state[]`, `learning_event_cursor_ref`, recipient-specific `training_outcome_ref[]` | Character/Progression | each holder record resolves to one character and exact knowledge definition/version; learning/acquisition event IDs are idempotent; no personal knowledge broadcast or duplicate skill writer |
| Community/Faction | `community_id`, `membership_record[]`, `leadership_state`, `policy_state`, `institutional_source_record[]`, `institutional_access_policy`, `faction_report_record[]`, `faction_belief_record[]`, `sleeping_slot_assignment[]`, `guest_host_obligation[]`, `support_responsibility[]` | Community/Faction | institutional custody/access and faction reports have explicit provenance; slot resolves against authored capacity; transition IDs unique; stock effects reconcile through Economy |
| Crafting/Production | `work_order_id`, `recipe_definition_ref` (recipe ID + definition version + catalog revision), `progress_basis`, `input_reservation_ref[]`, `typed_input_requirement_ref[]`, `output_claim_ref`, `target_effect_ref` | Crafting/Production | exact recipe definition/version and worker/task references resolve; typed input requirement groups and discriminated output/effect are immutable recipe-definition data, not copied mutable stock; reservations reconcile with Inventory or Economy/Storage source owner; output claims are single-use provenance refs, not quantity ledgers |
| Construction/Building | `construction_project_id`, `construction_project_definition_ref`, `module_instance_id`, `module_definition_ref` (ID + definition version), `module_host_anchor_ref`, `module_placement_state[]`, `module_repair_profile_ref`, `diagnosis_record_id`, `fault_id`, `repair_transaction_id`, `placed_module_ref` | Construction/Building for placed module, diagnosis and repair state; Building Content owns candidate host/graph/anchor bindings; Crafting/Construction owns immutable repair-profile definitions | exact project/module/repair-profile definition versions and world/site/anchor tuple resolve; module and anchor instance IDs are unique within world; fault belongs to the exact module repair profile and current diagnosis; material/site/placement references resolve before commit; authored building structural deltas commit through World/Building; repair and placement replay cannot duplicate module or integrity-band changes |
| Agriculture/Husbandry | `plot_instance_id`, `crop_definition_ref`, `growth_state`, `animal_group_id`, `care_state`, `production_job_ref` | Agriculture/Husbandry | definition references resolve; time/progress basis valid; outputs reconcile to one explicit destination owner: Inventory for carried custody or Economy/Storage for site stock |
| Vehicle | `vehicle_instance_id`, `vehicle_definition_ref`, `condition`, `fuel_state`, `world_position`, `operational_state`, `access_state` | Vehicle | exact archetype/version resolves; fuel and condition bounds validate; vehicle identity is stable; cargo quantity and journey lifecycle are not duplicated |
| Logistics | `journey_id`, `shipment_id`, `cargo_manifest_id`, `manifest_line_key`, `route_ref`, `journey_progress`, `custody_transition_ref`, `delivery_outcome_ref[]` | Logistics | journey/shipment identities are unique; route resolves to the exact World/District owner/version tuple; transfer outcomes are idempotent; physical cargo quantity/custody remains Inventory- or Economy/Storage-owned |
| World/District route graph | `route_graph_owner_id`, `route_key`, `route_definition_version`, optional `route_segment_local_key` | World/District owns route topology and durable access/closure state | Vehicle, Logistics, Quest and POI reference the exact owner-scoped tuple; no parallel route namespace or duplicate geometry; graph changes require explicit compatibility handling |
| Narrative | `quest_instance_id`, `quest_definition_ref`, `objective_state`, `event_instance_id`, `resolution_state`, `reward_entry_id`, `reward_transaction_ref`, `applied_effect_record[]`, `knowledge_provenance_ref` | Narrative for quest/event lifecycle, entitlement and effect provenance/index only; consequence owners retain domain state | exact definition ID/version and record-schema version remain distinct; required outcome/reward/source/destination/transaction refs resolve; optional consequence refs use explicit skip/fallback; committed physical reward remains valid if an optional narrative ref is unavailable |
| Combat | no independent durable health/injury/infection, weapon condition/ammunition, zombie damage/capability or structural-damage fields; unique attack/hit cause event ID only as an input to receiving-owner transaction/idempotency record | Combat resolves cause and validates target/contact; receiving owners retain the event/transaction identity with their committed consequence | consequence owner and event schema resolve before mutation; one application per event; no save-owned duplicate combat consequence ledger |
| Audio | no persistent gameplay voice/emitter state; preferences in Preferences; gameplay stimulus event is owned by declared source/AI event contract | Audio owns playback/mix/presentation; source owner emits stimulus and Zombie/AI consumes it | persistent source reconstructs from World/Building; playback/emitter recreation cannot create, refresh or replay stimulus; event ID/expiry validated by AI owner |
| Preferences | `language_setting`, `input_binding_profile`, `audio_settings`, `accessibility_settings`, `display_settings` | Preferences | validate against supported options and platform capabilities; stored separately from gameplay world progression; never writes gameplay state |
| Zombie/AI | `actor_instance_id`, `archetype_definition_ref`, authoritative location/disposition, `damage_capability_state`, high-level behavior state when continuity requires it, bounded encounter memory/last-known clue, active stimulus reference/expiration basis and last committed simulation time/version | Zombie/AI | actor/archetype identity and content version resolve; one authoritative actor representation; damage/capability changes commit once and cannot reset on restore; transient steering/animation/sensory polling is reconstructed; player injury remains Survival/Health-owned and referenced, not duplicated |

**Register acceptance gate:** every persisted field in an implemented domain must map to exactly one row/owner or receive a reviewed new row. The owning domain must publish a versioned record schema and capture/validate/restore contract; all cross-domain references must be validated before live mutation. A table entry is not proof that the field is implemented or tested.


### 9.2 Persistent identity coverage for character, logistics, production and world generation — PROPOSED

The field-owner register in §9.1 is extended by the following identity families. These are logical owner-scoped references, not approved global ID namespaces or frozen serialized field names.

| Persistent record family | Identity / owner | Required relationship and invariant |
|---|---|---|
| Character lifecycle | character_id / Character-Social; terminal death event / Survival-Health | One person per world-scoped identity; availability references evidence; missing is not dead; successor is a different character identity. |
| Community transition | membership_transition_id / Community-Faction | Admission, guest-hosting, slot assignment, support handoff and departure commit atomically; retries return the same result. |
| Vehicle and journey | vehicle_instance_id, journey_id / Vehicle and Logistics | Vehicle identity survives movement/ownership changes; one journey mode at a time; carried cargo quantity/custody is Inventory-owned and site stock is Economy/Storage-owned. |
| Cargo and shipment | cargo_manifest_id, shipment_id / Logistics; physical carried/in-transit quantity and custody / Inventory; site stock and reservations / Economy/Storage | One source debit, one in-transit custody and one terminal destination outcome; no parallel stock ledger. |
| Crop production | plot_instance_id, crop_cycle_id / Agriculture | Plot, crop definition and planting cycle are distinct; harvest/output claim commits once. |
| Animal production | animal_group_id / Husbandry | Group identity is distinct from species definition; count changes only through explicit transactions; named animals use separate individual identity. |
| Food freshness | food_batch_id / Economy-Storage | One authoritative freshness/exposure record independent of custody; Inventory holds only the reference. |
| District/world placement | district_instance_id, authored placement key / World-District | Authored definition, world instance and placement identity remain distinct; no ID from display label, array order, transform or runtime node. |
| Regional activity and shipment | owner-scoped regional_activity_id / the domain that owns the underlying task (e.g. Crafting/Production, Community/Faction or Logistics); shipment_id / Logistics | Regional Simulation schedules/evaluates due work and provides fidelity context but does not own a parallel activity ledger; the domain owner commits its own state/outcome; macro outcomes preserve cause/time/provenance and idempotency. |

All listed IDs remain subject to the shared CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md lifecycle and exact owner/version rules. A reference must carry sufficient world/owner/definition/version context to resolve unambiguously. These rows do not approve namespaces, schema migrations, automatic aliases or MVP fields.


### 9.3 Typed persistent reference and transaction schema crosswalk — PROPOSED

SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md §§6.5 and 11.3 define the typed full-product snapshot manifest, TypedContentRefV1, TypedPersistentRefV1, TransactionRecordV1 and ParticipantResultV1. Those types refine, but do not replace, the owner and field families in §§4 and 9.1.

| Record / field family | Schema authority | Sole writer | Cross-domain validation |
|---|---|---|---|
| Snapshot manifest and domain-section header | Persistence §6.5 | Save coordinator captures; domain owners attest their own section | One snapshot/world identity and logical capture time; unique owner section; count/digest/reference checks; required section failure rejects complete restore |
| Content definition reference | Content Identity Contract + Persistence §6.5 TypedContentRefV1 | Referenced content owner publishes definition/version | Exact definition ID/version and catalog/manifest compatibility; no label/array-position fallback |
| Persistent record reference | Persistence §11.3 TypedPersistentRefV1 | Referenced record's domain owner | Exact owner_domain + world_id + record_kind + record_id + record_schema_version; definition tuple required when definition-backed |
| Parent transaction | Persistence §11.3 TransactionRecordV1 | Named transaction owner domain | Unique idempotency scope, allowed state transition, owner-only terminal result and complete participant reconciliation |
| Participant transaction result | Persistence §11.3 ParticipantResultV1 | Each participant writes its own result | Parent transaction cannot commit until every required participant is durably committed and its result reference/digest reconciles |
| Operation-specific payload | Persistence §11.3 minimum payload contract plus owning specialist design | Transaction owner for operation payload; each participant still owns its own domain state | Exact operation identity, definitions, inputs, reservations, output claim and destination; no duplicated mutable state from another domain |

**Required operation payload ownership:**
- Inventory/Economy pickup, transfer and consumption payloads reference exact source lots/stacks and destination custody; Inventory and Economy/Storage remain sole writers for their respective physical quantities.
- Agriculture/Husbandry output claims identify the exact plot/crop cycle or animal group and output claim; Inventory or Economy/Storage creates the physical output at its actual destination.
- Crafting/Production and Construction/Building payloads identify exact recipe/project/module definition versions, work order/project, reservations and one-time output claim; source stock and authored building structure remain owned by their existing domains.
- Logistics shipment payloads identify shipment, manifest line, source lot, carrier, journey, route and destination; Logistics owns journey/manifest lifecycle, while Inventory/Economy own physical cargo and site stock.
- Narrative reward payloads identify exact quest/event outcome and reward entry; Narrative owns entitlement/provenance, destination owner creates physical quantity once.
- Community transition payloads identify character/community, transition authority, slot/support references and Economy participant result; Community owns membership/assignment and Economy owns stock/support accounting.

The type tables are logical contract definitions. SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md §6.6 now defines typed persistent record families for all listed owner domains, while §§6.5 and 11.3 define snapshot and transaction/reference envelopes. The serialization implementation, canonical byte representation, generated schema validators, crash injection and restore tests remain mandatory before production use. No typed proposal changes the approved MVP save envelope, payload, or restore sequence.



### 9.4 Static content-definition, graph and module-repair ownership crosswalk — PROPOSED

The four machine-readable content exports are Proposed authoring artifacts. They do not change runtime field ownership. This crosswalk binds their definition fields to the specialist source and the mutable instance owner so a catalog record is not mistaken for a save-state writer.

| Definition family | Immutable definition owner / authoritative source | Definition identity and fields | Mutable instance / operation owner | Required reference boundary |
|---|---|---|---|---|
| Item/resource definitions | Item Catalog — ITEM_RESOURCE_CONTENT_CATALOG.md §§4, 6.13–6.15 | item_id, definition_version, catalog_revision, category_tag, functional_tags, normalized tags[], localization/asset references and immutable item behavior/profile metadata | Inventory owns carried stack identity/quantity/custody; Economy/Storage owns site stock, reservations and freshness batch | Every stack/stock record references exact item ID/version/catalog revision; tags are not a second identity or mutable inventory state |
| Recipe definitions | Crafting — CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §§4–5 | RCP_* recipe_id, definition_version, typed input requirement groups/quantities/alternatives, discriminated output/effect, station/capability and functional tags | Crafting/Production owns work_order_id, reservations, progress, target effect/output claim and completion transaction | Work order references exact recipe definition/version; each input participant remains owned by Inventory or Economy/Storage; target effect owner retains target state |
| Building definitions and room/portal graphs | Building Content — BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §§18.9–18.14; room grammar §7 | building definition ID/version, building.graph ID/version, room/portal local keys, optionality, multiplicity scope and candidate fixture/host binding registry | World/Building owns building_instance_id, placed graph/anchor instances, portal/fixture state and structural deltas | Graph/local keys resolve within exact building definition/version and placed instance; repeated unit keys use explicit stable unit namespace; binding_key is local to the Building Catalog registry and is not a persistent world ID |
| Construction module definitions | Construction/Crafting — CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §§11.2.2, 11.2.8–11.2.11 | module definition ID/version, nominal footprint/capacity/installation profile, construction class, repair-profile ID/version, bounded fault IDs and repair inputs/outcomes | Construction/Building owns module_instance_id, host anchor, placement/integrity/diagnosis/repair state and repair transaction | Placed module references exact module definition/version and validated host anchor; repair uses the exact profile/fault/diagnosis tuple; no repair creates a new module |
| Crop and animal definitions | Agriculture/Husbandry — AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md §§6.4 and 8.3 | crop definition IDs/version and animal group archetype IDs/version with their shared input/output/lifecycle profiles | Agriculture/Husbandry owns plot/crop-cycle/animal-group production state and output claim | Output destination is one owner: Inventory for carried custody or Economy/Storage for site stock; freshness remains Economy/Storage-owned |
| Vehicle definitions | Vehicle — VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md §§4–8 | VEH_* archetype ID/version, capacity/fuel/handling/collision/acoustic proposal and compatibility metadata | Vehicle owns vehicle_instance_id, condition, fuel, operational state and vehicle repair result | Instance references exact archetype/version; collision contact comes from Physics/World; occupant injury remains Survival/Health-owned |
| Station and capability classes | Crafting — CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md §§7, 7.1 | station.class IDs and supported recipe/capability classes | Building/Construction owns placed facility/module instance; Crafting owns work-order eligibility and execution | A station class is not a placed station or guaranteed capacity; exact host, module instance, access and capacity must resolve |

**Combat/presentation boundary:** Combat resolves attack/hit causes and emits one causal event; it does not own player health/injury/infection (Survival/Health), weapon condition/ammunition quantity (Inventory), zombie damage/capability state (Zombie/AI), or environmental structural damage (World/Building). Animation and VFX never commit gameplay effects. Audio owns playback/preferences and may produce a bounded gameplay stimulus event only through the declared source/AI contract; mix gain or emitter recreation cannot alter or replay the authoritative stimulus.

**Acceptance boundary:** this table assigns definition metadata and runtime state to their respective owners; it does not approve the Proposed exports, freeze serialized field names, create global IDs from registry-local binding keys, or claim geometry/runtime implementation. Domain owners must validate exact schema types, units, nullability, bounds, versioning and capture/restore before production. The focused checker verifies selected IDs and references only; local execution and runtime/failure-injection tests remain open.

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

The documentation-level item/building identity and cross-reference pass is complete for the current proposed rosters: 50 proposed active-roster item IDs / 50 proposed weight-stack rows and 18 proposed building archetypes. Automated validation and runtime compatibility remain production gates.

**Final status:** Proposed integration matrix. It identifies ownership and compatibility requirements but does not change the approved MVP save architecture, authorize migrations, or approve full-game system implementation.

---

