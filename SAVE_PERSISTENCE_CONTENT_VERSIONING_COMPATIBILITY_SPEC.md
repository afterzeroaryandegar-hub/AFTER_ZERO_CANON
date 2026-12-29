# AFTER ZERO — Save Persistence, Content Versioning & Compatibility Specification

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: approved `GDD.md`, `DECISIONS.md`, `MVP.md`, and current `TECHNICAL_ARCHITECTURE.md`.
- Related references: `P0_EXECUTION_PLAN.md`, QA/Test Strategy, Item/Resource Catalog, Building/Interior, World Simulation, Player Survival, Combat, Zombie AI, Economy, Crafting, Vehicles, Community, Narrative and Legacy specifications.
- Purpose: establish cross-system persistence ownership, stable identity, save transaction boundaries, restore ordering, content compatibility, migration governance and failure recovery.
- Scope: full-product conceptual persistence contracts with a strict MVP 0.1 implementation boundary.
- MVP boundary: this document does **not** replace or expand the approved MVP save requirements or the approved P0 architecture. Only state required by MVP 0.1 may be implemented in the current slice.
- This document is a proposed cross-system contract. It is not implementation evidence, a save-format approval, or authorization to modify existing save data/schema.

## 1. Purpose and core principle

AFTER ZERO is a persistent offline world. The player expects meaningful changes to survive saving, quitting and restoring: consumed resources remain consumed, opened routes remain changed, searched containers do not refill, and the world does not duplicate actors or events.

Persistence must preserve authoritative gameplay state while avoiding serialization of transient presentation, runtime caches or derived data. Every system must know which data it owns, when it may mutate it, and how its state participates in an atomic save and deterministic restore.

The central rule is:

**Persist authoritative facts and committed changes; reconstruct derived state; never let two systems own the same fact.**

## 2. Authority and constraints

### 2.1 Authority order

1. Approved product scope and decisions: `GDD.md`, `DECISIONS.md`, `MVP.md`.
2. Approved current technical architecture: `TECHNICAL_ARCHITECTURE.md`.
3. P0 execution and acceptance evidence: `P0_EXECUTION_PLAN.md`.
4. Proposed cross-system contract in this document.
5. Individual proposed system specifications and content schemas.

Where this document conflicts with current approved technical architecture, the architecture remains authoritative for current P0 implementation. Any future architecture change must be reviewed and approved through the project's delegated technical authority or Product Owner as appropriate.

### 2.2 Product constraints

- Single-player and fully offline in current production scope.
- Windows PC is the current target.
- Godot 4.8 Stable, Compatibility Renderer and GDScript are the approved technology baseline for MVP/P0.
- Saves must be local; no account, cloud, server or online service is required.
- Save/load reliability is a product acceptance requirement.
- Full-game world complexity must not be implemented in MVP merely because this document describes future contracts.

### 2.3 Non-goals

This specification does not:
- select a new save serialization format or replace the architecture's current format;
- approve a save schema version number;
- authorize migrations of existing user saves;
- add cloud synchronization, multiplayer rollback or server authority;
- require every transient entity to be saved individually;
- require every visual or audio detail to be persisted;
- authorize new MVP gameplay systems;
- claim that any proposed system state is already implemented.

## 3. Persistence principles

1. **Single ownership:** one system owns each authoritative fact.
2. **Stable identity:** persistent entities and content definitions use stable IDs, not runtime node paths.
3. **Versioned definitions:** a save resolves the exact content definition/version or uses an explicit tested migration.
4. **Atomicity:** a save is either committed as a complete valid snapshot or rejected; partial snapshots are never treated as success.
5. **Deterministic restoration:** equivalent save data and compatible content restore equivalent gameplay state.
6. **Idempotence:** repeating restore or transaction recovery must not duplicate effects, items, events or entities.
7. **Fail closed:** corrupted or incompatible data must not be silently accepted as valid state.
8. **Recoverability:** retain a safe fallback where the approved save architecture permits it.
9. **Minimal state:** persist only what is needed to reproduce authoritative facts.
10. **Derived reconstruction:** navigation, visibility, audio presentation, UI and other caches are rebuilt from authoritative state.
11. **Offline correctness:** time and progression semantics must be explicit; do not assume an online clock.
12. **Testability:** every persisted field has a validation rule and an owner.

