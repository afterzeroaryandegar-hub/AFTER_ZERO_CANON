# AFTER ZERO — 18-Archetype Building Graph & Blockout Readiness Audit

- Status: **PROPOSED DOCUMENTATION AUDIT — NOT CANON**
- Audit date: 2026-12-31
- Scope: all 18 version-1 proposed building graph definitions and their mapped level-design briefs.
- Controlling sources: `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` §§10.1–10.28, 18.1–18.12; `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json`; `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md`; `ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md`; QA plan §13.
- Purpose: establish a repeatable, archetype-specific pre-blockout review so semantic mismatches, optional-node traps, symbolic identity rules, exterior endpoints and route/camera risks are resolved before geometry is authored.
- Authority boundary: this audit does not approve any archetype, room, portal, placed instance, floor plan, dimension, vehicle workflow, access rule, MVP content or runtime behavior.

## 1. Executive disposition

The proposed graph catalog contains 18 graph definitions and 18 unique graph IDs. Each graph contains exactly one explicit world-exterior ingress edge. The farmstead and garage graphs additionally represent a site/yard endpoint; those site endpoints are not additional world-exterior ingress edges and must remain distinct from interior room nodes.

Static topology review, including symbolic per-unit resolution for the apartment and row-house templates, confirms that **all 18/18 mandatory graph topologies are connected** to their intended exterior/site component. At the broader full-candidate-node level, **17/18 templates have every declared node connected**: the small-farmstead optional `utility` room is the sole isolated candidate and is explicitly deferred from the v1 placed instance. It is not an accepted traversable room. This distinction reconciles the 18/18 mandatory-topology result in the Portal Access/Egress audit with the one isolated optional-node finding here.

The most important pre-blockout decisions are semantic rather than dimensional:
1. Municipal utility: the `utility` node currently uses `room.service.passage`, which does not describe the authored apparatus room.
2. Agricultural shed: the `work` node also uses `room.service.passage`; the functional work-space meaning and the loading-bay/storage split need explicit treatment.
3. Roadside service stop: the `service` node uses `room.service.passage` despite being described as a functional service/storage space; its relation to `stock` is unresolved.
4. Hardware/general-goods shop: the optional `service` node needs an explicit functional role before it is instantiated.
5. Large industrial shell: the mandatory `shell` node is encoded as a room/loading-bay archetype even though the exterior-only variant is allowed; the graph representation must distinguish a site envelope from a traversable room.
6. Small watch post: the authored variant must decide whether shelter and observation post are one combined area or two distinct spaces.
7. Small apartment block: the profile's two-functional-room lower variant is not represented by the current graph; the current 3–4 functional-room unit grammar must remain explicit unless graph and profile are revised together.

These are content/graph disposition gates. None authorizes a new room archetype or a silent graph edit.

## 2. Method and interpretation rules

The audit inspected graph count, definition IDs and graph IDs; room-node versus exterior/site-endpoint classification; portal endpoint references and optional node/edge pairings; connected components after resolving the declared symbolic unit-key expressions; and each level brief's route, access, camera, egress and persistence constraints.

Interpretation rules:
- A graph edge is not proof of a physically traversable doorway, measured clearance, collision shape or navigation link.
- A room node is not a placed room, and an exterior/site endpoint is not an interior room.
- Optional nodes must be instantiated only with their corresponding valid edge and authored variant.
- Apartment and row-house multiplicity is resolved with the stable unit key; literal placeholder strings are not treated as missing endpoints.
- A one-way route in a tree-shaped graph is not automatically a safe retreat. The placed geometry and door-state matrix must prove return traversal.
- A room archetype mismatch is recorded as a blocker for the affected variant; this audit does not invent a replacement archetype.
- All findings are documentation/static-graph observations. No Godot, Python, blockout, collision, navigation bake, camera sweep or performance test was executed.

## 3. Cross-archetype graph observations

