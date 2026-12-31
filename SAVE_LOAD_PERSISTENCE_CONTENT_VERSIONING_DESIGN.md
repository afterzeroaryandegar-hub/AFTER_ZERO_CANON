# AFTER ZERO — Save/Load, Persistence & Content Versioning Design

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: GDD.md, MVP.md, DECISIONS.md, TECHNICAL_ARCHITECTURE.md.
- Scope: full-product persistence principles, state ownership, save transactions, content identity/versioning, recovery, compatibility and validation.
- MVP boundary: the approved MVP 0.1 save format and behavior remain controlled by TECHNICAL_ARCHITECTURE.md. This document does not replace or expand that baseline.

> Persistence is a cross-system contract. This design proposes a full-game extension path while preserving the approved MVP/P0 architecture. No schema version, migration, deletion policy or content ID is approved by this document.

## 1. Purpose and goals

AFTER ZERO is designed around a persistent world in which player actions, resource depletion, damaged locations, survivor relationships, community activity and generational history can have lasting consequences.

Save/load must preserve the meaningful state of the world without serializing the entire runtime scene tree or duplicating data owned by multiple systems.

Goals:
- reliable local saves for a fully offline single-player game;
- explicit ownership of every persistent field;
- atomic writes and recoverable generations;
- validation before state mutation;
- stable world, entity, item and content identities;
- controlled compatibility across supported game/content versions;
- deterministic restoration of the same logical state;
- safe failure when data is damaged or incompatible;
- bounded storage and save time on the target machine;
- testable behavior for normal, interrupted and corrupted saves.

## 2. Authority and precedence

### 2.1 Approved MVP architecture

TECHNICAL_ARCHITECTURE.md defines the approved MVP baseline:
- versioned JSON save envelope;
- JSON-primitive payload;
- checksum over exact UTF-8 payload bytes;
- generation-based writes and recovery;
- newest valid generation selection;
- validation before restore;
- restore order through authored world, interactables, player, inventory, zombie and session time;
- fail-closed behavior for unknown schema/content versions;
- no speculative migration.

This document must not change those decisions for MVP.

### 2.2 Full-product proposals

The full game may require additional persistent domains:
- world identity, seed and generator/content versions;
- district/chunk state;
- buildings, doors, containers and partial destruction;
- player, inventory, health, injury, infection and treatment;
- zombies and bounded encounter memory;
- survivors, relationships, skills, needs and memory;
- communities, factions, leadership and succession;
- economy, stock, reservations and in-transit goods;
- crafting/construction work orders;
- agriculture, animal groups and food production;
- vehicles, fuel, condition, cargo and journeys;
- world time, weather, events and regional simulation;
- narrative quest/rumor/knowledge state;
- user preferences, stored separately from gameplay saves.

These are candidate full-product domains. Their presence in this design does not authorize implementation in MVP.

## 3. Persistence principles

1. **One authoritative owner:** each mutable fact has exactly one system responsible for writing it.
2. **Snapshot consistency:** a save represents one coherent logical point in simulation time.
3. **Validate before apply:** invalid data must not partially mutate the live session.
4. **Stable identity:** persistent entities use stable IDs, not node paths or memory addresses.
5. **Definitions are not state:** static content definitions are referenced by ID/version, not copied wholesale into saves.
6. **No runtime object serialization:** do not serialize Nodes, Object references, scene instances or engine pointers.
7. **Idempotent transactions:** replaying a completed operation must not duplicate or reverse it.
8. **Explicit compatibility:** version support and migrations are authored and tested.
9. **Fail closed:** unknown or invalid state is rejected safely, not guessed.
10. **Bounded data:** save only state needed to reconstruct meaningful gameplay.
11. **Offline durability:** local saves do not require network services.
12. **Evidence before claims:** reliability is established through failure testing, not design prose.

## 4. State ownership registry

Every persistent system must publish a persistence contract.

| System | Persistent state owned | State not owned |
|---|---|---|
| Session/time | authoritative world/session clock and approved time-scale state | independent subsystem clocks |
| World identity | world ID, seed, generator/content compatibility | mutable district stock |
| World/District | stable district definition/instance identity, district summary version, approved aggregate state/deltas, route-graph owner/key/version and persistent route access/closure state | local site stock, individual building/generated-entity state, carried inventory, active actor state, Logistics journey progress, Environment weather/season state |
| Environment | season/phase, regional weather state, active transition start/target/time basis, non-derivable environmental summaries, relevant event-application IDs and deterministic reconstruction reference where required | authoritative world/session clock owned by Session/Time; exposure/health consequences owned by Survival/Health; crop/animal outcomes owned by Agriculture/Husbandry; transient particles, fog layers and audio/render presentation |
| World/buildings | stable building instance and exact building-definition/version references; placed graph ID/version; room/portal/fixture local-key references; placed-anchor instance identity and coordinate-frame/local-transform data where authored; mutable portal/fixture/interactable state; capacity-instance references; persistent building damage/destruction deltas | player inventory; character-to-slot assignments; construction-project and placed-module work/repair state; immutable graph/room/portal/fixture definitions owned by Building Content |
| Player/Character control | player-control identity, reference to the currently controlled `character_id`, player-actor transform and player-specific control state | persistent person identity, attributes, appearance/customization and social memory owned by Character/Social; world/session state not owned by the player controller |
| Survival/health | needs, durable health/injury, general-illness and infection case state for applicable actors when implemented | UI meter values; treatment-job scheduling state; transient hit/animation presentation |
| Treatment Coordinator | treatment job identity, schedule/progress, required facility or staff reservations, completion status and idempotency reference | underlying health, injury, illness or infection case truth |
| Inventory | player-carried item/stack instances, quantity and custody; non-food item condition/durability; references to Economy-owned food freshness batch records; individually tracked cargo instances while carried or in transit | site/settlement stock quantities and storage reservations; food freshness state/elapsed exposure; recipe definitions and trade policy |
| Combat | no independent durable health, injury, infection, weapon-condition, ammunition, zombie-capability or structural-damage ledger; attack/hit cause is emitted as a uniquely identified consequence event and its idempotency reference is retained by the receiving owner/transaction | durable consequences owned by Survival/Health, Inventory, Zombie/AI and World/Building respectively; animation/VFX/audio playback is presentation only |
| Zombie AI | stable actor/archetype identity and content version, authoritative location/disposition, persistent damage/capability state, continuity-required high-level behavior, bounded encounter memory/last-known clue, active stimulus reference/expiry basis and last committed simulation time/version | durable player/other actor health and injury cases owned by Survival/Health; transient steering, animation, raw sensory polling and audio playback voices |
| Character/Social | stable `character_id`, persistent person identity/attributes and appearance state where applicable, personal relationships, episodic/private memory, subjective beliefs and evidence-backed roster availability/absence status | needs/health/death outcome owned by Survival/Health; learned skill/proficiency and procedural KnowledgeState owned by Character/Progression; community membership/bed/support ledgers; faction-wide duplicate copies |
| Character/Progression | individual skill/proficiency, character-held procedural KnowledgeState, recipient-specific learning/acquisition outcomes and deduplication references | episodic/private memory and subjective beliefs owned by Character/Social; institutional source-record custody/access and faction reports owned by Community/Faction; authoritative world/quest truth owned by Narrative/World |
| Community/faction | leadership, primary membership, stable sleeping-slot assignment reference, guest-host/support responsibility, policies, work assignments, travel-supply responsibility and shared obligations; institutional source-record custody/access policy; faction report/belief records with provenance; stable IDs for membership/hosting/handoff transitions | individual character private state, authored slot capacity, physical stock and duplicate support ledgers |
| Economy/storage | site/settlement stock quantities and projections, storage locations, reservations, transfer/trade ledger, support-demand inputs, and one food freshness batch record plus elapsed-exposure accumulator per batch | player-carried/in-transit item instances and their physical custody; non-food item condition/durability; community membership/bed ownership |
| Crafting/Production | work-order identity, exact recipe ID/definition-version/catalog-revision reference, progress basis, typed input-requirement references, input reservations, output claim and target-effect reference until commit | raw stock quantities, item condition and authoritative world/building identity; immutable typed input/output/effect definitions owned by the recipe catalog |
| Construction/Building | construction-project identity, exact project/module/repair-profile definition references and versions, module instance/placed-module reference, host-anchor reference, placement state, diagnosis/fault record, repair transaction and module-specific work/operational state | raw stock quantities, item condition, authoritative building identity/sleeping-slot capacity definitions, immutable candidate host/graph bindings and persistent building damage/destruction deltas owned by World/Building |
| Agriculture/husbandry | plot instance, exact crop/animal definition references, growth/care state, production-job reference and single-use harvest/production output claims pending destination commit | physical food item quantity, custody or post-harvest freshness state |
| Vehicle | physical vehicle instance/archetype identity, condition, in-tank fuel, position, operational and access state; manifest references only | cargo item quantity/custody, shipment lifecycle and persistent journey state |
| Logistics | journey/shipment identity and lifecycle, cargo manifest/line references, exact route references, progress, custody-transition provenance and delivery outcomes | physical cargo item quantity/custody, vehicle condition/fuel, route topology and site-stock accounting |
| Narrative | quest/event instance and exact definition/version references, objective/resolution state, reward-entry and reward-transaction references, applied-effect/provenance index, discovered-knowledge and rumor provenance | physical reward quantity/custody, owning-domain consequence state and world truth not yet discovered |
| Audio | audio preferences in Preferences; persistent source playback is reconstructed from the owning World/Building state; gameplay stimulus event identity/expiry is owned by its declared source and consumed by Zombie/AI | transient voices, playback cursors, emitter runtime objects and mix/presentation state; audio playback cannot own or replay a gameplay stimulus |
| Preferences | UI/input/audio/language settings | gameplay world state |