## 4. State classification

Every candidate field must be classified before implementation.

| Class | Meaning | Persistence rule |
|---|---|---|
| Authoritative durable state | A committed gameplay fact | Persist |
| Authoritative session state | A fact required to resume an active session | Persist if the save contract requires it |
| Derived state | Computed from other saved facts | Recompute |
| Transient presentation | Animation, UI, camera fade, particles | Do not persist |
| Runtime cache | Navigation cache, loaded resource cache, lookup index | Rebuild |
| Diagnostic state | Logs, profiling counters, debug overlays | Do not persist in normal saves |
| Content definition | Static authored data | Reference by stable ID/version |
| Historical record | Event/knowledge history needed for gameplay/narrative | Persist according to retention policy |

### 4.1 Classification questions

For every field ask:
- Can it be deterministically reconstructed?
- Does changing it represent a meaningful world/player action?
- Is it owned by exactly one system?
- Is it required after process exit?
- Does it need history, or only current state?
- Is it safe to derive from a timestamp?
- What happens if its definition is missing?
- How will it be validated and migrated?

## 5. Identity model

### 5.1 Stable IDs

Persistent records should use stable domain IDs such as:
- world ID and world seed;
- character ID;
- building instance ID;
- zombie/entity ID where persistence is required;
- item instance ID where stack identity is required;
- container/fixture ID;
- quest/event ID;
- faction/community ID;
- definition ID and definition version.

Runtime instance IDs, node paths, scene-tree order, memory addresses and display names are not persistent identity.

### 5.2 Identity lifecycle

- IDs are never recycled for a different entity or definition.
- A deleted entity may leave a tombstone when needed to prevent resurrection from stale references.
- Tombstones must have bounded retention and a clear owner.
- Entity recreation requires a new identity unless a deterministic restore explicitly rehydrates the same entity.
- Content definition version is separate from save schema version.
- World seed and generation revision are separate from content catalog revision.

### 5.3 References

Every cross-system reference must identify:
- reference type;
- stable ID;
- expected definition/schema version where relevant;
- required/optional status;
- failure behavior.

A dangling optional reference may be skipped with a diagnostic. A missing critical reference must fail the affected restore transaction safely.

## 6. Ownership matrix

| Domain | Authoritative owner | Persisted facts (candidate) | Derived/rebuilt facts |
|---|---|---|---|
| Session | Session Controller | session identity and required resume metadata | active scene tree |
| Player | Player/Character | identity, transform/checkpoint, durable state, equipment references | camera pose, animation |
| Survival | Survival | hunger/thirst/fatigue/exposure state as required, treatment records | HUD bars, warning presentation |
| Health/Injury | Health/Medical | injuries, treatment status, infection state when in full game | derived movement/animation modifiers |
| Inventory | Inventory | item IDs, quantities, condition, custody, reservations | UI sorting and item icons |
| World | World | seed, generation revision, persistent world changes | static geometry and deterministic placement |
| Buildings | Building Content | door/window/fixture/destruction deltas | meshes, occlusion, local nav cache |
| Containers/Loot | Loot/Inventory | depletion, search completion, committed contents | container visual state |
| Zombies | Zombie/World Simulation | only entities/state required by simulation tier | animation, perception query cache |
| Survivors | Character/Community | identity, role, location, condition, relationships/skills where required | portrait, presentation state |
| Factions/Communities | Community Simulation | leadership, resources, commitments, relations | dashboards and derived summaries |
| Economy | Economy | committed stocks, transfers, prices only if authoritative | market UI and derived scarcity indicators |
| Crafting/Construction | Work Order System | job identity, committed inputs, progress and outputs | progress bars, animation |
| Vehicles | Vehicle System | identity, condition, fuel, location and cargo | wheel/engine presentation |
| Quests/Narrative | Quest/Knowledge | quest state, choices, acquired facts, event history needed later | journal formatting |
| Environment | Environment | durable time/season/weather state if required | current sky, particles and lighting |
| Audio | Audio/Perception | only gameplay-relevant noise/world state if it persists | audio playback/mix state |
| UI/Settings | Settings | user preferences in a separate settings store where appropriate | active widget state |