| Observation | Result | Interpretation |
|---|---:|---|
| Proposed graph definitions | 18/18 | Matches the finite roster; no extra archetype is created |
| Unique graph IDs | 18/18 | No duplicate graph identity observed |
| Explicit world-exterior ingress edge | 18/18 | One primary world ingress per template; not a claim about all site access |
| Graphs with explicit yard/site endpoint | 2/18 | Farmstead and garage; keep yard outside the room count |
| Graphs with a disconnected optional room candidate | 1/18 | Farmstead utility; omit from v1 placed instance |
| Per-unit symbolic graph families | 2 | Detached/row houses and small apartment block |
| Graphs with unresolved room-role semantics | 4 primary cases | Utility, hardware service, agricultural work, roadside service |
| Graph with exterior-shell / room-node ambiguity | 1 | Large industrial shell |
| Graph/profile variant decision requiring explicit authoring | 2 primary cases | Watch-post shelter/post composition; apartment lower-room variant |

A graph that is topologically connected is only eligible for the next authoring step after its semantic role, optionality, access states and placed-variant identity are understood.

## 4. Archetype-by-archetype readiness register

The status means **documentation readiness for a future representative blockout**, not production approval or a runtime pass.

| # | Building definition | Graph shape / notable nodes | Primary blockout focus | Readiness disposition |
|---:|---|---|---|---|
| 1 | `building.def.residential.starting_home` | 5 room nodes; optional storage; living branches to kitchen/bedroom | Entry-to-living retreat, bedroom/storage branches, opening-camera readability and safehouse egress | **Candidate-ready with MVP scene alignment**; keep compact and do not add mandatory interior combat |
| 2 | `building.def.residential.community_shelter` | 7 room nodes; shared hub with six outgoing links | Shared-hub orientation, branch visibility, exterior return and privacy of sleeping rooms | **Conditional**; absent optional treatment/service room remains absent and must not be repurposed |
| 3 | `building.def.medical.small_center` | 7 room nodes; optional second treatment room; restricted medical storage | Reception branching, restricted access, treatment approach, storage security and counter/fixture overlap | **Conditional**; validate optional treatment branch only when its paired node/edge is instantiated |
| 4 | `building.def.commercial.general_grocery` | 5 room nodes; optional office; sales/counter/stock sequence | Public customer path, shelf-aisle width, stockroom restriction, aisle sightlines and retreat | **Candidate-ready with access-state review**; office remains optional and stockroom is not public circulation |
| 5 | `building.def.industrial.main_workshop` | 6 room nodes; bay branches to tools, materials, office and service | Work envelope, pedestrian egress, prop/tool clearance, service access and long-bay camera occlusion | **Conditional**; do not infer vehicle access, active workers or production capacity |
| 6 | `building.def.industrial.warehouse_storage` | 5 room nodes; loading/main storage branches | Loading-to-storage return, rack aisles, separate pedestrian route, side-branch visibility and storage ownership | **Conditional**; main and secondary stock areas remain separately owned and finite |
| 7 | `building.def.industrial.municipal_utility` | 5 room nodes; optional staff; control branches to utility/storage | Control-to-apparatus route, restricted access, apparatus clearance, safe return and visible control interaction | **Blocked pending semantic disposition** of `utility` room archetype; do not rename or substitute it silently |
| 8 | `building.def.outskirts.small_farmstead` | 6 room nodes plus yard site endpoint; isolated optional utility candidate | House-to-yard route, two authored exterior access paths, yard retreat, plot/animal anchor containment | **Conditional with explicit exclusion**; omit isolated optional utility room from v1 placement |
| 9 | `building.def.residential.detached_row_houses` | Per-unit graph; optional storage and stair; stable unit namespace | Detached vs party-wall variant, per-unit IDs, optional stair/floor mapping and no cross-unit portal | **Conditional on symbolic instance expansion**; each unit requires a unique stable unit key |
| 10 | `building.def.residential.small_apartment_block` | Shared lobby/corridor/stair plus symbolic per-unit nodes; max two floors | Shared-core retreat, every unit door, stair landing/floor return, per-unit identity and camera visibility | **Conditional; profile/graph gap**; current graph represents 3–4 functional rooms per unit, not the profile's 2-room lower variant |
| 11 | `building.def.commercial.local_pharmacy` | 5 room nodes; optional back room; restricted medical storage | Public sales/counter route, restricted medical-store access, no accidental treatment interaction | **Candidate-ready with access review**; no guaranteed special medicine or treatment service |
| 12 | `building.def.commercial.hardware_general_goods` | 5 room nodes; optional service node | Customer route, stockroom egress, shelf/fixture occlusion and optional back-of-house access | **Blocked for service-node variant** until its functional role is stated; base variant may omit it |
| 13 | `building.def.commercial.small_service_office` | 6 room nodes; optional corridor and office.b form a pair | Reception-to-exit route, records restriction, optional corridor/office connectivity and filing-cabinet occlusion | **Conditional**; never instantiate office.b without its connected corridor variant |
| 14 | `building.def.industrial.garage_vehicle_repair` | 5 room nodes plus yard site endpoint; optional office | Bay-to-yard route, independent pedestrian egress, vehicle shell occlusion and tool/parts access | **Conditional**; vehicle turning, lift pits and repair clearance are not implied by the graph |
| 15 | `building.def.outskirts.agricultural_shed` | 5 room nodes; bay branches to storage/work and optional office | Entry-to-work/storage route, covered work envelope, exterior apron retreat and loading access | **Blocked pending semantic disposition** of work node and loading-bay/storage functional split |
| 16 | `building.def.outskirts.roadside_service_stop` | 5 room nodes; service branches to stock and optional bay | Public-to-service-to-stock route, exposed exterior approach, alternate retreat and optional bay clearance | **Blocked pending semantic disposition** of service node and its relationship to stock |
| 17 | `building.def.security.small_watch_post` | 3 room nodes; optional store | Shelter/post route, observation sightline, approach/retreat and non-fortified camera readability | **Conditional on placed-variant choice**; decide combined vs separate shelter/post spaces before blockout |
| 18 | `building.def.industrial.large_shell` | 2 room nodes; optional service; shell uses loading-bay archetype | Exterior perimeter approach; if limited-access, one explicit threshold and return route | **Blocked pending graph representation decision**; exterior shell envelope cannot be silently treated as an interior room |