### 4.1 Single-writer rule

A system may expose read-only projections to other systems. Those consumers must not write back the same persistent fact.

Examples:
- UI displays Hunger; Survival owns Hunger.
- A farm creates a harvest transaction; the destination owner creates the output once: Economy/Storage creates or updates site stock when output enters a shared store, while Inventory creates or updates item stacks only when output is physically transferred into player/in-transit custody. The transaction records the single source-to-destination transfer and never duplicate the quantity.
- A vehicle carries cargo; Inventory owns individually tracked cargo item/stack quantity and custody while carried or in transit, while Logistics owns the journey and custody-transition record; site/settlement stock remains Economy/Storage-owned and the same cargo is not counted twice.
- A building definition supplies authored sleeping-slot capacity; Community owns the character-to-slot assignment and membership/guest transition; Economy/Storage owns only the resulting support-demand and physical-stock ledgers.
- A quest panel displays objective state; Narrative owns quest progression.
- A zombie audio cue is not persisted as an active voice; Zombie/World state owns the gameplay encounter.

### 4.2 Ownership registry maintenance

Before a system is integrated:
- list every persistent field;
- identify its sole writer;
- define capture/validate/restore methods;
- identify dependencies;
- define compatibility behavior;
- add unit, integration and failure tests.

No field may be added to the global save payload without a named owner and schema.

## 5. Save consistency and snapshot boundaries

### 5.1 Logical snapshot time

The save operation should capture a consistent simulation boundary. It must not mix:
- player position before a movement update;
- inventory after a pickup;
- world container state before that pickup;
- a transaction ledger after commit.

The approved MVP architecture is synchronous. Any future asynchronous save work requires an explicit immutable snapshot captured at a safe boundary.

### 5.2 Transaction boundary

A save must not begin while a state-changing transaction is half-committed. Candidate transaction boundaries include:
- item pickup/transfer;
- item consumption;
- door/container state change;
- damage and death;
- crafting/harvest completion;
- trade and cargo transfer;
- vehicle journey completion;
- community admission, guest-hosting, sleeping-assignment and support-responsibility handoff;
- travel departure/arrival/return and community dissolution transitions;
- quest/event transition.

If a save request occurs during a transaction, the system must either finish the transaction before capture or defer the snapshot to the next safe point.

### 5.3 Pause and time

- Save capture must use the authoritative SimulationClock.
- Paused gameplay must not advance while the save is being serialized.
- Focus loss/minimize/suspend follows the approved pause behavior.
- Save processing must not create a hidden time skip.
- If save is allowed during a time-advancing operation, the operation's progress basis must be captured deterministically.

## 6. Save envelope and payload

### 6.1 MVP envelope

The MVP envelope remains exactly as defined in TECHNICAL_ARCHITECTURE.md:
- format_version;
- game_build;
- world_id;
- world_content_version;
- save_sequence;
- created_at;
- payload_json;
- payload_sha256.

The checksum covers the exact UTF-8 bytes of payload_json before parsing.

### 6.2 Full-product envelope candidates

Future metadata may include:
- generator_version;
- content_manifest_version;
- required_content_ids or compatibility manifest;
- save_slot_id;
- parent_generation_id;
- migration_history;
- feature/schema capability flags.

These fields are proposals only. Do not add them to MVP schema without a separately reviewed technical change.

### 6.3 Payload rules

- JSON primitives and explicitly versioned nested records only.
- Stable IDs and bounded arrays.
- No NodePaths as persistent identity.
- No PackedScene or Object serialization.
- No engine-internal resource IDs as the sole content identity.
- No duplicated static definitions.
- No derived UI cache unless it is needed to reconstruct a durable fact.
- No unbounded event history in the primary payload.

### 6.4 Snapshot manifest

A future full-game snapshot may contain domain sections with:
- section schema version;
- owner/system ID;
- record count;
- required/optional classification;
- content references;
- validation status.

The manifest must not replace whole-payload integrity verification unless a separately approved format design proves the need.

### 6.5 Typed full-product snapshot manifest — PROPOSED, NOT MVP

The following is a proposed typed logical contract for a future full-product snapshot. It does not modify the MVP envelope in §6.1 or TECHNICAL_ARCHITECTURE.md. All fields below are required unless marked conditional.

| Field | Type / constraint | Meaning |
|---|---|---|
| manifest_schema_version | positive integer | Version of this manifest record, separate from save schema and every domain schema. |
| snapshot_id | stable opaque ID string | Unique identity for this coherent snapshot generation. |
| world_id | stable opaque ID string | Exact world identity; must equal the envelope's world_id. |
| world_content_version | non-empty version token | Authored world compatibility dimension. |
| generator_version | non-empty version token or null | Required only when generated content exists in the save. |
| content_manifest_version | non-empty version token | Exact catalog/manifest revision used to validate content references. |
| captured_world_time | signed 64-bit integer, non-negative | Authoritative simulation time at the logical snapshot boundary; not wall-clock time. |
| sections | bounded array of SnapshotSectionV1 | One section per persistent owner domain; no duplicate owner/schema tuple. |
| required_content_refs | bounded array of TypedContentRefV1 | Required definition references used by the snapshot. |
| payload_digest | lowercase 64-character SHA-256 hex string | Integrity digest over the exact canonical payload bytes, subject to the separately approved serialization/canonicalization rule. |