This table is a proposed ownership map. It must be reconciled with actual code module contracts before implementation.

## 7. Save envelope and snapshot model

### 7.1 Envelope concept

A save envelope should identify the snapshot and the compatibility context before domain payloads are interpreted.

```text
SaveEnvelope
  format_identifier
  save_schema_version
  application_build_id
  content_catalog_revision
  world_id
  world_seed
  world_generation_revision
  snapshot_id
  snapshot_sequence
  save_timestamp
  integrity_metadata
  domain_payload_manifest[]
```

The fields above are conceptual. Exact encoding, field names and cryptographic/checksum choices remain governed by the approved technical architecture and future implementation review.

### 7.2 Snapshot consistency

A snapshot must represent one coherent committed world state. It must not combine:
- inventory after a transfer with storage before that transfer;
- a consumed item with an uncommitted effect;
- a completed work order with uncommitted output;
- a destroyed door with stale collision/access state;
- a dead character with active assignments that assume the character is alive.

### 7.3 Save boundary

A save request should:
1. enter a controlled save boundary;
2. finish or safely record in-flight authoritative transactions;
3. capture a consistent snapshot from owning systems;
4. validate required references and invariants;
5. write to a temporary target;
6. flush and verify the written data according to the implementation contract;
7. atomically promote the verified snapshot;
8. update backup/manifest metadata;
9. report success only after the commit is confirmed.

The game must not report success before the save is durably committed.

## 8. Atomicity and transaction integration

### 8.1 Gameplay transaction

Any action that moves or consumes a resource must be atomic across its participating owners.

Examples:
- consume food and apply hunger restoration;
- transfer an item from world container to player inventory;
- trade an item for another item or service;
- reserve recipe materials;
- complete a crafting output;
- consume medicine and begin/complete treatment;
- move cargo between vehicle and storage.

### 8.2 Transaction record

A conceptual transaction may include:
- transaction ID;
- source and destination references;
- item/resource IDs and quantities;
- owning system;
- precondition revision;
- intended state change;
- commit state;
- idempotency key.

Exact implementation may use a journal, event queue or another architecture-approved mechanism. This document does not mandate a specific pattern.

### 8.3 Failure behavior

- If preconditions fail, no state changes.
- If commit fails before completion, restore the previous valid state.
- If the process stops during commit, recovery must determine whether the transaction was committed exactly once.
- A retry must reuse the same idempotency identity or otherwise prove that it cannot duplicate the effect.
- UI feedback must reflect the final authoritative result, not an optimistic assumption.

## 9. Restore pipeline

Restore must follow dependency order rather than arbitrary scene or file order.

### 9.1 Proposed phases

1. **Envelope validation:** identify format, schema, build and content context.
2. **Integrity validation:** verify snapshot completeness and integrity metadata.
3. **Compatibility resolution:** resolve schema/content versions and required migrations.
4. **World identity:** validate world ID, seed and generation revision.
5. **Static content:** load required definitions and authored base structure.
6. **Core actors:** restore player and other required persistent identities.
7. **Authoritative domain state:** apply survival, inventory, health, building, loot and other durable deltas.
8. **Cross-domain reconciliation:** resolve custody, reservations, assignments, work orders and references.
9. **Derived reconstruction:** rebuild navigation, visibility, AI query caches, audio portal state and UI summaries.
10. **Invariant validation:** ensure no duplicate IDs, invalid references or impossible states remain.
11. **Session activation:** enable gameplay only after the required state is coherent.

