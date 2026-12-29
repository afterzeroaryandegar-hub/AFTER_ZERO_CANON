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
| SimulationClock | absolute world tick/time, `world_year_index`, `world_day_of_year`, season projection, `days_since_collapse`, approved time-scale mode | UI clock formatting; duplicate subsystem timers |
| World Identity | world ID, seed, generator/content compatibility version references | mutable district, building or stock state |
| World/District | district instance IDs and durable aggregate world deltas | local building/interactable state or site stock |
| Environment | current/forecast weather state needed for continuity, local environmental conditions and persistent environmental changes | derived lighting, sky rendering, particle/weather visuals; exposure/health effects owned by Survival/Health |
| Building | building/interior instance IDs, durable door/window/interactable states, installed modules, ownership/access and final structural integrity/deltas | static meshes/scenes, derived room graph and non-persistent decoration |
| Navigation | route definition/instance IDs, route discovery, travel-mode availability, access projection, version and causal blocker references | physical blocker state (saved by Building/Environment/Threat owner); derived navmesh/path caches |
| Player Character | player runtime identity, authored player template reference, customization and transform | personal skill/knowledge, health/needs or community state duplicated from their owners |
| Survival/Health | Hunger, Thirst, Fatigue, Health, exposure, injuries, bite wounds, infection case/state and committed capability penalties | treatment job scheduling, provider/station assignment and medical queue ownership |
| Medical | treatment job IDs/progress/deadlines, provider/station assignment, capacity/queue state and consumed-item transaction references | duplicate Health/infection case state or duplicate treatment effects |
| Inventory | player-carried stack IDs, item definition/version reference, quantity, condition, custody and freshness-batch references | static item definitions, site stock, batch quality ownership or duplicate reservations; reservation references only |
| Economy/Storage | site stock, storage capacity state, batch freshness/safety, contamination profile, stock reservations, transfers, trade transactions and transaction IDs | duplicated carried inventory; community agreement/obligation ownership; speculative incoming stock not yet delivered |
| Combat | committed attack/action outcomes or unresolved transaction identity required for deterministic recovery | durable health/injury state, animation phase, aim interpolation, hitbox frame cache and transient presentation |
| Zombie AI | active zombie runtime IDs, durable damage/capability state, current bounded behavior state and last-known stimulus memory where persistence is required | per-frame steering, animation pose, transient perception cache, quota-based population spawning |
| Gameplay stimuli (source owner) | source-system stimulus ID only when it creates a persistent world consequence or durable knowledge clue | transient one-shot sound events that have no persistent consequence; audio playback state |
| Audio presentation | no transient playback state; only user audio preferences in Preferences | playback cursor, active voice, mixer state and transient sound emitter |
| Character/Progression | personal skill values/bands, personal knowledge acquisition records/provenance, training progress and character template references | institutional knowledge/claims, private belief or community policy |
| Character/Social | individual relationships, personal memory/belief, absence/death and succession eligibility references | institutional agreements, shared knowledge or duplicate skill values |
| Community/Faction | membership, leadership legitimacy, policies, assignments, shared obligations/agreements, institutional knowledge and claims, succession authority | individual inventory/needs/health, private memory or personal skill |
| Crafting | recipe definition/version reference, work order, progress and completion/output request | material stock/reservation ownership; reservation references only |
| Construction | construction site/work-order IDs, placement request, work progress and completion request | final installed building structure (Building owns it) or material stock (Economy owns it) |
| Agriculture/Husbandry | crop plot IDs, planted crop/seed batch, growth/care/work basis, animal-group state and next production due time; harvest transaction request | duplicate harvest inventory or site food stock; per-frame plant/animal animation |
| Vehicle | vehicle instance ID, condition/subsystem state, tank fuel, seats and operational state | cargo item quantity/custody or journey state |
| Logistics | journey/abstract travel state, route assignment and in-transit cargo custody transitions | duplicate cargo quantity or vehicle mechanical/fuel-tank state |
| Narrative/Quest | scenario identity, quest/event lifecycle, objective state, authored story facts, evidence references, deadlines and ending-relevant fact references | character belief/knowledge, institutional claim or source-system world facts duplicated outside their owner |
| Content Catalog | content manifest ID/digest and definition/version references required for compatibility | copying immutable item/building/recipe/skill/quest definitions into mutable world state |
| Preferences | user input mapping, language, subtitles, text scale, accessibility, audio and display options in a separate profile | gameplay world state and narrative facts |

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
