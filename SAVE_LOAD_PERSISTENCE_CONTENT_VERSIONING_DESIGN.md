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
| SimulationClock | authoritative world time, calendar projections and time-scale mode | session metadata, subsystem-local clocks |
| World identity | world ID, seed, authored-world/content compatibility | mutable district stock or building state |
| World/District | district instances and aggregate world deltas | local building/interactable state |
| Building | building instances, doors/interactables, destruction and installed structural modules | player inventory, route graph |
| Navigation | route graph/discovery and route access projections | physical blocker facts owned by Building/Environment/Threat |
| Player Character | player identity/customization and transform | community stock or shared knowledge |
| Survival/Health | needs, health, injuries, infection/exposure and treatment state when implemented | UI meter values, character skill |
| Inventory | carried item stacks, quantity, condition and player custody | site stock and static item definitions |
| Content Catalog | immutable item/building/recipe/skill/quest definitions and versions | mutable runtime stock/state |
| Economy/Storage | site stock, reservations, transfers, spoilage and transaction ledger | carried inventory or crop/animal process state |
| Combat | validated attack/hit event results and transient combat resolution where needed | durable health/injury state |
| Zombie AI | active encounter state and bounded sensory memory | audio playback voices or player transform without direct perception |
| Gameplay stimuli | only long-lived source-positioned stimuli if required by a persistent consequence | audio mix/playback state |
| Environment | weather state and local environmental conditions | exposure accumulation and health effects |
| Character/Progression | personal skills, traits and learned knowledge | community-wide institutional records |
| Character/Social | individual relationships, personal memory, belief, absence and death state | rumor source chain or shared community policy |
| Community/Faction | membership, leadership, policies, assignments, shared obligations and institutional knowledge | individual needs, inventory, private memory or skill |
| Crafting | recipe/work-order identity, progress and completion request | material stock/reservation ledger |
| Construction | site work order, labor/progress and completion request | installed building structure or material stock |
| Agriculture/Husbandry | crop/animal process state, care and growth basis | harvested food stock quantity |
| Vehicle | vehicle instance, condition, tank fuel, seats and operational state | source fuel stock or cargo item identity |
| Logistics | journey state and in-transit cargo custody transitions | duplicate cargo quantity or vehicle mechanical state |
| Narrative | quest/event lifecycle, authored story facts, evidence and rumor source provenance | character belief/knowledge or world-system facts |
| Preferences | UI/input/audio/language/accessibility settings | gameplay world state |

### 4.1 Single-writer rule

A system may expose read-only projections to other systems. Those consumers must not write back the same persistent fact.

Examples:
- UI displays Hunger; Survival owns Hunger.
- A farm creates a harvest transaction; Economy owns the resulting food stock.
- A vehicle carries cargo; Inventory/Economy owns the physical item stack and source/destination stock, while Logistics owns the in-transit journey/custody transition. The cargo is counted in one location only.
- A quest panel displays objective state; Narrative owns quest progression.
- A zombie audio cue is not persisted as an active voice; the source gameplay system emits the stimulus, Zombie AI owns the encounter/clue state, and Audio owns playback only.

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
- full-game `world_clock_snapshot` owned by SimulationClock: authoritative absolute in-game tick/time, `world_year_index`, `world_day_of_year`, season ID and `days_since_collapse`; calendar fields must be validated against the same clock basis and must not advance independently.
- full-game inventory stack records: `item_def_id`, measured/discrete quantity, condition where applicable, `freshness_batch_id` where applicable, custody owner and reservation state. The canonical Economy/Storage batch record owns freshness age/expiry, food/water safety state and contamination profile; inventory stores only its batch reference. Item definitions, weights and food-group tags remain in the versioned content manifest and are not duplicated in each save record.
- full-game route state: stable `route_def_id` and `route_instance_id`, access state per travel mode, current causal blocker/hazard ID, state version and last authoritative update. Static route definitions remain in the content manifest; only mutable route state is saved.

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
- Inventory/resource transactions carry a stable transaction ID and one owning domain. Crafting, trade, quest transfers, crop harvest, animal production, treatment consumption, vehicle refuel and dismantling must commit atomically and apply exactly once across save/load/retry.

### 6.4 Snapshot manifest

A future full-game snapshot may contain domain sections with:
- section schema version;
- owner/system ID;
- record count;
- required/optional classification;
- content references;
- validation status.

