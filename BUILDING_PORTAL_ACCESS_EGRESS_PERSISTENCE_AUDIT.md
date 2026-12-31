# AFTER ZERO — Building Portal, Access-State, Egress & Persistence Audit

- Status: **PROPOSED DOCUMENTATION AUDIT — NOT CANON**
- Audit date: 2026-12-31
- Scope: all 18 proposed building graph templates; 98 portal edges; mandatory topology after omitting optional node/edge pairs; restricted-access annotations; building access and persistence contracts.
- Sources: `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json`; `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` §§10.24–10.29 and 18.11; `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` §§5, 7–8, 10, 17, 21, 23–25; `ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md` §§5–7; `BUILDING_ARCHETYPE_BLOCKOUT_READINESS_AUDIT.md`; `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md` §§3–5; `MVP.md`; QA plan §§8 and 13.3.
- This is a static authoring-contract review. It does not prove physical traversal, door collision, key/tool availability, AI navigation, save implementation or runtime behavior.

## 1. Executive findings

The catalog contains 18 graph templates and 98 portal edges. After resolving one representative stable unit key (`UNIT_A`) for the per-unit templates and excluding optional node/edge pairs, all 18/18 mandatory graph topologies are connected to the abstract exterior endpoint.

Key results:
- 18/18 graphs have exactly one exterior ingress edge, and every such ingress is a graph bridge. It is therefore a single topological cut between the interior graph and exterior.
- 77/82 mandatory portal edges are bridges. A bridge has no alternate graph path if that portal is unavailable. This is a topology risk indicator, not proof that a placed building is unsafe.
- Only the small farmstead mandatory topology has a cycle (cycle rank 1). Its loop does not remove the single exterior-ingress cut.
- The catalog contains 14 `RESTRICTED` access annotations and 84 null access-condition values across 98 edges.
- 17 optional nodes and 16 optional edges are present in the raw catalog. Their pairing must be preserved; the farmstead utility candidate remains isolated and deferred as already recorded in the prior audit.

**Critical interpretation:** `access_condition: null` does not mean Open, unlocked, public, traversable or safe. It means this graph edge carries no explicit access-condition annotation. Likewise, `RESTRICTED` is a category annotation, not a complete lock/key/tool/state definition.

## 2. Method and topology interpretation

The static check:
1. Loaded all graph entries from the proposed JSON catalog.
2. Resolved `<stable_unit_key>` to one representative token, `UNIT_A`, in both node and portal endpoint expressions. This validates the template pattern for one representative unit; it does not invent or assert a real unit count.
3. Excluded optional nodes and optional edges to inspect the mandatory topology.
4. Treated portal links as undirected solely for abstract reachability and bridge analysis. The graph's `from_endpoint` / `to_endpoint` fields establish endpoint pairing, not a proven one-way or two-way traversal contract.
5. Counted bridges and cycle rank. A bridge is an edge whose removal disconnects its connected component.

Limits:
- Abstract connectedness does not prove a physical return route. Portal traversal type, direction, door behavior, arrival anchors and actor permissions still require authored instance data and runtime validation.
- A graph bridge is not automatically a design defect. A single door may be intentional, but its locked/blocked/damaged states require explicit escape and recovery handling.
- Optional content is not active unless its node and paired edge are both included in the authored variant.
- Exterior, yard and other site endpoints are not automatically room nodes.
- No actual save file, Godot scene, collision mesh, navigation map or door interaction was executed.

## 3. Cross-catalog portal and access totals

| Metric | Result | Meaning |
|---|---:|---|
| Graph templates | 18 | Finite proposed roster |
| Portal edges | 98 | Topological links, not placed doors |
| Mandatory topology connected | 18/18 | All connected after symbolic unit resolution |
| Exterior ingress edges | 18 | Exactly one per template |
| Exterior ingress is a bridge | 18/18 | No second abstract route to exterior |
| Mandatory bridge edges | 77/82 | Single-path portal dependencies |
| Graphs with a mandatory cycle | 1 | Farmstead only |
| Explicit RESTRICTED annotations | 14 | Must map to actual access profile/state |
| Null access-condition annotations | 84 | Unspecified; not implicitly public/open |
| Optional nodes / optional edges | 17 / 16 | Must be paired and variant-controlled |

## 4. Per-archetype portal topology register