SnapshotSectionV1 fields:
- owner_domain: one value from the bounded owner-domain registry; required.
- section_schema_version: positive integer; required.
- required: boolean; required. A missing required section rejects the complete restore. An optional section may be skipped only under a declared owner fallback.
- record_count: non-negative integer; required and equal to the number of records in the section.
- section_payload_ref: stable internal payload key/path token; required, not a filesystem path or node path.
- section_digest: lowercase 64-character SHA-256 hex string; required when section integrity is enabled by the approved full-product format.
- content_refs: bounded array of TypedContentRefV1; required (empty array allowed).
- validation_profile: stable owner-defined token; required.
- capture_world_time: non-negative signed 64-bit integer; required and equal to the common snapshot time unless the owner explicitly defines a causal snapshot watermark.

TypedContentRefV1 fields:
- reference_kind: enum {definition, world_instance, owner_local_child}; required.
- owner_domain: bounded owner-domain token; required.
- world_id: stable opaque ID; required for world-scoped references.
- instance_id: stable opaque ID or null; required for world_instance and owner_local_child.
- definition_id: stable definition ID or null; required for definition references and when an instance is definition-backed.
- definition_version: positive integer or null; required whenever definition_id is present.
- record_schema_version: positive integer or null; required when the reference targets a persisted record rather than a static definition.
- local_key: stable owner-local token or null; required only for owner_local_child.
- required: boolean; required. Optional references additionally require an owner-declared deterministic fallback.

**Manifest invariants:** each owner has at most one section per declared section schema version in a snapshot; record_count matches actual records; every required reference resolves exactly once against the declared compatibility tuple; section payloads are captured from one logical snapshot boundary; derived caches are excluded; the manifest cannot authorize partial restore. Hashing must use a documented byte/canonicalization rule before implementation. This candidate is not a JSON Schema or a frozen wire format until serialization review and tests approve it.

### 6.6 Typed owner-domain persistent record families — PROPOSED

This section converts the logical field-owner register in Ownership Matrix §9.1 into typed record-family contracts. It defines which record owns each field family and the required reference shape. It does not create new gameplay state or freeze a wire encoding. Every array is bounded by its owning catalog/system limit; every reference uses TypedPersistentRefV1 or TypedContentRefV1 from §6.5/§11.3. A field may be null only where explicitly declared optional.

**Shared field types**
- OpaqueId: stable non-empty ID token scoped by the owning domain/world; never a display label, array index, timestamp or runtime node path.
- Version: positive integer; VersionToken: non-empty stable version token.
- WorldTime: non-negative signed 64-bit simulation-time value.
- FiniteNumber: finite numeric value; domain-specific lower/upper bounds are enforced by the authoritative owner and referenced definition.
- EnumToken: value from the owning versioned enum registry; unknown required values fail closed.
- TypedRef: exact owner/world/record-kind/record-ID/record-schema tuple.
- DefinitionRef: exact definition ID/version and content-manifest compatibility.
- BoundedArray<T>: array with an owner-declared maximum count and unique stable key per entry.
- Digest: lowercase 64-character SHA-256 hexadecimal value.

| Owner record schema | Required typed fields | Conditional / validation contract |
|---|---|---|
| WorldIdentityRecordV1 | world_id: OpaqueId; seed: unsigned 64-bit integer; world_content_version: VersionToken; game_build_compatibility: VersionToken | generator_version: VersionToken when generated content exists; identity and all version dimensions validate before world instances. |
| SessionTimeRecordV1 | world_time: WorldTime; session_time: WorldTime; time_scale_state: EnumToken | Time scale must be an approved supported state; restore before scheduled events, weather transitions and progress-based jobs. |
| DistrictStateRecordV1 | district_instance_id: OpaqueId; district_definition_ref: DefinitionRef; district_summary_version: Version; regional_control_state: EnumToken; aggregate_delta: BoundedArray<CausalDeltaV1> | CausalDeltaV1 contains delta_id: OpaqueId, source_cause_ref: TypedRef, applied_world_time: WorldTime, delta_kind: EnumToken and bounded owner payload; no site stock, building instance, actor or journey duplication. |
| EnvironmentStateRecordV1 | season_phase_ref: DefinitionRef; regional_weather_state: BoundedArray<WeatherRegionStateV1>; weather_transition_record: BoundedArray<WeatherTransitionV1> | Each region/transition has stable ID, start/target EnumToken and WorldTime basis; event-application refs are unique; exposure and crop consequences remain other-owner records. |
| BuildingStateRecordV1 | building_instance_id: OpaqueId; building_definition_ref: DefinitionRef; portal_state: BoundedArray<LocalPortalStateV1>; fixture_state: BoundedArray<LocalFixtureStateV1>; building_structural_delta: BoundedArray<StructuralDeltaV1> | Child records require stable building-local keys; structural delta has stable delta ID, cause ref, schema version and WorldTime; authored slot capacity is not serialized as mutable assignment. |
| PlayerControlRecordV1 | player_control_id: OpaqueId; controlled_character_ref: TypedRef; player_actor_transform: Transform3DValue; control_state: bounded versioned object | Controlled character must resolve to one Character/Social record; transform components are finite and within world bounds; player-control identity is not character identity. |
| HealthStateRecordV1 | actor_ref: TypedRef; health_value: FiniteNumber; hunger_value: FiniteNumber; thirst_value: FiniteNumber; injury_case: BoundedArray<InjuryCaseV1>; infection_case: BoundedArray<InfectionCaseV1> | Values obey the approved owner ranges; each case has stable case/effect IDs, bounded state EnumToken and WorldTime transitions; terminal death references one validated outcome. |
| TreatmentJobRecordV1 | treatment_job_id: OpaqueId; target_case_ref: TypedRef; schedule: TreatmentScheduleV1; progress_basis: FiniteNumber; completion_state: EnumToken | Staff/facility reservation refs are required when the job uses them; target Health case and time baseline restore first; completed outcome is never replayed. |
| InventoryStackRecordV1 | stack_instance_id: OpaqueId; item_definition_ref: DefinitionRef; quantity: FiniteNumber; unit_id: EnumToken; custody_location_ref: TypedRef | durability_condition is present only for condition-bearing items; food_freshness_batch_ref is required for perishable stacks; exactly one custody owner/location per physical quantity. |
| EconomyStockRecordV1 | stock_record_id: OpaqueId; resource_ref: DefinitionRef; quantity: FiniteNumber; unit_id: EnumToken; site_location_ref: TypedRef; reservation: BoundedArray<ReservationV1>; transfer_record: BoundedArray<TransferRefV1>; provenance_ref: TypedRef | quality is a bounded owner-defined EnumToken/FiniteNumber profile; food batch ID, freshness state and elapsed exposure are one Economy-owned record; no player/in-transit custody in site stock. |
| CharacterSocialRecordV1 | character_id: OpaqueId; character_attribute_state: bounded versioned object; relationship_record: BoundedArray<RelationshipV1>; episodic_memory_record: BoundedArray<MemoryV1>; personal_belief_record: BoundedArray<BeliefV1>; roster_availability: EnumToken | appearance_state optional; availability_evidence_ref required for missing/deceased/role-transfer states; deceased must reference Health outcome; no skills or procedural KnowledgeState here. |
| CharacterProgressionRecordV1 | character_id: OpaqueId; skill_state: BoundedArray<SkillStateV1>; knowledge_state: BoundedArray<PersonalKnowledgeStateV1>; learning_event_cursor_ref: TypedRef | Each skill/knowledge record has exact definition ID/version and bounded proficiency/state; acquisition IDs are unique/idempotent; institutional source custody and faction beliefs are excluded. |
| CommunityStateRecordV1 | community_id: OpaqueId; membership_record: BoundedArray<MembershipV1>; leadership_state: EnumToken; policy_state: bounded versioned object; sleeping_slot_assignment: BoundedArray<SlotAssignmentV1>; guest_host_obligation: BoundedArray<GuestObligationV1>; support_responsibility: BoundedArray<SupportResponsibilityV1> | Institutional source records/access, faction reports and beliefs use separately typed bounded records with provenance; each character has at most one primary membership/slot/supplier under the current proposed rules; stock settlement is an Economy participant. |
| WorkOrderRecordV1 | work_order_id: OpaqueId; recipe_definition_ref: DefinitionRef; progress_basis: FiniteNumber; input_reservation_ref: BoundedArray<TypedRef>; output_claim_ref: TypedRef | Worker, station/tool and interruption/cancellation fields are conditional on the recipe contract; reservations reconcile to source owner; output claim is single-use and not a quantity ledger. |
| ConstructionProjectRecordV1 | construction_project_id: OpaqueId; project_definition_ref: DefinitionRef; module_instance_id: OpaqueId; module_definition_ref: DefinitionRef; module_placement_state: BoundedArray<PlacementStateV1> | placed_module_ref and host/site refs are required after placement; material claims and structural deltas use participant refs; module state does not duplicate building damage or stock. |
| AgricultureStateRecordV1 | plot_instance_id: OpaqueId; crop_definition_ref: DefinitionRef; growth_state: EnumToken; crop_cycle_id: OpaqueId; animal_group_id: OpaqueId; care_state: bounded versioned object; production_job_ref: TypedRef | Crop and animal fields are conditional by record subtype; output claims reference one cycle/group and one destination; physical output quantity belongs to Inventory or Economy/Storage. |
| VehicleStateRecordV1 | vehicle_instance_id: OpaqueId; vehicle_definition_ref: DefinitionRef; condition: FiniteNumber; fuel_state: FuelStateV1; world_position: Transform3DValue; operational_state: EnumToken; access_state: EnumToken | Fuel units and condition bounds follow the exact vehicle definition; cargo quantity and journey progress are excluded. |
| LogisticsStateRecordV1 | journey_id: OpaqueId; shipment_id: OpaqueId; cargo_manifest_id: OpaqueId; manifest_line_key: OpaqueId; route_ref: TypedRef; journey_progress: FiniteNumber; custody_transition_ref: BoundedArray<TypedRef>; delivery_outcome_ref: BoundedArray<TypedRef> | Manifest line keys are unique within shipment; route resolves to World/District; cargo quantity/custody is Inventory-owned and site stock Economy-owned. |
| NarrativeStateRecordV1 | quest_instance_id: OpaqueId; quest_definition_ref: DefinitionRef; objective_state: bounded versioned object; event_instance_id: OpaqueId; resolution_state: EnumToken; reward_entry_id: OpaqueId; reward_transaction_ref: TypedRef; applied_effect_record: BoundedArray<AppliedEffectRefV1> | Quest and event subtype fields are conditionally required; required refs resolve before pending outcome commit; optional ancillary refs use explicit fallback; Narrative never duplicates physical/domain state. |
| PreferencesRecordV1 | language_setting: EnumToken; input_binding_profile: bounded versioned object; audio_settings: bounded versioned object; accessibility_settings: bounded versioned object; display_settings: bounded versioned object | Stored separately from gameplay snapshot; unsupported platform values resolve to declared safe defaults without changing world state. |
| ZombieEncounterRecordV1 | actor_instance_id: OpaqueId; archetype_definition_ref: DefinitionRef; authoritative_location_ref: TypedRef; disposition_state: EnumToken; damage_capability_state: bounded versioned object; continuity_behavior_state: optional bounded versioned object; encounter_memory: BoundedArray<EncounterMemoryV1>; last_known_clue_ref: optional TypedRef; active_stimulus_ref: optional TypedRef; stimulus_expiry_world_time: optional WorldTime; last_committed_simulation_time: WorldTime; simulation_state_version: Version | Actor/archetype/content versions resolve; one authoritative actor representation; damage/capability cannot reset on restore; memory/clues/stimuli are bounded and time-valid; expired clues/stimuli are not refreshed; transient steering/animation/raw sensory polling is reconstructed; durable player/other actor health and injury references point to Survival/Health records and are not duplicated. |