The manifest must not replace whole-payload integrity verification unless a separately approved format design proves the need.
**Proposed full-game domain snapshot manifest:** the following table defines what each owner contributes to a full-game snapshot. It is a design contract only; it does not alter the approved MVP payload.

| Domain owner | Durable records included | Explicitly excluded / derived |
|---|---|---|
| SimulationClock | absolute world tick/time, `world_year_index`, `world_day_of_year`, season projection, `days_since_collapse`, approved time-scale state | UI clock formatting; duplicate subsystem timers |
| Environment | current/forecast weather state needed for continuity, local temperature/exposure inputs, persistent environmental changes | derived lighting, sky rendering, particle/weather visuals |
| Inventory | player-carried stacks, item definition/version, quantity, condition, custody reference, freshness batch reference, reservations | static item definitions, item weight calculation, duplicated batch quality |
| Economy/Storage | site stock, storage capacity state, batch freshness/safety, contamination profile, reservations, transfers, trade/obligation ledger and transaction IDs | duplicated carried inventory; speculative incoming stock not yet delivered |
| Survival/Health | Hunger, Thirst, Fatigue, Health, exposure, injuries, bite wounds, infection case/state, capability penalties | treatment job scheduling and medical queue ownership |
| Medical | treatment case IDs, job/progress/deadline, provider/station assignment, capacity/queue state, consumed-item transaction reference | duplicate Health/infection state or duplicate treatment effects |
| Character | player/NPC runtime identity, durable needs/health references, skill values/bands, personal knowledge/provenance, relationship links, absence/death state and authored-character ID reference | localized display names, duplicate faction policy or institutional knowledge |
| Community/Faction | membership, leadership legitimacy, policies, work assignments, community obligations, shared decisions and succession authority | individual inventory/needs/health; display-only faction reputation |
| Narrative/Quest | scenario identity, quest/objective state, actor/location references, durable world-fact evidence, deadlines and ending-relevant facts | character belief/knowledge duplicated outside its owner; hidden global ending score |
| Building/World | building/interior instance IDs, durable door/window/interactable states, authored structural deltas and ownership/access state | static meshes/scenes, derived room graph and non-persistent decoration |
| Construction | construction site/module IDs, placement, work progress, structural change and reserved material transaction IDs | duplicate building definition or second copy of consumed materials |
| Navigation/World | route definition/instance IDs, access state per travel mode, persistent blockers, discovery state, cause ID and version | derived navmesh/path caches |
| Zombie/AI | active zombie runtime IDs, durable damage/capability state, current bounded behavior state and last-known stimulus memory where persistence is required | per-frame steering, animation pose, transient perception cache, quota-based population spawning |
| Combat | only committed attack/action outcomes or unresolved transaction identity when required for deterministic recovery | animation phase, aim interpolation, hitbox frame cache and other transient combat presentation |
| Vehicle/Logistics | vehicle instance ID, condition/subsystem state, fuel quantity, cargo custody, passenger seats, journey/abstract travel state and route references | duplicate cargo stock, rendered vehicle transforms when reconstructible from durable placement |
| Agriculture | crop plot IDs, planted crop/seed batch, growth basis, care/work assignment, animal-group state and next production due time | duplicate harvest inventory; per-frame plant animation |
| Crafting/Production | recipe definition/version reference, work order, progress, reserved inputs, required tools/facility and output transaction ID | duplicate item definitions or a second copy of reserved/consumed stock |
| Audio/Presentation | durable source stimulus ID only when it changes world knowledge or a persistent event | playback cursor, active voice, mixer state, transient sound emitter |
| UI/Accessibility | user preferences in a separate profile/settings record: input mapping, language, subtitles, text scale and accessibility options | world gameplay state and narrative facts |

Every saved record must declare its owner and stable identity. Cross-domain references are validated before restore; derived state is rebuilt only after authoritative records are accepted. Optional domain sections are not silently discarded: their compatibility and safe-default behavior must be explicit and tested before release.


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
- restore player and inventory;
- restore survivors/communities and their ownership relations;
- restore active threats and vehicles as applicable;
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

### 9.4 Deleted or retired content

A future content removal policy may:
- reject incompatible saves;
- provide an explicit migration;
- retain a compatibility definition;
- map a retired ID to a documented successor only when semantically valid.

Never silently replace a missing weapon, survivor, building or quest with an unrelated object.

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