### 9.2 Restore must be idempotent

Applying the same snapshot twice must not:
- duplicate items or actors;
- replay consumable effects;
- emit old sound events as new gameplay noise;
- re-award quest rewards;
- restart completed work orders;
- refill searched containers;
- reapply damage or healing;
- advance time twice.

### 9.3 Player placement recovery

If the saved player transform is invalid because of a content compatibility issue:
- do not spawn inside collision or outside the world;
- attempt a deterministic safe recovery anchor only if the save/level contract defines one;
- record a recoverable diagnostic;
- do not silently alter quest or world state to make placement possible.

## 10. Backup, corruption and recovery

### 10.1 Recovery goals

A corrupt newest snapshot must not destroy every recoverable save. The implementation should retain a validated fallback according to the approved architecture.

### 10.2 Recovery order

1. Validate the newest committed snapshot.
2. If invalid, preserve it for diagnostics and try the latest verified backup.
3. Validate backup envelope, integrity and compatibility.
4. Restore only a complete valid snapshot.
5. Clearly report that a backup was used and identify possible lost progress.
6. Never merge arbitrary fields from incompatible snapshots unless a formally tested recovery procedure defines that merge.

### 10.3 Corruption behavior

- Never treat parse success as proof of semantic validity.
- Validate ranges, IDs, references, versions and cross-domain invariants.
- Do not overwrite the only valid backup with a corrupt candidate.
- A failed save must not delete the last known-good snapshot.
- Diagnostics must avoid exposing secrets or unrelated personal files.

## 11. Schema and content versioning

Three version dimensions must remain distinct:

| Version | What changes it | Purpose |
|---|---|---|
| Save schema version | Serialization/structural contract change | Read and migrate stored data |
| Content definition version | Meaning/behavior of a specific content definition | Resolve item/building/character/etc. meaning |
| World generation revision | Generation algorithm or authored placement contract | Reproduce and validate world identity |

An application build number is useful for diagnostics but does not replace these versions.

### 11.1 Migration policy

Every migration must define:
- source schema/content version;
- target version;
- deterministic transformation;
- affected fields and IDs;
- preservation and defaulting rules;
- failure behavior;
- backup/rollback behavior;
- representative old-save fixtures;
- idempotency and regression tests.

No migration may silently reinterpret an item, building, character or quest ID.

### 11.2 Optional versus required fields

- Optional additions may be defaulted only when the default preserves intended semantics.
- Missing required fields must fail the affected restore safely.
- Unknown fields may be retained or ignored only according to an explicit compatibility policy.
- Unknown enum values must not be mapped to a convenient but semantically different state.

### 11.3 Versioned tombstones

Where a deletion must be remembered to prevent stale content from reappearing, use a bounded, versioned tombstone record. Tombstones are not a blanket substitute for proper migration and must not introduce unbounded save growth.

## 12. Content catalog compatibility

Every persistent content reference must resolve against the save's content context.

Examples:
- item ID + definition version;
- building instance ID + building definition/version;
- character ID + character archetype/content revision;
- quest/event ID + definition version;
- skill/knowledge ID + definition version.

### 12.1 Missing content

If a referenced definition is missing:
- preserve the unresolved record where possible;
- distinguish optional content from required progression content;
- do not substitute a random asset or behavior;
- provide a diagnostic and a safe recovery path;
- prevent the missing definition from corrupting unrelated domains.

### 12.2 Removed content

Removing content from a future build requires:
- deprecation period where practical;
- explicit old/new mapping or inert fallback;
- migration tests;
- quest and inventory compatibility review;
- a decision about whether existing instances remain usable.

### 12.3 Cosmetic replacement

A mesh, icon, material or audio asset may change without changing persistent gameplay identity if its semantics and required references remain compatible. Presentation asset IDs should be separable from gameplay IDs.

## 13. Time, offline progression and deterministic simulation

The game is fully offline. It must not rely on a server clock or network time for save correctness.