**Schema validation rules**
1. Every record has record_schema_version, owner_domain, world_id and its stable record ID, either directly or in the containing section header plus typed record key.
2. Required refs resolve exactly once; optional refs carry an owner-declared fallback policy.
3. Duplicate record IDs, duplicate unique child keys, unknown required enum values, invalid units, out-of-range numeric values, non-finite numbers and unbounded arrays reject the affected required section before live mutation.
4. Cross-owner constraints are validated against a single candidate snapshot: custody, source/destination balances, reservation totals, participant transactions, slot assignments, treatment targets, route refs and one-time output/reward claims.
5. Derived indexes, UI projections and caches are rebuilt; they are not accepted as authoritative serialized state.
6. Each schema version has an explicit compatibility declaration. Exact version match is accepted; a different version requires an exact reviewed compatibility mapping; otherwise fail closed.

These are proposed logical typed schemas. Concrete serialization names/encoding, per-field numeric bounds not already approved by the owning design, generated validator code and compatibility fixtures remain implementation/validation work. This section does not alter the MVP schema or claim restore tests have passed.

## 7. Generation write and recovery protocol

The MVP generation protocol remains the approved reference. A full-product implementation may extend it only with tested compatibility.

Proposed safe write sequence:
1. request a snapshot at a valid simulation boundary;
2. capture state from registered owners;
3. validate all required fields and cross-domain references;
4. serialize payload once;
5. calculate checksum over exact bytes;
6. write a new uniquely numbered temporary generation;
7. flush and close;
8. reopen and validate envelope, checksum and payload;
9. atomically promote the temporary generation to final name using platform-verified behavior;
10. retain the newest required valid generations;
11. clean older generations only after new generation validation succeeds.

### 7.1 Recovery

Loader behavior:
- enumerate candidate generations;
- validate metadata and format;
- verify checksum;
- parse payload;
- validate schema and content compatibility;
- validate all cross-domain references;
- select newest valid compatible generation;
- restore only after complete validation.

If the newest generation is damaged, try the next valid compatible generation. If no valid generation exists, preserve all files and report a clear recovery failure. Never delete user data automatically as a first response.

### 7.2 Platform behavior

Windows file rename/replacement and crash recovery must be tested on the target OS. Do not assume that a rename is atomic in every situation or across every filesystem. Document the exact file operations used by the implementation.

## 8. Restore protocol

### 8.1 Two-phase restore

**Phase A — Validation**
- validate envelope and checksum;
- validate schema/content versions;
- validate world identity and seed;
- validate stable IDs and uniqueness;
- validate ranges and enum values;
- validate required references;
- validate inventory custody and transaction invariants;
- validate event/quest references;
- validate payload size and bounded collection counts.

No live state is mutated in this phase.

**Phase B — Reconstruction**
- instantiate authored world content;
- restore world/interactable state;
- restore environment and authoritative time;
- restore Economy/Storage site-stock records, reservations, transfer ledger and authoritative food-freshness batch records;
- restore player identity and then Inventory carried stacks/cargo custody, resolving every perishable-food reference to its Economy-owned batch record;
- reconcile cross-domain custody and transaction records before dependent community, work-order or logistics state is activated;
- restore survivors/communities and their ownership, membership, sleeping-slot and support-responsibility relations;
- restore Treatment Coordinator jobs only after target Health cases, authoritative time, facility/staff identities and required reservations are available; validate job idempotency/completion references without replaying a committed medical outcome;
- restore active threats and vehicle instances/state after their required world and definition references validate;
- restore Logistics journey/shipment records, manifest references and occupant assignments only after Vehicle, Inventory and Economy/Storage custody/stock records and World/District route references are available; reconcile every manifest line to one exact authoritative cargo record before enabling movement;
- restore pending scheduled work/events;
- rebuild derived indexes and caches;
- enable gameplay only after all required owners report successful restore;
- refresh UI from authoritative state.