**Cross-profile coverage notes:**
- The general-grocery profile's optional “office/cold-storage” area is represented in the current graph only by an optional back-office node. That node does not establish cold-storage capability. Cold storage requires an explicit authored room/module/anchor and Economy-owned storage/temperature rules; do not infer it from the profile label.
- The detached/row-house profile's five-room upper allowance is not fully represented by the current graph. The current 3–4 functional-room mapping is intentional planning headroom, not a requirement to add another room.
- The community-shelter profile's optional treatment/service room is also absent from the graph; the absent variant must remain absent unless a separately reviewed graph/source revision adds it. Do not repurpose the shared living/lobby nodes.

## 5. Cross-system and content-owner gates

### 5.1 Movement, collision and camera
- Reference `ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md` for player, zombie and survivor envelopes and camera setup.
- All §11 numerical values remain PROPOSED / NOT CANON.
- Do not use candidate radii or speed values to approve final doors, corridors, turning envelopes, stair geometry or room dimensions.
- The elevated third-person camera must be checked at supported rotations and distances; a single screenshot or fixed camera angle is insufficient.
- Zombie routes must remain physically valid. No window-entry route may be introduced.

### 5.2 Building, access and navigation
- Every placed portal needs source/destination identity, access state, collision behavior, interaction anchor, arrival anchor and a validated return route unless intentionally one-way and signposted.
- Closed/blocked/damaged door states must be included in the route matrix; visual door animation is not authoritative access state.
- Exterior yard/site endpoints in farmstead and garage briefs must not be counted as interior rooms.
- The graph does not supply transforms, door-leaf sweeps, corridor widths, stair dimensions, navigation meshes or collision geometry.

### 5.3 Economy, inventory, agriculture and repair
- Stockrooms, records, medical storage, tools, materials, parts, crops and animal groups remain owned by their respective systems.
- A room or fixture anchor does not imply contents, staff, service operation, production capacity, vehicle availability or a resource guarantee.
- Farmstead plots and optional animal modules require separately keyed anchors and capacity evidence; they do not justify instantiating the deferred utility room.
- Garage vehicle repair requires a separately authored vehicle workflow, compatible tools/parts, skill/time and work order; the graph alone proves none of these.

### 5.4 Persistence and identity
- Building definition/version, placed instance, room local key, portal local key and fixture anchor must remain distinct identities.
- Repeated row-house/apartment units must use stable unit keys; array position, scene-tree order or generated node name cannot be a persistent key.
- Optional nodes and their paired edges must be added/removed as one versioned authored variant.
- A split, merge or semantic repurpose requires explicit compatibility disposition; do not silently bind saved records to a different room.