Bridge count is calculated on the mandatory topology after optional edges/nodes are omitted. Restricted keys are literal graph annotations; they do not imply a particular lock, key, tool or initial door state.

| # | Building graph | Mandatory edges | Bridges | Cycle rank | Restricted portal keys | Optional portal keys |
|---:|---|---:|---:|---:|---|---|
| 1 | `building.def.residential.starting_home` | 4 | 4/4 | 0 | — | bedroom.storage |
| 2 | `building.def.residential.community_shelter` | 7 | 7/7 | 0 | — | — |
| 3 | `building.def.medical.small_center` | 6 | 6/6 | 0 | reception.med.store | treatment.a.treatment.b |
| 4 | `building.def.commercial.general_grocery` | 4 | 4/4 | 0 | counter.stock, stock.office | stock.office |
| 5 | `building.def.industrial.main_workshop` | 6 | 6/6 | 0 | — | — |
| 6 | `building.def.industrial.warehouse_storage` | 5 | 5/5 | 0 | main.office | — |
| 7 | `building.def.industrial.municipal_utility` | 4 | 4/4 | 0 | control.utility, control.staff | control.staff |
| 8 | `building.def.outskirts.small_farmstead` | 7 | 2/7 | 1 | — | — |
| 9 | `building.def.residential.detached_row_houses` | 4 | 4/4 | 0 | — | living.storage, entry.stair |
| 10 | `building.def.residential.small_apartment_block` | 7 | 7/7 | 0 | — | unit.entry.storage |
| 11 | `building.def.commercial.local_pharmacy` | 4 | 4/4 | 0 | counter.med.store, med.store.back | med.store.back |
| 12 | `building.def.commercial.hardware_general_goods` | 4 | 4/4 | 0 | counter.stock | stock.service |
| 13 | `building.def.commercial.small_service_office` | 4 | 4/4 | 0 | office.a.records, corridor.office.b | office.a.corridor, corridor.office.b |
| 14 | `building.def.industrial.garage_vehicle_repair` | 5 | 5/5 | 0 | — | entry.office |
| 15 | `building.def.outskirts.agricultural_shed` | 4 | 4/4 | 0 | work.office | work.office |
| 16 | `building.def.outskirts.roadside_service_stop` | 4 | 4/4 | 0 | service.stock | service.bay |
| 17 | `building.def.security.small_watch_post` | 2 | 2/2 | 0 | post.store | post.store |
| 18 | `building.def.industrial.large_shell` | 1 | 1/1 | 0 | — | shell.service |

The small farmstead has one mandatory cycle, but `entry.main` remains a bridge. The row-house and apartment rows are analyzed with one representative stable unit key; production expansion still requires the authored unit roster and stable unique keys.

## 5. Door and portal state contract gaps

The access/destruction design defines canonical door states:
- `Open`
- `ClosedUnlocked`
- `ClosedLocked`
- `Blocked`
- `Damaged`
- `Destroyed` only where that door definition explicitly permits destruction.

The graph JSON does not assign one of these states to each portal. It also does not encode, per portal edge:
- portal traversal type or directionality;
- interaction anchor and player arrival anchor;
- initial access profile;
- authoritative door instance/state identity;
- collision/blocker behavior per state;
- lock profile, blocker profile or durability;
- sound/visibility transmission properties;
- persistence policy or authoritative change revision.

These omissions are not classified as JSON defects because this file is a topology catalog, not a placed BuildingDefinition/PortalDefinition instance. They are **mandatory authoring deliverables** before a graph becomes an instantiated building. The source access contract already requires those fields; the placed-content pipeline must demonstrate the mapping.

### Required state mapping

For every instantiated portal, record:
1. Exact graph/definition/version and placed building instance.
2. Stable portal local key and source/destination child references.
3. Traversal type and permitted direction(s).
4. Initial canonical access state and the profile that selected it.
5. Interaction anchor, arrival anchor, collision behavior and actor permissions.
6. Restricted-access requirement and player-readable feedback.
7. State persistence policy and owning system.
8. Whether damage/destruction is supported; otherwise the state must be unavailable.
9. Route and recovery behavior for each applicable state.

Do not infer that a null graph condition means `ClosedUnlocked`, `Open` or unrestricted public access. Do not turn `RESTRICTED` into an invented key/tool requirement.

## 6. Egress and soft-lock risk controls