The final full-product order must be dependency-tested. The MVP restore order remains the one approved in TECHNICAL_ARCHITECTURE.md.

### 8.2 Partial restore prohibition

Do not load the player while silently dropping an incompatible world or inventory section. A restore is either complete for the declared compatibility contract or fails with an actionable error. Any future optional-section policy must explicitly define safe defaults and be tested.

## 9. Stable identity and content versioning

### 9.1 Persistent identity

Persistent objects should use stable logical IDs:
- world ID;
- district/building IDs;
- interactable IDs;
- character/survivor IDs;
- item definition IDs;
- item instance IDs only where individual identity matters;
- vehicle IDs;
- quest/event IDs;
- production plot/animal group IDs;
- faction/community IDs.

IDs must not be reused for a different logical entity after deletion.

### 9.2 Content definitions

Static definitions should include:
- stable ID;
- definition version;
- category/type;
- compatibility policy;
- references to required assets/data;
- validation rules.

A save references the definition identity needed to interpret runtime state. It does not duplicate the entire content database.

### 9.3 Generator and world identity

For generated or seeded content, compatibility may depend on:
- world ID;
- seed;
- generator version;
- authored world version;
- content manifest version.

A change to generator logic can alter the meaning of a saved coordinate or generated entity. It must be treated as compatibility-relevant and tested.

### Deleted or retired content

A future content removal policy may:
- reject incompatible saves;
- provide an explicit migration;
- retain a compatibility definition;
- map a retired ID to a documented successor only when semantically valid.

Never silently replace a missing weapon, survivor, building or quest with an unrelated object.



### 9.4 Required-reference resolution and compatibility outcomes — PROPOSED

Before any full-game restore mutates live state, resolve each required reference using the complete compatibility tuple defined by the ownership/compatibility matrix: save schema, game build compatibility, world identity/content version, generator version when applicable, domain-record schema, content manifest/catalog revision, and exact definition ID/version. These are separate dimensions.

- Accept an exact supported identity/version match.
- Accept a different version only through an explicit, deterministic, version-specific compatibility declaration that preserves the same persistent meaning and local identity.
- Reject missing, duplicate, ambiguous, retired-and-reused, or incompatible required references before live mutation.
- Skip an optional reference only if its owning domain explicitly declares it optional and defines a safe fallback; otherwise fail closed.
- Resolve instance/child references using their full owner tuple, not a local key or display name in isolation.
- Never substitute by display name, category, proximity, array position, “latest” version or coordinate alone.
- Do not automatically migrate a save simply because newer content is installed.
- **Deprecated** content remains resolvable at its exact historical ID/version for existing saves; deprecation only restricts new authoring/use according to the owning catalog.
- **Retired** content cannot be newly referenced and must have an explicit per-source-version disposition: retain the historical definition for restore, use an approved exact compatibility mapping, or preserve the record unresolved and reject dependent activation. A `replaced_by` field alone is not a redirect.
- An unresolved required reference preserves the source save and blocks the dependent restore before live mutation. Do not silently drop the field, substitute another entity, or report a partial restore as successful.
- A mapping must include the full source and target identity/version tuple, owner scope and local-key context, deterministic transformation, provenance, loss analysis, recovery path and test evidence. Ambiguous split/merge or lossy identity/custody/history transformations are rejected.

A compatibility outcome must retain the source/target version tuple, affected reference, mapping or rejection reason, owner and test evidence. Any actual migration remains a separate, version-specific, non-destructive operation under the existing approval and recovery requirements. This section does not authorize migration or change the MVP schema.

## 10. Migration and compatibility policy

### 10.1 No speculative migration

Migrations are authored code with tests, not automatic field guessing. Unknown versions fail closed unless a declared compatibility rule exists.

### 10.2 Migration requirements

A migration must define:
- source schema/content versions;
- destination version;
- exact transformation;
- fields added/removed/renamed;
- handling of missing or invalid data;
- item/entity ID mapping;
- rollback/backup behavior;
- idempotency;
- test fixtures from real prior versions;
- expected player-visible consequences.

### 10.3 Migration transaction

Proposed sequence:
1. preserve original generation;
2. load and validate source;
3. create a migration copy;
4. transform in memory or into a new generation;
5. validate the destination completely;
6. write a new generation;
7. reopen and verify;
8. only then mark the migrated generation as current;
9. retain the original supported generation according to recovery policy.

If migration fails, original save data remains untouched.

### 10.4 Compatibility promise

Do not promise that every development or Early Access save will survive every update. The release plan must declare:
- supported source versions;
- whether a new game is required;
- whether migration is automatic or user-selected;
- backup behavior;
- known limitations.

## 11. Transaction ledger and idempotency

Persistent operations with item or world consequences should use stable transaction identities where duplication risk exists.

Examples:
- pickup and transfer;
- consumption;
- harvest and processing;
- trade and delivery;
- animal feeding;
- crafting completion;
- vehicle cargo transfer;
- quest reward;
- construction material consumption.

Rules:
- one transaction ID commits at most once;
- source and destination balances reconcile;
- transaction completion state is persisted by its owner;
- replay after restore returns the prior result rather than applying the effect again;
- abandoned/incomplete operations have explicit recovery rules;
- transaction history is bounded or compacted without losing required audit state.

The transaction ledger is not intended to become a full accounting simulation. Persist only what is necessary for correctness, recovery and player-facing history.

### 11.1 Minimum durable transaction record — PROPOSED

The shared logical field names and bounded state model are defined in CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md §5.9. This section applies that contract to persistence; it is not a frozen serialization schema.

A transaction that can change persistent quantities, custody, health, world state, obligations or one-time consequences must have a stable identity and durable outcome record owned by the domain that owns the operation. The minimum logical fields are:
- `transaction_id`, `transaction_kind`, and `contract_version`;
- `owner_domain` and `idempotency_scope`;
- `state` and `requested_world_time`, plus `committed_world_time` only after success;
- `recovery_policy` and a stable `result_ref` when a terminal result exists;
- typed `source_ref`, `destination_ref`, `input_refs`, and `output_refs` only where the operation has those endpoints;
- bounded `domain_payload` only for the owning domain's validation and recovery details.

Domain-specific state remains with its authoritative owner. The transaction owner records lifecycle, outcome and participant references; it does not become the writer of another domain's stock, health, membership, inventory or world state. Field labels are logical contract names; serialization spelling, types, and exact payloads require technical review before implementation.

### 11.2 Logical commit and crash recovery — PROPOSED

Use the bounded state model from Matrix §5.9:
- `requested`: intent recorded; preconditions not yet accepted;
- `validated`: all required preconditions and source/destination reservations are accepted, but no terminal effect is committed;
- `recovery_pending`: interruption left a durable nonterminal record; its declared recovery policy must run before dependent simulation resumes;
- `committed`: terminal success; replay returns the stored result without applying effects again;
- `aborted`: terminal no-effect outcome with a reason; replay returns the same outcome.

Allowed transitions are `requested → validated → committed`, `requested → aborted`, `validated → committed`, and `validated → aborted`. Interruption may move a nonterminal record to `recovery_pending`, which must deterministically resolve to `committed` or `aborted`. Terminal states are immutable.

For a single-owner operation, the owner validates preconditions, applies the change once, and persists its terminal result at one logical commit boundary. For a multi-owner operation, all participants validate their own state and acknowledge the same transaction identity; the authoritative owner records the outcome and references each participant's committed result. A retry checks the owner's outcome before attempting another write. If a true single logical commit boundary cannot be guaranteed, the operation-specific design must define a recoverable prepare/commit protocol and failure tests before implementation; this generic contract does not mandate a distributed transaction framework.