- World time is an authoritative game-domain value.
- Save timestamps are diagnostic/ordering metadata, not a substitute for simulation time.
- Offline elapsed-time progression must be explicitly designed per system; do not assume every timer advances while the process is closed.
- Systems that do advance offline must define bounded catch-up, maximum elapsed interval and deterministic update order.
- Systems that pause offline must restore without hidden elapsed effects.
- Randomness must use stable, domain-specific RNG state where future outcomes depend on it.
- Restore must not consume RNG values merely by rebuilding presentation or loading scenes.
- Replaying an already committed event must not reapply its gameplay effect.

## 14. Event history and event queues

Not every event needs a permanent log. Persist an event when it is required to:
- reproduce future deterministic behavior;
- preserve quest/narrative knowledge;
- prevent duplicate processing;
- maintain a pending scheduled action;
- explain a durable world change.

Transient UI, animation and audio playback events should not be persisted as pending gameplay facts.

A persistent event record should have:
- stable event ID;
- event type and version;
- owner;
- world time;
- source/target references;
- committed/pending status;
- idempotency identity;
- payload validation.

Event queues must define ordering, duplicate suppression, expiry and failure behavior.

## 15. Per-system persistence contracts

### 15.1 Player and survival

Persist only authoritative values required to continue the session. UI bars, warning animations and derived modifiers are rebuilt. Survival restoration must not reapply consumption or damage as if time advanced during loading.

### 15.2 Inventory and economy

Persist item identity/version, quantity, applicable condition/provenance and custody. Economy aggregates must reconcile with local stocks without double-counting. Trade/transfer transactions must be exactly-once.

### 15.3 Buildings and world changes

Persist meaningful deltas such as searched containers, changed doors, selected fixture states and permitted destruction. Do not serialize static geometry or camera occlusion fades. Rebuild local collision/navigation from authoritative structural state.

### 15.4 Zombies and other actors

Persist only the level of detail required by active/near/inactive simulation contracts. Do not serialize every transient animation or perception query. Actor identity and durable state must remain consistent when switching simulation tiers.

### 15.5 Survivors, factions and legacy

Persist identities, meaningful relationships, role assignments, health/condition, skills/knowledge where implemented, leadership, community stocks and historical records required by legacy. Inactive populations may use aggregate state where the simulation contract permits it.

### 15.6 Work orders, crafting and construction

Persist job identity, committed inputs, progress state, responsible actors, required facility and output commitment. A job must not consume inputs twice or produce duplicate outputs after restore.

### 15.7 Vehicles

Persist vehicle identity, location, condition, fuel, cargo custody and other durable changes. Rebuild wheel/engine presentation and navigation caches. A vehicle's cargo must not be duplicated in both vehicle and player/storage inventory.

### 15.8 Narrative and knowledge

Persist choices, acquired facts, quest states and durable event outcomes. Do not store journal UI layout as narrative truth. Rumor, belief and confirmed truth must remain distinct.

## 16. Save slot and user-facing behavior

The UX system should communicate:
- save in progress;
- save succeeded only after commit;
- save failed and whether the previous valid save remains;
- backup recovery and potential rollback;
- incompatible or unsupported save version;
- available save slots and relevant timestamps.

Avoid technical stack traces or raw schema identifiers in normal player-facing UI. Detailed diagnostics may be written to local logs.

The save flow must not create a false impression that the game saved when the write failed.

## 17. Performance and storage budgets

The full game may accumulate substantial persistent state. Budgets must be measured rather than guessed.

Track:
- snapshot size by domain;
- save duration and worst-case duration;
- restore duration;
- backup storage overhead;
- memory during serialization/deserialization;
- migration time;
- event/tombstone growth;
- active versus inactive entity persistence cost.

Use bounded history, compact records and derived-state reconstruction where safe. Do not sacrifice recovery correctness to meet an arbitrary small save size.

## 18. QA and acceptance matrix