### 5.5 Performance and scope
- The 40 FPS minimum / 50 FPS preferred target remains an unverified QA objective on the reference i3-1005G1 / approximately 4 GB RAM / Intel UHD machine.
- Start with representative compact interiors and one large-shell exterior. Do not extrapolate full-product memory, actor-count or navigation budgets from a graph review.
- This audit does not add any building to MVP 0.1 and does not require all 18 archetypes to be implemented.

## 6. Pre-blockout decision queue

| Priority | Issue | Required disposition | Change-control boundary |
|---|---|---|---|
| P1 | Municipal utility `utility` node semantic mismatch | Choose an existing semantically valid room role or submit a versioned room-grammar/graph proposal | No silent archetype rename |
| P1 | Agricultural shed `work` node semantic mismatch | Define whether work is a functional area or circulation and reconcile bay/storage split | No new room archetype without review |
| P1 | Roadside service stop `service` node semantic mismatch | Define service-room function and whether stock is separate or combined | Do not imply fuel/repair operations |
| P1 | Large shell node ambiguity | Separate exterior envelope/site representation from optional traversable room representation | Requires graph/schema review; no inferred interior |
| P2 | Hardware optional service node | Define its functional purpose or keep the optional pair uninstantiated | Base graph remains unchanged until disposition |
| P2 | Small watch post composition | Select one-space combined post or two-space shelter/post variant | Variant choice only; no guard/patrol service |
| P2 | Apartment two-room lower variant | Retain current 3–4-room-per-unit variant or revise graph/profile together | No deleting mandatory rooms informally |
| P2 | Farmstead isolated utility candidate | Continue omission in v1; reconsider only with stable key, intended role and connected portal | Graph JSON remains unchanged in this audit |

## 7. Acceptance evidence package

For each authored representative variant, preserve exact building definition ID and graph version; placed instance ID, world seed/placement key and variant ID; stable room, portal and fixture-anchor keys; actor profile versions and posture; measured doorway/corridor/turning/threshold dimensions; door/access state matrix; route traces in both directions where applicable; collision overlay and navigation connectivity evidence; camera sweep at supported rotation/distance settings; fixture interaction approach and continuous mandatory egress; save/restore identity evidence for persistent structure changes; build hash, test ID, outcome, defect owner and evidence location.

A static graph check can establish reference integrity and intended topology only. It cannot pass collision, traversal, camera, interaction, persistence or performance acceptance.

## 8. QA traceability

The per-archetype exploratory test IDs are registered in QA plan §13.2:
- `BLD-GRAPH-001` — starting home
- `BLD-GRAPH-002` — community shelter
- `BLD-GRAPH-003` — medical small center
- `BLD-GRAPH-004` — general grocery
- `BLD-GRAPH-005` — main workshop
- `BLD-GRAPH-006` — warehouse storage
- `BLD-GRAPH-007` — municipal utility
- `BLD-GRAPH-008` — small farmstead
- `BLD-GRAPH-009` — detached/row houses
- `BLD-GRAPH-010` — small apartment block
- `BLD-GRAPH-011` — local pharmacy
- `BLD-GRAPH-012` — hardware/general goods
- `BLD-GRAPH-013` — small service office
- `BLD-GRAPH-014` — garage/vehicle repair
- `BLD-GRAPH-015` — agricultural shed
- `BLD-GRAPH-016` — roadside service stop
- `BLD-GRAPH-017` — small watch post
- `BLD-GRAPH-018` — large industrial shell

## 9. Validation boundary and status

- Static source and graph review only.
- Graph JSON was read but not modified.
- No room archetype, portal edge, stable ID, module binding, building count, dimension, actor profile, access rule, MVP scope or Canon decision was changed.
- No blockout, Godot/Python execution, collision/navigation bake, camera sweep, save/restore test, benchmark or runtime result is claimed.
- The audit is a planning and traceability artifact; it does not promote any candidate to Approved or Production Ready.


## 10. Optional node/edge integrity cross-check

The graph JSON contains 17 optional room nodes across the 18 definitions:
- 16 optional room nodes have matching incident portal edges that are also explicitly optional.
- One optional room node, farmstead `utility`, has no incident edge and remains isolated.
- The small service-office optional corridor is a paired variant: `office.a.corridor` and `corridor.office.b` must be instantiated together when office.b is present.
- No other optional-node/edge pairing defect was identified in this pass.

This check confirms authoring-reference pairing only. It does not establish physical access, clear width, safe egress or runtime navigation.