All 18 mandatory graphs have an abstract connected path to exterior, but every graph has only one exterior ingress and that edge is a bridge. For all placed variants:
- The player must be able to return through the same portal unless a separately authored, signposted one-way transition is approved.
- A lock, blocker, damage event or destruction state must not trap the player on the interior side without a documented recovery path.
- The door's visual animation, canonical access state, collision, navigation, audio event and saved state must agree.
- A blocked/damaged door must not silently become a permanent exit denial after save/load.
- A route that is topologically reversible is not enough: verify the actual player arrival/interaction anchors and collision clearances in both directions.
- Test actor congestion and opposite-direction attempts at narrow portals; do not assume AI avoidance can resolve a physically invalid doorway.
- Do not add a second exterior door to solve a graph risk without a versioned graph and building-brief change.

The mandatory bridge portals listed in §4 identify interior chokepoints requiring deliberate state coverage. They are not instructions to add alternate exits.

## 7. Restricted-access review

The catalog marks 14 edges as `RESTRICTED`. Those annotations cluster around medical storage, commercial stock/back-office areas, municipal utility/staff areas, records, agricultural office, roadside stock and watch-post storage.

For each restricted portal, the content owner must state:
- who is permitted to pass (player, survivor NPC, worker role, emergency access, etc.);
- whether restriction is physical, informational, quest-gated or merely an authored privacy boundary;
- the authoritative condition and the system that owns it;
- what happens when the requirement is absent;
- whether emergency egress remains possible;
- what the player can see/hear and what remains hidden;
- how state is persisted and restored.

A restricted edge must not automatically be treated as a locked door. A role-restricted route may be open physically; a locked door may require a key; these are different mechanics and need distinct data.

## 8. Optional-node and variant persistence rules

- Optional node and optional edge must be instantiated or omitted as a pair.
- For the small service office, `corridor` and `office.b` form a paired optional branch; never instantiate office.b without the connecting corridor and required portal pair.
- The farmstead `utility` candidate remains isolated and deferred; it must not be instantiated as a traversable room.
- Optional stair in the per-unit row-house template is a variant-level vertical connection. It needs an authored destination floor/landing and return route before use; the graph edge alone is not a stair implementation.
- Per-unit portals must use the same stable unit key namespace as their endpoint rooms. Unit order, scene-tree order and display names are not identity.
- Variant changes after persistence require a versioned compatibility disposition. Do not rebind a saved portal state to a different portal that happens to occupy a similar position.

## 9. Persistence and restore audit

The access contract requires authoritative state to be persisted through the proposed full-product Save/Load `BuildingStateRecordV1` record contract (not an approved MVP save schema): changed door/window access is represented by the owning `portal_state[]`; committed destructible-component changes by `building_structural_delta[]`; and selected fixture interaction state by `fixture_state[]`. Physical container contents remain Inventory/Loot-owned. Transient animation frames, camera fades, particles and derived navigation caches are not saved.

Required restore sequence:
1. Validate world seed and building instance identity.
2. Resolve the exact building definition version.
3. Instantiate authored structure and static collision.
4. Apply authoritative `portal_state[]` and `fixture_state[]` records, including the canonical access state for any door/window component.
5. Apply damage/destruction deltas.
6. Reconcile collision and local navigation.
7. Restore loot/container references through their owning system.
8. Recompute camera visibility and audio portal state.
9. Validate actor/player positions and recover safely.

Restore must be idempotent. Reapplying the same save must not duplicate damage, debris, loot or sound events.

### Required persistence scenarios
- Save with a door mid-animation: restore to the canonical access state, not a partial visual frame.
- Save after damage is committed but before the visual effect completes: collision and visuals converge on the committed state.
- Save while a restricted door is locked/blocked, then restore: authorization and egress behavior remain correct.
- Save with optional branch instantiated and with it omitted: variant identity and child references remain unambiguous.
- Save after a portal's blocker/damage changes navigation: local navigation is rebuilt/reconciled without a whole-world rebuild.
- Repeat restore twice: no duplicated debris, loot, events or state transitions.
- Missing/incompatible definition: preserve recoverable state and report unresolved compatibility; never silently substitute a different graph.
- Save references a building instance whose placement is no longer valid: preserve the save and follow the documented recovery policy.

## 10. QA acceptance package