An interrupted nonterminal operation follows its declared recovery policy. It must not be guessed successful, silently dropped, or allowed to duplicate source debit, destination credit, reservation release, custody transfer or domain consequences. The owner marks the operation committed only when all required participant results are reconciled; otherwise it remains recoverable and cannot be presented as complete.

This contract is Proposed and must be validated with replay and failure-injection tests before implementation claims. It does not alter the approved synchronous MVP save architecture or its payload.


### 11.3 Typed transaction record and operation-payload contract — PROPOSED

The common envelope in Ownership Matrix §5.9 is now given explicit logical types. This remains a design-level contract, not an approved database schema or a distributed transaction mandate.

**Shared scalar types**
- OpaqueId: non-empty stable ASCII token; no display labels, whitespace, array indices, timestamps or runtime object paths.
- Version: positive integer; version dimensions are never overloaded.
- WorldTime: signed 64-bit integer constrained to the supported non-negative simulation range.
- Quantity: finite positive decimal in the owning item's declared unit; quantity scale/rounding follows the authoritative item definition. Zero is represented by absence of a line/result, never a negative quantity.
- Digest: lowercase 64-character hexadecimal SHA-256 string.
- DomainToken / KindToken / PolicyToken: non-empty stable enumerated tokens from the versioned owning registry.

**TransactionRecordV1 field schema**

| Field | Type | Required / invariant |
|---|---|---|
| transaction_id | OpaqueId | Required; unique in idempotency_scope. |
| transaction_kind | KindToken | Required; resolves to exactly one operation-specific payload schema. |
| contract_version | Version | Required; version of this envelope. |
| owner_domain | DomainToken | Required; one authoritative writer for terminal state/result. |
| idempotency_scope | object {world_id: OpaqueId, owner_domain: DomainToken, scope_key: OpaqueId} | Required; scope_key is the operation-specific uniqueness boundary. |
| state | enum {requested, validated, recovery_pending, committed, aborted} | Required; only the owner advances it; terminal states immutable. |
| requested_world_time | WorldTime | Required; authoritative request time. |
| committed_world_time | WorldTime or null | Null until committed; required for committed state. |
| recovery_policy | PolicyToken | Required; resolves to one deterministic owner-defined policy. |
| source_ref | TypedPersistentRefV1 or null | Conditional; required when value/custody originates from a source. |
| destination_ref | TypedPersistentRefV1 or null | Conditional; required when value/custody is delivered or created at a destination. |
| input_refs | bounded array of TypedPersistentRefV1 | Required; empty array allowed. |
| output_refs | bounded array of TypedPersistentRefV1 | Required; empty until output exists. |
| participant_results | bounded array of ParticipantResultV1 | Required; one result per required owner participant; no duplicate participant domain. |
| result_ref | TypedPersistentRefV1 or null | Null before terminal result; required for committed/aborted state. |
| domain_payload | versioned operation-specific object | Required; schema selected by transaction_kind + contract_version; must not duplicate another domain's mutable state. |

TypedPersistentRefV1 fields: owner_domain (DomainToken), world_id (OpaqueId), record_kind (KindToken), record_id (OpaqueId), record_schema_version (Version), and optional definition_id (OpaqueId) plus definition_version (Version) where the referenced record is definition-backed. The full owner/world/record tuple must resolve exactly once.

ParticipantResultV1 fields: participant_domain (DomainToken), participant_transaction_id (OpaqueId), participant_state (enum {prepared, committed, rejected}), result_ref (TypedPersistentRefV1 or null), and result_digest (Digest or null). A participant may report committed only after its own durable write is complete. The transaction owner may mark the parent committed only after every required participant reports committed and reconciliation invariants pass.

**Operation-specific payload minimums**
- Item pickup/transfer: exact item definition/version, source lot/stack ref, positive quantity/unit, destination custody ref and reservation/transfer result.
- Consumption: exact item stack ref, quantity/unit, use-event ID, eligibility snapshot ref and one Survival effect ref; item decrement and effect result share the transaction identity.
- Harvest/production: plot/crop-cycle or animal-group ref, output claim ID, item definition/version, quantity/unit, destination owner/ref and source-cycle cursor.
- Craft/repair/construction: recipe/project/module definition/version, work-order/project ref, worker/station/tool refs, input reservation refs, progress basis, output claim ref and cancellation/recovery policy.
- Trade/shipment: shipment/manifest/line refs, exact source lots and quantities, carrier/journey refs, destination ref, reservation/release/delivery/return/loss participant results.
- Quest/event reward: quest/event instance + definition/version, outcome ID, stable reward-entry ID, exact source stock/output claim, destination custody/stock ref and applied-effect/transaction refs.
- Membership/support transition: community and character refs, transition kind, authority evidence ref, sleeping-slot/support refs, Economy participant result and prior-state version.

**Typed operation payload field sets (V1)**

Each transaction_kind resolves to exactly one payload type. Fields marked optional are present only when that operation variant uses them; unknown fields are rejected for the declared payload version.

| Payload type / transaction_kind | Required typed fields | Conditional typed fields / constraints |
|---|---|---|
| ItemTransferPayloadV1 / pickup, transfer | item_ref: TypedContentRefV1; source_ref: TypedPersistentRefV1; quantity: Quantity; unit_id: KindToken; destination_ref: TypedPersistentRefV1; custody_before: TypedPersistentRefV1; custody_after: TypedPersistentRefV1 | reservation_ref: TypedPersistentRefV1 when source reservation is used; custody_before and custody_after must identify different valid locations; one physical quantity is moved, not copied. |
| ConsumptionPayloadV1 / consume | item_ref: TypedContentRefV1; stack_ref: TypedPersistentRefV1; quantity: Quantity; unit_id: KindToken; use_event_id: OpaqueId; survival_effect_ref: TypedPersistentRefV1; actor_ref: TypedPersistentRefV1 | eligibility_snapshot_ref: TypedPersistentRefV1 when a durable eligibility record is required; one use_event_id maps to one item decrement and one effect result. |
| ProductionOutputPayloadV1 / harvest, animal_output | producer_ref: TypedPersistentRefV1; cycle_or_job_ref: TypedPersistentRefV1; output_claim_id: OpaqueId; item_ref: TypedContentRefV1; quantity: Quantity; unit_id: KindToken; destination_ref: TypedPersistentRefV1 | quality_state: KindToken or null when defined by the item/production profile; freshness_batch_id: OpaqueId when the output is perishable; destination owner is exactly Inventory or Economy/Storage. |
| WorkOrderPayloadV1 / craft, repair, construction | work_order_or_project_ref: TypedPersistentRefV1; definition_ref: TypedContentRefV1; worker_refs: bounded array of TypedPersistentRefV1; input_reservation_refs: bounded array of TypedPersistentRefV1; output_claim_id: OpaqueId; progress_basis: non-negative finite decimal; station_or_host_ref: TypedPersistentRefV1 | tool_refs: bounded array when required; interruption_reason: KindToken when interrupted; cancellation_policy: PolicyToken; module_ref: TypedContentRefV1 for module placement; output claim can be consumed once. |
| ShipmentPayloadV1 / dispatch, partial_delivery, return, loss | shipment_ref: TypedPersistentRefV1; manifest_ref: TypedPersistentRefV1; manifest_line_key: OpaqueId; item_ref: TypedContentRefV1; quantity: Quantity; unit_id: KindToken; source_ref: TypedPersistentRefV1; destination_ref: TypedPersistentRefV1; carrier_ref: TypedPersistentRefV1; journey_ref: TypedPersistentRefV1 | route_ref: TypedPersistentRefV1 when a route is committed; loss_cause_ref: TypedPersistentRefV1 for loss; one line portion cannot be delivered, returned or lost twice. |
| QuestRewardPayloadV1 / quest_reward, event_reward | content_instance_ref: TypedPersistentRefV1; content_definition_ref: TypedContentRefV1; outcome_id: OpaqueId; reward_entry_id: OpaqueId; source_claim_or_stock_ref: TypedPersistentRefV1; destination_ref: TypedPersistentRefV1; applied_effect_id: OpaqueId | production_owner_ref: TypedPersistentRefV1 when source is a production claim; physical reward requires exact source and destination; nonphysical effect uses its owner-specific effect reference and no fabricated item quantity. |
| MembershipTransitionPayloadV1 / membership, guest_host, support_handoff, departure | community_ref: TypedPersistentRefV1; character_ref: TypedPersistentRefV1; transition_kind: KindToken; authority_evidence_ref: TypedPersistentRefV1; prior_membership_version: Version; resulting_membership_version: Version | sleeping_slot_ref: TypedPersistentRefV1 when assignment changes; support_responsibility_ref: TypedPersistentRefV1 when supplier changes; economy_participant_ref: TypedPersistentRefV1 when support demand/stock accounting changes; resulting version must be exactly prior + 1 for a committed transition. |