| Area | Required validation |
|---|---|
| Ownership | No authoritative fact is written by multiple systems |
| Identity | Persistent IDs remain stable and unique |
| Atomic save | Interrupted save leaves a valid previous snapshot |
| Transaction | Resource/effect changes commit exactly once |
| Restore | Same snapshot restores equivalent authoritative state |
| Idempotency | Repeated restore/retry creates no duplicates |
| Corruption | Corrupt newest snapshot falls back to verified backup |
| Compatibility | Unknown schema/content version fails safely |
| Migration | Old-save fixtures migrate deterministically |
| Cross-domain | Inventory, storage, trade, work orders and quest rewards reconcile |
| Time | Offline progression matches explicit per-system policy |
| RNG | Restore does not consume gameplay RNG unexpectedly |
| World | Building/loot/door/actor state remains coherent |
| Narrative | Choice and knowledge states remain distinct and persistent |
| Performance | Save/restore time and memory measured on target hardware |
| Long session | Repeated save/load cycles do not accumulate corruption |
| Recovery UX | Player is informed when fallback or rollback occurs |

### 18.1 Mandatory failure-injection tests

- terminate process during temporary write;
- simulate disk-full or write permission failure;
- corrupt newest snapshot while preserving backup;
- truncate snapshot;
- change schema version to unsupported;
- remove a required content definition;
- duplicate a transaction event;
- restore a save with a dangling optional reference;
- restore a save with a dangling critical reference;
- interrupt a resource transfer between source and destination;
- restore while a work order has reserved inputs;
- load a world with a changed content catalog revision;
- perform repeated save/load loops and compare authoritative state.

## 19. MVP 0.1 implementation boundary

MVP save/load is limited to the state required by the approved vertical slice:
- player/session state needed to resume;
- the small authored neighborhood/world state required by the slice;
- inventory and consumed items;
- the minimum survival state implemented in MVP;
- relevant zombie and interaction state;
- safehouse/return state;
- all other fields explicitly required by the current approved architecture and MVP acceptance tests.

The current architecture and P0 plan govern the actual implementation order and format. This document does not authorize:
- full city persistence;
- distant regional simulation saves;
- complete faction/community state;
- legacy and generational records;
- full vehicle, agriculture or construction persistence;
- advanced content migration frameworks;
- cloud saves or cross-device synchronization.

The MVP must demonstrate reliable save/load and recovery for its own bounded state, not implement a generalized persistence platform for every future system.

## 20. Implementation handoff requirements

Before any system is integrated into the save pipeline, its owner must provide:
1. authoritative state inventory;
2. stable IDs and version requirements;
3. required/optional reference classification;
4. transaction boundaries;
5. restore dependencies;
6. derived-state reconstruction list;
7. corruption and missing-content behavior;
8. migration requirements;
9. deterministic test fixtures;
10. performance expectations.

The persistence owner must reject a system integration that has no clear ownership, unstable identity or undefined restore order.

## 21. Open work and approval gates

- Reconcile this proposal line-by-line with the current `TECHNICAL_ARCHITECTURE.md` save envelope and restore sequence before implementation.
- Define exact domain schemas only when the owning systems are ready.
- Determine which offline timers advance while the application is closed.
- Define retention policy for historical events, tombstones and inactive actors.
- Establish old-save fixture strategy before the first schema migration.
- Validate save/restore performance with representative full-game state, not only MVP blockout.
- Decide which content updates require migration versus backward-compatible defaults.

No new Product Owner decision is required merely to complete these technical contracts. Escalate only when a proposal changes product behavior, scope, or an approved save/compatibility commitment.

## 22. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain product authority.
- `TECHNICAL_ARCHITECTURE.md` remains the approved P0 implementation authority.
- This document remains Proposed until reviewed and approved through the proper authority.
- Do not change existing save data or schemas based solely on this proposal.
- Every schema or content migration requires evidence, fixtures, backup behavior and rollback planning.
- A save/load test pass applies only to the tested build, schema, content revision and machine.
- Document completeness is not implementation completeness.

---

**End of document.**