For each authored building instance, retain:
- graph ID/version, building definition ID/version, placed instance ID and variant ID;
- stable portal local key and resolved source/destination identity;
- initial state, all permitted state transitions and access-condition owner;
- traversal direction/type and actor permission matrix;
- route trace from exterior to each required room and back;
- evidence for locked, blocked, damaged and destroyed states only where supported;
- collision/navigation synchronization evidence;
- sound/visibility event evidence where relevant;
- save payload identity and pre/post-restore state comparison;
- repeated-restore idempotency result;
- build hash, test ID, outcome, defect owner and evidence reference.

Static graph connectivity is not a pass for collision, traversal, door interaction, AI navigation, persistence or performance.

## 11. Cross-source owner and acceptance reconciliation

The source-owner review confirms the following boundaries. These are reconciliations of Proposed authoring contracts, not approvals of new portal mechanics:

- **Graph versus placed portal:** Catalog §18.11 defines stable semantic room/portal keys and explicitly states that a graph edge is traversable only when a placed portal exists, its access state permits passage, and collision/navigation/egress validation succeeds. Graph connectivity and bridge analysis therefore remain topology evidence only.
- **Door/access authority:** Building §§8.1–8.3 define canonical access state separately from animation phase. Interaction validates range, facing, line of sight and current state; collision, sound and saved state must converge on that authoritative state. A graph `RESTRICTED` annotation is not a lock profile, and null `access_condition` is not an open/public state.
- **Actor clearance and spatial evidence:** Actor Profile and level-brief §§10.24–10.29 provide actor-envelope, doorway/corridor, approach, turning, stair and egress measurement contracts. Candidate dimensions and margins remain Proposed until the relevant profile owner approves them and a versioned blockout is tested. Static graph reachability cannot substitute for actor-specific collision/navigation evidence.
- **Navigation and return routes:** Building §10 requires explicit doorway/stair/transition connectivity, bounded local navigation updates and detection of unreachable rooms/invalid arrival anchors. Every single-ingress topology needs a placed, authorized, physically traversable return route through its supported portal states, unless a one-way exception is separately authored and approved. No alternate exit is inferred or added by this audit.
- **Persistence ownership:** Building §17 and Save/Load §§3–5 require durable authoritative access/damage deltas, exact definition/version identity, owner-separated loot/container references, restore ordering and idempotency. Animation frames, camera fades and derived navigation caches remain transient. Save/Load guidance remains Proposed full-product direction and does not alter the approved MVP save architecture.
- **QA and MVP boundary:** QA §13.3 supplies 18 `BLD-ACCESS-001…018` archetype cases and eight `BLD-PERSIST-001…008` global recovery cases. They remain Proposed full-product tests, not executed evidence. `MVP.md` remains authoritative; this audit does not add full portal-state matrices, broad multi-floor traversal or full persistence variants to MVP 0.1.

### Independent static recomputation

The proposed JSON was re-evaluated using the qualified endpoint expressions with one representative stable unit key (`UNIT_A`), excluding optional node/edge pairs and treating graph edges as undirected solely for topology analysis. Results reproduce the audit totals: 18 graphs; 98 total edges; 82 mandatory edges; 18 exterior ingress edges; 77 mandatory bridges; 14 `RESTRICTED` annotations; 84 null access-condition values; and one mandatory cycle, in the small farmstead. All 18 exterior ingress edges are bridges. This confirms the abstract topology calculation only; it does not establish directionality, physical traversability, permission, safe egress or runtime behavior.

## 12. Change-control disposition

No graph JSON was modified. No portal, node, room archetype, stable ID, initial access state, lock requirement, alternate exit, MVP scope or Canon decision was added or changed.

The following are recorded as authoring/QA gates rather than silent design changes:
1. Populate per-instance portal state and traversal contract before blockout acceptance.
2. Prove bidirectional return through every single-ingress building or explicitly approve a one-way exception.
3. Resolve each `RESTRICTED` annotation to a real owner and requirement without inventing keys/tools.
4. Preserve optional node/edge pairs and stable per-unit keys through save/restore.
5. Validate restore ordering and idempotency for every persistent portal/damage variant.

## 13. Validation boundary

- Static JSON and source-document analysis only.
- All 18 templates connected after representative stable-unit-key resolution.
- 77/82 mandatory edges identified as bridges.
- One mandatory cycle exists in the small farmstead; it does not remove its single exterior ingress cut.
- No Godot/Python execution, physical blockout, collision test, navigation bake, AI traversal, door interaction, save/load or performance benchmark was performed.
- Status remains Proposed / Not Canon.