**Type enforcement:** bounded arrays have owner-defined maximum counts and reject duplicates by their stable identity key; decimal fields reject NaN/infinity and values outside the referenced definition's unit/range; refs must resolve against the same world and exact owner/version tuple; null is allowed only where explicitly conditional. The transaction envelope's contract_version and payload schema version are validated independently. These proposed payloads do not define a general-purpose arbitrary JSON bag.

**Failure/recovery matrix — required future tests**

| Interruption point | Required persisted state | Restore/retry behavior | Forbidden outcome |
|---|---|---|---|
| Before request record | No transaction | Request may be issued normally | Inventing a transaction result |
| After requested, before validation | requested | Revalidate all preconditions or abort | Treat as accepted/committed |
| After validation/reservation, before participant commit | validated or recovery_pending | Owner releases or resumes exact reservations under same ID | Duplicate reservation or source debit |
| After one participant commits, before another | recovery_pending | Reconcile participant results; finish remaining participants or execute declared compensating recovery | Parent commit with missing participant; duplicate committed participant |
| After all participants commit, before parent terminal write | recovery_pending | Verify participant digests/results, then write one parent committed result | Reapply participant effects |
| After parent committed, before UI acknowledgement | committed | Retry returns stored result; UI refreshes from authoritative state | Reapply debit, credit, effect or reward |
| During abort/reservation release | recovery_pending | Resume deterministic release and persist aborted result | Both retained reservation and available quantity counted |
| Duplicate callback/replay after restore | committed or aborted | Return exact prior terminal result | Second effect or changed terminal outcome |
| Corrupt/missing required participant record | unresolved/rejected | Preserve source save; block dependent restore/activation and report owner/reference | Guess success or silently drop the participant |

The runtime suite must inject interruption at every row, replay each operation at least twice, and assert source/destination/custody/participant reconciliation plus unchanged terminal results. These are acceptance requirements, not execution evidence.

## 12. Scheduled events and background progress

Systems with time-based progress must persist their progress basis, not rely on wall-clock time unless explicitly designed.

Candidate state:
- event ID and type;
- owning system;
- scheduled world-time boundary;
- progress basis;
- dependency references;
- completion/commit status;
- cancellation/interruption state.

On load:
- overdue events are evaluated in a deterministic order;
- events execute once;
- invalid dependencies are handled explicitly;
- no event is replayed if its transaction already committed;
- long offline time does not advance the world unless the approved game design explicitly supports it.

The game is fully offline and single-player. Do not introduce real-time offline progression by implication.

## 13. User preferences and gameplay saves

Preferences and gameplay saves are separate.

Preferences may include:
- language;
- UI scale;
- input bindings;
- audio levels;
- accessibility settings;
- graphics options.

Gameplay saves include world/player/system state.

Rules:
- deleting a gameplay save must not automatically delete preferences;
- resetting preferences must not erase gameplay progress;
- corrupted preferences may fall back to safe defaults;
- settings schema versioning is separate from gameplay save schema;
- no cloud/account sync is assumed.

## 14. Data validation and corruption handling

Validate:
- required keys and types;
- numeric bounds and finite values;
- enum membership;
- string length and character constraints;
- collection count limits;
- ID format and uniqueness;
- reference existence;
- item custody uniqueness;
- knowledge holder-scope and holder-ID validity;
- unique acquisition-event application and provenance-reference integrity;
- supported knowledge-definition/version compatibility;
- separation of personal learned knowledge, institutional custody, faction reports/beliefs and world truth;
- resource quantity non-negativity;
- transaction state consistency;
- world/content version compatibility;
- payload size and nesting depth.

Do not trust serialized data merely because it was created by the game. It may be truncated, corrupted, manually edited or generated by an older build.

### 14.1 User-facing errors

Messages should explain:
- what could not be loaded;
- whether another valid generation is available;
- whether the original files were preserved;
- what safe next step exists.

Do not expose raw stack traces or internal object paths in normal UI. Preserve technical details in local logs for debugging.

### 14.2 Recovery data preservation

- Never silently overwrite the only valid generation.
- Preserve incompatible saves for diagnosis or future migration.
- Do not delete all generations after one parse failure.
- Make backup retention policy explicit.
- Test disk-full, permission failure and interrupted write behavior.

## 15. Save slots and user experience

A future full-game save interface may show:
- save slot label;
- world/player identity;
- playtime;
- last save time;
- game/content version;
- compatibility state;
- backup/recovery status.

The UI must not claim a save is safe until the save coordinator confirms successful write and validation.

Manual save, autosave and checkpoint policies are product/UX decisions that must be aligned with the approved game experience. Do not invent an autosave cadence here.

## 16. Performance and storage budgets

Persistence must be measured on the target hardware and with representative full-game state.

Measure:
- snapshot capture time;
- serialization time;
- write/flush/reopen/validation time;
- load parse and validation time;
- restore time by domain;
- payload size and generation count;
- peak memory during save/load;
- impact on frame pacing;
- disk usage over long sessions.

Optimization options, only after profiling:
- compact records;
- bounded history;
- stable references instead of duplicated definitions;
- domain-level dirty tracking;
- deferred non-critical derived cache rebuild;
- incremental capture into immutable snapshot records.

Do not add background threads or complex asynchronous save orchestration to MVP without evidence and an approved architecture change. The current MVP baseline is synchronous.

## 17. Security and offline integrity

- Saves are local user data; no account or network dependency is introduced.
- Validate paths and filenames; do not accept arbitrary path traversal from save data.
- Treat imported or modded content as untrusted.
- Do not execute code from a save file.
- Bound payload size and parsing work.
- Do not store secrets or credentials in save data.
- If mod support is later introduced, validate content manifests and compatibility before loading.
- Save checksums detect accidental corruption; they are not a cryptographic anti-cheat or security boundary.

## 18. Test strategy

### 18.1 Unit tests
- envelope validation;
- checksum calculation;
- schema validation;
- ID uniqueness;
- range validation;
- version compatibility;
- transaction idempotency;
- migration transformation;
- deterministic event ordering.

### 18.2 Integration tests
- snapshot capture from all registered owners;
- cross-domain reference validation;
- save generation write and reopen;
- restore order and owner activation;
- item custody reconciliation;
- settings/gameplay save separation;
- world identity and content compatibility.

### 18.3 Failure injection
- process termination during temp write;
- disk full;
- permission denied;
- truncated payload;
- checksum mismatch;
- missing required field;
- unknown version;
- duplicate IDs;
- missing content definition;
- interrupted migration;
- corrupted newest generation;
- multiple invalid generations.

### 18.4 Long-session tests
- repeated save/load cycles;
- large but valid world state;
- long event queue;
- many changed interactables;
- survivor/community state;
- long-running production/vehicle journeys;
- repeated update/migration paths.

### 18.5 Acceptance rules
- no partial restore;
- no item or entity duplication;
- no silent data loss;
- no replay of committed transactions;
- prior valid generation remains recoverable;
- incompatible content fails safely;
- target-machine save/load performance is measured and documented.

## 19. MVP 0.1 boundary

MVP 0.1 remains governed by MVP.md and the approved TECHNICAL_ARCHITECTURE.md:
- versioned JSON envelope;
- exact payload checksum;
- generation-based safe writes;
- two valid generations retained;
- validated restore;
- small MVP payload only;
- no full-game schema, migration framework or regional world persistence.

This document does not authorize:
- full city/chunk persistence;
- distant simulation state;
- community, faction or succession persistence;
- vehicle, agriculture or production persistence;
- broad mod compatibility;
- a new save format or schema migration in MVP.

## 20. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Multiple systems write the same field | Divergent saves | Ownership registry and single-writer rule |
| Save captures mid-transaction | Duplicated/lost state | Snapshot at consistent boundary |
| Runtime objects serialized | Fragile/corrupt saves | Explicit primitive records |
| Unknown version guessed | Silent corruption | Fail closed |
| Migration overwrites original | Irrecoverable loss | New generation and preserved source |
| Item custody duplicated | Exploits and economy breakage | Transaction identity and reconciliation |
| Save captures inconsistent clocks | World-state drift | One authoritative SimulationClock |
| Huge histories accumulate | Storage/performance failure | Bounded and compacted records |
| UI claims success too early | Player loses trust | Confirm only after validated write |
| Full-game design leaks into MVP | Scope expansion | Explicit MVP boundary |

## 21. Open design and technical tasks

Delegated work:
- create a persistence ownership registry for every implemented system;
- define stable ID format and uniqueness checks;
- define full-game content manifest/version strategy;
- map each specialist system's persistent fields;
- define transaction IDs for operations with duplication risk;
- create failure-injection harness;
- validate Windows file operation behavior;
- define backup retention and user-facing recovery UX;
- define save compatibility policy before Demo/Early Access;
- benchmark realistic full-game state sizes when such state exists.

Product Owner approval is required if a persistence proposal changes player-facing save behavior, deletes or invalidates existing progress, changes MVP scope or introduces a new platform/account/cloud dependency.

## 22. Definition of completion

This design is ready for implementation breakdown when:
- every persistent field has one owner;
- all systems provide capture, validation and restore contracts;
- content IDs and versions are stable;
- transaction and event replay rules are explicit;
- save generations and recovery behavior are tested;
- migration is version-specific and non-destructive;
- cross-domain consistency checks are executable;
- target-machine performance and storage budgets are measured.

Document completion is not implementation, save reliability certification or approval of a new save schema.

---

## Appendix A — Persistent identity coverage and cross-domain restore gates — PROPOSED

The restore contract must preserve the following distinctions and dependencies in addition to the registry in §4:

- Character and community: restore character identity and evidence-backed availability separately from health/death authority, then reconcile membership, guest-host obligations, sleeping-slot assignments and supply responsibility through their stable transition references. A missing character reference is not evidence of death; a deceased roster state must resolve to the committed Health outcome.
- Vehicles and shipments: restore vehicle instance/definition identity, then journey and route state, cargo manifest and occupant assignments. Inventory restores physical carried/in-transit cargo quantity and custody; Economy/Storage restores site stock, reservations and source/destination accounting; Logistics restores journey/shipment lifecycle and custody-transition provenance. A local journey and an abstract regional journey cannot both advance the same journey_id.
- Agriculture and production: restore plot instance, crop definition and crop-cycle identity separately; validate animal-group identity and production progress; reconcile each harvest/animal output claim to one committed destination stock transaction. Loading must not re-run harvest, feeding, collection or processing.
- Food freshness: restore Economy/Storage's single food-batch freshness record and elapsed-exposure accumulator before dependent carried-food references; Inventory then restores physical quantity/custody and resolves its batch reference. No transfer or restore step restarts exposure.
- District and generation: validate world ID, seed, scenario, generator/content versions, district definition/instance and authored/generated placement references before enabling regional activity. A changed generator cannot silently recreate or relocate a persisted instance.
- Transaction integrity: all required owner, source, destination, definition/version and custody references validate before live mutation. A failed restore preserves the source generation and does not partially apply dependent state. Optional presentation or rumor references may be skipped only under their declared deterministic policy.
- Knowledge and institutional records: restore character-held learned procedural knowledge under Character/Progression, personal episodic memory/belief under Character/Social, institutional source-record custody/access under Community/Faction (and physical item custody under Inventory), faction reports/beliefs under Community/Faction, and world/quest truth under Narrative/World. Do not serialize these distinct records as one generic KnowledgeState. Validate exact character holder IDs, knowledge definition/version, acquisition-event identity, provenance references and any required source record before dependent tasks resume. Character/Progression restores its owner-scoped learning-event cursor/deduplication reference with SkillState so old events cannot be replayed into new progress. Do not grant knowledge to all community members during restore, replay teaching/study as new acquisition, or convert faction reports into personal procedural competence. Missing required references fail closed; optional presentation-only history may be skipped only under its declared policy.
- Formal teaching sessions: restore the session identity/version and assignment/lifecycle under the initiating task owner (normally Community/Faction for delegated teaching); restore named instructor/learner references, subject definition/version and owner-issued reservations. Character/Progression separately restores each learner's valid completed progress and acquisition outcome. Before resuming a nonterminal session, revalidate participant availability/eligibility, location/access and required resources. Completed learner acquisition results remain independently committed and idempotent; restore must not replay teaching, award an outcome for an interrupted segment, or revoke one learner's valid result because another learner failed. Release or reconcile unused reservations through their owning systems before dependent work resumes.

These are proposed full-game restore requirements. The approved MVP envelope, payload, synchronous behavior and restore order remain unchanged; this section does not authorize migrations or implementation.

### A.1 Shipment and manifest restore reconciliation — PROPOSED

A shipment is not restorable as complete merely because its Logistics header parses. Before dependent travel resumes, restore validation must resolve:
- the shipment's world-scoped identity and record-schema version;
- one source and destination reference, carrier and optional active journey/route tuple;
- every stable manifest-line key, item definition/version, declared quantity/unit and required condition/batch provenance;
- the exact source reservation/release transaction references and current Inventory in-transit custody;
- every committed delivery, return or loss transaction and its participant result references.

Manifest quantities are not independently restored as physical stock. Economy/Storage restores authoritative site stock/reservations/debits/credits; Inventory restores physical stack quantity/custody; Logistics reconstructs shipment and manifest lifecycle from its durable transaction references. Reconcile declared quantity against unreserved, reserved, in-transit, delivered, returned and lost portions before enabling movement or delivery. A mismatch, duplicate custody reference, missing required source/destination or unsupported item definition/version fails closed without partial live mutation.

A nonterminal shipment transaction in recovery_pending must resolve under Matrix §5.9 before the journey advances. Loading must not re-run dispatch, delivery, return or loss, and must not create a second cargo quantity. This is a Proposed full-product restore gate; it does not alter the approved MVP save envelope, restore order or authorize migrations.
