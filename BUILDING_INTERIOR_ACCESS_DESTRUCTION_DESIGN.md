# AFTER ZERO — Building, Interior Access & Partial Destruction Design

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: approved `GDD.md`, `DECISIONS.md`, `MVP.md`, and `TECHNICAL_ARCHITECTURE.md`.
- Related specifications: `WORLD_DISTRICT_BIBLE.md`, `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md`, `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md`, `ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md`, `AUDIO_MUSIC_SOUNDscape_BIBLE.md`, `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md`, `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md`, `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md`.
- Scope: full-product building identity, authored structure, interior layout, access states, room semantics, visibility/occlusion, interactive fixtures, damage and bounded partial destruction, persistence, production and validation.
- MVP boundary: this specification does **not** expand MVP 0.1. MVP implementation remains limited to the approved small connected neighborhood, one home/safehouse, a few limited buildings, readable streets, building entry/exit, basic doors and searchable containers. General structural destruction, construction rebuilding, multi-storey systemic simulation and broad building catalogs remain outside MVP unless already explicitly listed in `MVP.md`.
- This is a design contract proposal, not proof of implementation, performance, or final content approval.

## 1. Purpose

Buildings are the primary physical interface between the player and the city. They provide shelter, resources, information, routes, risk, human history and tactical choices. Their design must make each structure legible as a real place without requiring every building to be a unique handcrafted simulation.

This specification establishes a consistent model for:
- building identity and authored structure;
- exterior-to-interior transitions and access;
- floors, rooms, portals and navigation;
- visibility, camera occlusion and indoor readability;
- doors, windows, containers and fixtures;
- damage states and bounded destruction;
- structural persistence and deterministic restoration;
- content tiers, production budgets and QA.

The governing principle is **authored clarity with controlled variation**. The player should understand what a building is, how it can be entered, what spaces connect, what risks are visible, and which changes will persist. Complexity must be proportional to gameplay value and the low-end target hardware.

## 2. Authority and design invariants

### 2.1 Approved direction carried forward

The following are treated as approved product constraints, not new proposals:
1. AFTER ZERO is a 3D, single-player, fully offline survival game for Windows PC in the current production scope.
2. The visual identity is Stylized Realistic 3D; generic low-poly, voxel, pixel-art or 2D identity is not the target.
3. The primary camera is Elevated Third-Person Oblique with isometric readability, smart following, free 360-degree rotation and adjustable distance.
4. The city is fictional, compact and continuous in the full product direction, with a limited number of connected functional areas and meaningful routes.
5. Most important buildings should be enterable; not every decorative or distant structure needs a full interior.
6. Destruction is partial and purposeful, not universal physics destruction of every component.
7. Indoor camera obstruction must be handled through fading, transparency, hiding or another readable presentation method without changing world collision or gameplay truth.
8. MVP 0.1 is a deliberately small vertical slice. Its approved scope is authoritative in `MVP.md`.

### 2.2 Non-goals

This document does not:
- approve a real city or country, a fixed architectural period, named building roster or exact district count;
- mandate procedural generation of complete buildings;
- authorize fully destructible buildings, voxel destruction, structural collapse simulation or arbitrary physics debris;
- change the camera model, player movement, combat rules or zombie identity;
- authorize multiplayer, online persistence, cloud saves or cross-platform production;
- change save schema or existing implementation;
- add building destruction, construction or full interior simulation to MVP 0.1.

### 2.3 Design invariants

- Gameplay collision, navigation, sound propagation and line of sight are not derived from visual transparency or fade state.
- An interior must never become inaccessible because the camera is looking through a wall that was only visually hidden.
- Visual occlusion handling must not reveal information the player has not legitimately discovered when a wall or roof is hidden.
- A door's visual animation, access state, collision state, sound event and save state must resolve to one authoritative interaction state.
- A destructible component must have an explicit gameplay purpose, bounded damage model and defined persistence policy.
- No destruction may silently invalidate a required quest route, critical objective, safehouse function or save restore.
- Every authored building and variant must have a stable identifier and version.

## 3. System ownership and boundaries

| Concern | Owning system | Building-system responsibility |
|---|---|---|
| Building identity and authored layout | Building Content Catalog | Supply stable definition, version and structural references |
| District placement and context | World / District | Consume building footprint, category and placement constraints |
| Entry and interaction | Interaction System | Expose doors, windows, access points and fixtures |
| Player locomotion | Player Controller | Provide traversable geometry and valid transitions |
| Visibility and indoor camera behavior | Camera / Visibility Presentation | Supply semantic occluder groups and room/floor metadata |
| Visual rendering | Art / Rendering | Render meshes, materials, damage and transition states |
| Zombie and survivor movement | Navigation / AI | Supply navigation surfaces, blockers and traversal links |
| Sound propagation | Audio / Perception | Supply material/portal transmission metadata; never infer from mix |
| Loot and searchable contents | Inventory / Loot / Economy | Expose fixture/container anchors and stable content IDs |
| Structural damage | Damage / Destruction resolves events; Building/World owns persistent building deltas | Resolve bounded damage events and submit supported component changes to Building/World; no parallel persistent building-state ledger |
| Save and restore | Persistence | Serialize authoritative deltas, not transient visual state |
| Construction and repair | Construction/Building | Own construction-project and placed-module identity, placement and work state; commit any authored building structural change through Building/World |
| QA and telemetry | QA / Diagnostics | Verify identity, reachability, state consistency and budget |

The building system is a content and state domain, not a replacement for global world, inventory, AI, camera, audio or persistence systems.

## 4. Building taxonomy and content tiers

### 4.1 Functional categories

A building definition may carry one primary function and zero or more secondary functions:
- residential;
- commercial;
- industrial / logistics;
- medical;
- military / security;
- civic / public service;
- agricultural / utility;
- mixed-use;
- infrastructure / non-occupiable landmark.

These categories inherit district-level distribution rules from `WORLD_DISTRICT_BIBLE.md`. They do not prescribe real-world geography or guarantee a particular loot result.

### 4.2 Content tiers

| Tier | Purpose | Interior expectation | Persistence expectation |
|---|---|---|---|
| A — Signature | Narrative, navigation or major gameplay landmark | Authored, distinctive and fully validated | Full relevant state |
| B — Important | High-value gameplay or district function | Authored modular layout with controlled variants | Relevant player/world changes |
| C — Common enterable | Routine exploration and scavenging | Modular room grammar and curated variation | Only meaningful changes |
| D — Exterior-only | Skyline, street wall, background density | No traversable interior | No interior state |
| E — Set dressing | Small props or non-building structures | Not applicable | None unless interactive |

Tier is a production and simulation classification, not a quality ranking visible to players.

### 4.3 Tier selection rules

A structure earns a higher tier when it contributes a distinct player decision, narrative purpose, route, resource opportunity or community function. A building should not receive a full unique interior merely to increase the count of enterable structures.

Use exterior-only treatment when:
- the structure is outside likely traversal and sightline budgets;
- the interior adds no distinct gameplay or narrative value;
- the same function is already represented nearby;
- performance or production cost would exceed its value.

## 5. Building definition and stable identity

Every placed building instance references a catalog definition. The definition describes reusable authored content; the instance describes its world placement and persistent changes.

### 5.1 Proposed BuildingDefinition contract

```text
BuildingDefinition
  building_definition_id
  definition_version
  category
  content_tier
  footprint_profile_id
  exterior_kit_id
  floor_plan_id
  floor_definitions[]
  room_definitions[]
  portal_definitions[]
  fixture_anchor_definitions[]
  occlusion_groups[]
  navigation_profile_id
  sound_material_profile_id
  damage_profile_id
  loot_profile_id
  lighting_profile_id
  art_budget_profile_id
  tags[]
```

### 5.2 Proposed BuildingInstance contract

```text
BuildingInstance
  building_instance_id
  building_definition_id
  definition_version
  world_transform
  deterministic_variant_seed
  initial_access_profile_id
  persistent_state_reference
  district_id
  placement_revision
```

### 5.3 Identity rules

- `building_instance_id` is stable for the life of a world seed.
- A definition version is immutable once referenced by a released save.
- A content revision must not reuse an old ID for a materially different layout or interaction contract.
- Random variation is derived from a deterministic seed and bounded catalog choices.
- Runtime node paths, scene-tree order, mesh instance IDs and display names are not persistent identity.
- A missing or incompatible definition must fail safely: preserve the save, mark the affected instance unresolved, and avoid silently substituting a different building with different gameplay meaning.
- Persistent floor/room/portal/fixture references use the complete tuple `(building_instance_id, building_definition_id, definition_version, child_kind, local_key)` from `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md`; this document must not introduce a second independent global identity for the same child.
- A local key may survive a definition revision only when its semantic identity and compatibility role remain unchanged. Removed keys are retired and never reassigned. Split/merge/repurpose changes require an explicit exact compatibility disposition; without one, preserve the dependent saved record as unresolved rather than binding it to a different child.
- Authored definition IDs and world-scoped building instance IDs are separate. A deterministic placement key must be sourced from the authored placement record; transform, scene path, room order or generated runtime node ID cannot replace it.

## 6. Structure, floors and rooms

### 6.1 Structural hierarchy

The proposed hierarchy is:

```text
BuildingInstance
  ExteriorShell
  StructuralCore
  Floor[]
    Room[]
      Portal[]
      FixtureAnchor[]
      OcclusionGroup[]
      NavigationRegion
```

This is a logical content hierarchy. It does not require every element to be a separate runtime node or scene.

### 6.2 Floors

Each floor defines:
- stable floor ID and version;
- elevation band and walkable height;
- connected rooms;
- stairs, ramps, lifts or other traversal portals, if authored;
- visibility and occlusion grouping;
- navigation connectivity;
- lighting and environmental profile.

Floor transitions must be explicit. The player must not be teleported between floors by ambiguous collision or camera behavior.

### 6.3 Rooms

A room is a semantic and navigational region, not merely a mesh boundary. A room may define:
- room ID and function tags;
- floor membership;
- bounding/portal references;
- visibility group;
- navigation connectivity;
- acoustical/material profile;
- fixture anchors;
- optional hazard, environmental or narrative metadata.

Room tags may include entry, corridor, living, kitchen, storage, office, treatment, workshop, retail, service, utility, stairwell, garage and exterior transition. Tags are content metadata, not guaranteed mechanics.

### 6.4 Layout readability

- Main circulation paths must be understandable from the doorway.
- Critical interaction points should not be hidden behind decorative clutter.
- Door widths, turning radii and furniture placement must support the actual player collision capsule.
- Rooms should communicate function through layout, props, lighting and signage.
- Dead ends should provide a deliberate reward, information, shelter or risk; avoid accidental trap rooms.
- A room's gameplay purpose should remain understandable under reduced lighting and accessibility settings.

## 7. Exterior and interior transitions

### 7.1 Transition model

Entering a building should feel like crossing a physical threshold, not loading an unrelated level. The implementation may use one continuous scene, additive scene composition or another architecture-compatible method, provided that world continuity and save semantics remain consistent.

A transition may include:
1. Validate the portal and access state.
2. Resolve the target floor/room anchor.
3. Ensure the destination is loaded and traversable.
4. Move the player through the threshold or apply a short authored transition.
5. Update active room/floor context.
6. Recompute camera visibility, navigation context and relevant audio portal state.
7. Emit a transition event for UI/telemetry if needed.

No network dependency or mandatory loading service is permitted.

### 7.2 Entry and exit points

Each portal must define:
- source room/floor or exterior side;
- destination room/floor or exterior side;
- interaction anchor and player arrival anchor;
- traversal type;
- access requirements;
- collision/blocking behavior;
- sound and visibility properties;
- state persistence policy.

Entry and exit should preserve player orientation where practical and avoid spawning inside furniture, walls, hazards or another entity.

### 7.3 Continuous world rule

If interior loading is asynchronous or staged, the player must not see a contradictory exterior/interior state. The system should prefer a brief controlled transition over exposing missing geometry, invalid navigation or an uninitialized room.

## 8. Doors, windows and access states

### 8.1 Door state model

Proposed canonical states:
- Open;
- ClosedUnlocked;
- ClosedLocked;
- Blocked;
- Damaged;
- Destroyed, only for explicitly destructible door definitions.

A door may have a separate animation phase, but animation phase is presentation state. The canonical access state determines whether traversal is allowed.

### 8.2 Door contract

```text
DoorState
  door_instance_id
  definition_version
  access_state
  lock_profile_id
  blocker_profile_id
  durability_state
  last_authoritative_change
```

### 8.3 Interaction rules

- The interaction system validates range, facing, line of sight and current state.
- Repeated interaction requests must be idempotent where possible.
- A locked door must communicate that it is locked and, when appropriate, the kind of requirement needed; it should not disclose hidden keys or codes.
- A blocked door must communicate the visible reason when the player can perceive it.
- An open door must not retain a closed collision blocker.
- A closed door must not remain visually open after save restoration.
- A destroyed door must not be recreated by an animation reset.
- Door sound events are sent to the audio/perception systems as gameplay events with explicit intensity, category and position metadata.

### 8.4 Windows and alternate access

Windows may be:
- fixed and non-interactive;
- openable;
- breakable;
- already broken;
- blocked by authored debris or boards.

Not every window needs independent physics or breakage. Breakable windows require a clear gameplay role, bounded collision change, a sound event and a persistence decision. Survivor/player window traversal, if used, must be explicitly authored and tested; visual gaps do not automatically create valid navigation links. Zombies must never use windows as building-entry routes, including open, broken, or ground-level windows, in accordance with the approved GDD rule.

### 8.5 Access profile

Access is not a single universal difficulty value. An access profile may combine:
- initial door/window states;
- lock category;
- visible barricade;
- key or tool requirement;
- authored alternate route;
- permitted damage response.

Exact lock frequencies, tool requirements and resource costs remain balancing/content work.

## 9. Camera visibility, roofs and occlusion

### 9.1 Objective

The elevated oblique camera must keep the player, immediate threats and relevant interactions readable while communicating the physical layout. Hiding a wall or roof for camera readability must not alter collision, line of sight, sound or AI perception.

### 9.2 Occlusion groups

Buildings should be authored with semantic groups such as:
- exterior roof;
- exterior wall segments;
- interior partition;
- upper-floor shell;
- foreground prop cluster;
- doorway frame;
- critical interaction obstruction.

The camera/visibility presentation system selects which groups to fade, dissolve, hide or render transparently based on player position, camera ray tests and floor context.

### 9.3 Presentation rules

- Prefer localized fading of the smallest obstructing group over hiding an entire building.
- Keep structural edges and floor boundaries sufficiently visible to preserve spatial understanding.
- Do not fade walls solely because they are between the camera and a distant location if doing so reveals unrelated rooms.
- Critical threats should remain readable when they are legitimately visible to the player.
- The player silhouette and interaction target must remain distinguishable from the environment.
- Restore full opacity with stable hysteresis to avoid rapid flicker at doorway boundaries.
- Accessibility and graphics settings may adjust fade strength, transition speed and outline contrast, but not world collision.

### 9.4 Multi-floor visibility

Only the floor context needed for current traversal should be emphasized. Upper floors may be hidden or simplified when they obstruct play, but the visibility decision must not imply that an unseen floor has been removed from the world.

The content pipeline must validate every camera rotation range and distance supported by the approved camera design. Occlusion cannot be authored for one fixed angle only.

## 10. Navigation and collision

### 10.1 Static structure

Static walls, floors and large fixtures should use simplified collision geometry. Render meshes are not automatically acceptable as collision meshes.

### 10.2 Navigation

- Navigation surfaces are authored or baked from approved static geometry.
- Doorways, stairs and transitions require explicit connectivity.
- Dynamic blockers such as closed doors must update navigation or be represented through a tested local avoidance/blocking contract.
- Navigation rebuilds must be bounded; do not rebake an entire city because one door changed.
- Destruction must invalidate only the affected navigation region or link.
- The system must detect unreachable rooms and invalid arrival anchors during content validation.

### 10.3 Collision invariants

- Visual fade never disables collision.
- Non-colliding decorative debris must not block movement.
- Destructible geometry changes collision only after the authoritative damage transition is committed.
- Player, zombie and survivor navigation profiles may differ, but their differences must be explicit and testable.
- No portal may lead to a floor or room with no valid return route unless the one-way transition is intentional and signposted.

## 11. Fixtures, containers and interaction anchors

Fixtures are reusable interactive objects placed within rooms. Examples include searchable cupboards, drawers, shelves, refrigerators, medical cabinets, work surfaces, light switches and utility panels.

Each fixture definition may include:
- stable fixture definition ID and version;
- fixture instance ID;
- room/floor reference;
- interaction anchor and approach direction;
- interaction type;
- inventory/container reference where applicable;
- visual state set;
- audio event profile;
- persistence policy;
- accessibility prompt metadata.

### 11.1 Searchable containers

A searchable container is not merely a decorative mesh. It references a loot/container state owned by the inventory/loot system. The building system provides its location, access and presentation.

- Search completion and item transfer must be atomic from the player's perspective.
- Repeated searches must not duplicate contents.
- Container state must survive save/load according to the loot persistence policy.
- A visual open/closed state must reflect authoritative container state.
- A destroyed or inaccessible fixture must not erase items unless an explicit gameplay rule defines that outcome.

### 11.2 Interaction priority

When multiple anchors overlap, select the most contextually relevant target using distance, facing, visibility and action priority. The UI must not rapidly oscillate between adjacent fixtures.

## 12. Damage and partial destruction model

### 12.1 Design principle

Destruction exists to create meaningful, bounded changes: opening a route, removing a barricade, damaging a door, breaking a window, disabling a fixture or exposing a new tactical risk. It is not a universal simulation of material fracture.

### 12.2 Destructibility classes

| Class | Example | Proposed behavior |
|---|---|---|
| D0 — Indestructible | Primary load-bearing shell, critical world boundary | No player-driven destruction |
| D1 — Cosmetic damage | Plaster, paint, surface decals | Visual damage only |
| D2 — Functional component | Door, window, barricade, selected fixture | Discrete state transition |
| D3 — Bounded structural segment | Explicit wall segment or weak partition | Authored replacement state with bounded collision/nav update |
| D4 — Scripted set-piece | A specific authored collapse or breach | Predefined event and replacement geometry |

D3 and D4 are exceptional authored content, not defaults.

### 12.3 Damage profile

A destructible component may define:
- component ID and version;
- allowed damage channels;
- durability band or discrete hit thresholds;
- resistance tags;
- damage response table;
- resulting visual state;
- resulting collision state;
- resulting navigation state;
- audio/perception event;
- debris budget;
- persistence policy.

Exact durability, resistance and weapon interaction values are not approved here.

### 12.4 Damage transition

A damage request should be processed as:
1. Validate component identity, current state and damage source.
2. Apply the owning damage system's validated damage event.
3. Resolve whether a state threshold was crossed.
4. Commit the authoritative component state.
5. Apply the matching visual/collision/navigation representation.
6. Emit one gameplay sound/noise event with source metadata.
7. Persist the state if the component's policy requires it.

Duplicate or stale damage events must not cause multiple state transitions or duplicate loot.

### 12.5 Structural integrity

No global building-collapse simulation is proposed. If a specific structural segment can be removed, its consequences must be authored and bounded:
- supported replacement geometry;
- explicit blocked/open route result;
- local collision update;
- local navigation update;
- dust/debris VFX with strict lifetime and count;
- sound/perception event;
- save/restore behavior;
- QA for adjacent rooms and floors.

A structural change must not leave unsupported upper floors, invisible collision, navigation holes or trapped actors.

### 12.6 Repair and reconstruction

Repair belongs to the Crafting/Construction system. The building system exposes compatible component identity, damage state and repair anchor. Repair must restore only valid authored states and must not create arbitrary geometry or duplicate resources.

Construction of new rooms, buildings or unrestricted player-built structures is not authorized by this document; it remains governed by the separate construction specification and product scope.

## 13. Environmental interaction

Building interiors may modify environmental exposure through authored properties:
- shelter rating;
- wind protection;
- rain/snow ingress;
- interior temperature response;
- ventilation or smoke transfer where implemented;
- lighting and visibility;
- acoustic attenuation.

These properties should use a small number of meaningful profiles rather than per-room high-frequency simulation. The environment system remains authoritative for weather and exposure. Building data supplies modifiers; it does not create a parallel temperature or weather model.

Doors and windows may affect environmental transfer only when that feature is implemented and validated. An open doorway must not imply perfect indoor/outdoor environmental equivalence.

## 14. Audio and perception interfaces

Each room, portal and major structural material may reference a sound-transmission profile. The audio presentation system and gameplay hearing system must share event identity but may process it differently.

- Footsteps, doors, glass breakage, impacts and structural events produce explicit gameplay noise events when their design calls for it.
- Visual destruction does not automatically create repeated sound events on load.
- Audio occlusion is not the same as AI hearing attenuation; both require clear contracts.
- A closed door may attenuate sound according to its profile; an open door or destroyed portal may change transmission.
- Music volume, master volume, sound effects volume and accessibility settings must not modify zombie hearing.
- A building's acoustical profile must be deterministic for the same authored state and event inputs.

## 15. Loot, resources and narrative placement

Building category and district influence the probability space for resources, but neither guarantees specific loot. Resource placement is owned by the loot/economy system and must remain compatible with deterministic world generation.

- Authored narrative items use stable IDs and explicit placement anchors.
- Randomized containers use deterministic seeds and bounded tables.
- Important progression-critical resources require a fairness and reachability review across valid world seeds.
- No building may be used to bypass the approved infection, medical or survival rules.
- Loot density must not be used as a substitute for meaningful room layout.
- Empty rooms can still communicate history, danger or function through environmental storytelling.

## 16. Lighting, damage visuals and readability

- Lighting should establish room function and navigation without guaranteeing safety.
- Darkness must preserve readable silhouettes and interaction affordances at supported settings.
- Damage visuals must match collision and access state; a wall must not look intact after its collision has been removed.
- Debris must be visually legible but use bounded mesh, material and particle counts.
- Blood, grime, decals and environmental storytelling should be selectively placed and budgeted.
- Indoor/outdoor exposure transitions must not produce abrupt, confusing lighting changes.
- Color alone must not communicate a critical state; use shape, iconography, text or animation as redundant cues.

## 17. Persistence and versioning

### 17.1 Persist authoritative deltas

The save system should persist only meaningful changes relative to the immutable building definition, using the controlling `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md` `BuildingStateRecordV1` contract:
- changed door/window access is represented through the owning portal-state record;
- committed destructible-component changes are represented as building structural deltas;
- fixture interaction/search state and stable container/loot references may be recorded, but physical container contents remain owned by Inventory/Loot;
- authored quest/world state is referenced where needed, while Narrative retains quest/event truth and its own persistence record;
- Construction retains project, module-placement, repair-transaction and work state; World/Building records only a committed structural consequence that belongs to the building.

Do not create a separate room-state ledger or serialize transient camera fades, animation frame, particle lifetime, current LOD, temporary occlusion state or derived navigation cache. Any future durable room-specific state requires an explicit owner, typed schema and compatibility review before it is added.

### 17.2 Proposed BuildingStateRecordV1 alignment

The building persistence projection must match the existing Save/Load typed record; this document does not define a parallel payload:

```text
BuildingStateRecordV1
  building_instance_id
  building_definition_ref
  portal_state[]
  fixture_state[]
  building_structural_delta[]
```

Child records use stable building-local keys. Structural deltas carry the stable delta identity, cause reference, schema version and authoritative world-time basis required by the Save/Load contract. No independent `room_deltas[]`, duplicate door/window ledger, or construction-project/work-state ledger is introduced.

### 17.3 Restore order

1. Validate world seed and building instance identity.
2. Resolve the exact building definition version.
3. Instantiate base authored structure and static collision.
4. Apply authoritative door/window and fixture deltas.
5. Apply damage/destruction deltas.
6. Reconcile collision and local navigation.
7. Restore loot/container references through their owning system.
8. Recompute derived camera visibility and audio portal state.
9. Validate player/actor positions and recover safely from invalid placements.

Restore must be idempotent. Reapplying the same save state must not duplicate damage, loot, debris or sound events.

### 17.4 Compatibility and failure

If a definition version is missing or incompatible:
- do not silently map to a different layout;
- do not discard the complete save;
- preserve raw unresolved state where the save architecture permits;
- report a recoverable compatibility error;
- use a documented migration only when a deterministic mapping is proven.

This document proposes no migration implementation and changes no current schema.

## 18. Performance and scalability

The target machine remains the low-end Windows laptop baseline recorded in `MACHINE_ENVIRONMENT.md`. No production performance claim is made by this design document.

### 18.1 Cost controls

- Use modular kits and shared materials where they preserve visual quality.
- Keep collision geometry simpler than render geometry.
- Limit simultaneously detailed interiors to the active and nearby gameplay region.
- Use authored LODs and visibility ranges for distant structures.
- Avoid per-frame scripts on every fixture, room or building.
- Use event-driven state updates for doors, damage, search and room transitions.
- Pool or cap short-lived debris and impact effects.
- Keep navigation updates local and infrequent.
- Avoid runtime rebuilding of full building geometry for ordinary damage.
- Profile draw calls, material changes, physics bodies, navigation polygons, shadow casters and memory separately.

### 18.2 Quality tiers

A building may have:
- full active representation near the player;
- reduced nearby representation with simplified interaction/AI context;
- distant exterior representation only;
- unloaded interior content when safely inactive.

These are presentation and simulation tiers. Persistent state remains authoritative when content is unloaded.

### 18.3 Performance acceptance

The QA plan must establish representative scenes:
- one small residential interior;
- one dense commercial interior;
- one multi-floor building with stairs and multiple occlusion groups;
- one building with several interactive fixtures;
- one bounded destruction event;
- a street view containing multiple building exteriors.

Measure frame-time distribution, CPU/GPU cost where available, memory, physics and navigation cost, load/transition time and long-session stability. The 40 FPS minimum and 50 FPS preferred target are product goals, not certified by a low-complexity blockout or this document.

## 19. Content production pipeline

1. Assign building category, district role and content tier.
2. Define footprint, exterior silhouette and street relationship.
3. Author floor/room/portal graph before detailed decoration.
4. Validate traversal, camera rotation and visibility groups.
5. Add fixtures and interaction anchors with stable IDs.
6. Assign collision, navigation, sound and environmental profiles.
7. Add damage only where a gameplay purpose is documented.
8. Add loot/narrative anchors through owning systems.
9. Run structural, visual, accessibility and performance validation.
10. Freeze definition version for integration; changes require version and dependency review.

### 19.1 Required building sheet

- Building Definition ID / Version
- Category / Content Tier
- District role
- Footprint and exterior kit
- Floor plan and room graph
- Portals and arrival anchors
- Access profile
- Fixture anchors
- Collision and navigation profile
- Occlusion groups
- Sound / environmental profiles
- Loot and narrative references
- Destructible components and repair compatibility
- Persistence policy
- Art and performance budget
- QA acceptance and known limitations

## 20. UI and player feedback

The building system supplies state and context; UX owns presentation.

- Door prompts must distinguish open, close, locked, blocked and damaged actions.
- Searchable containers must communicate searched/partially searched/available state without revealing hidden contents.
- Destruction feedback must make the resulting route and hazard state clear.
- Floor/room transitions should preserve orientation and player control unless a deliberate authored transition occurs.
- Interaction prompts must remain readable against both interior and exterior lighting.
- Do not expose debug IDs or implementation terminology in player-facing UI.
- Tooltips and labels must be localization-ready and support RTL layout.

## 21. QA and validation matrix

| Area | Required validation |
|---|---|
| Identity | Every placed instance resolves to a stable definition and version |
| Geometry | No unintended gaps, z-fighting, invalid floor surfaces or collision leaks |
| Entry/exit | Every portal reaches the intended anchor and supports safe return |
| Traversal | Player and permitted AI agents navigate valid rooms and transitions |
| Camera | Full supported rotation/distance range tested indoors and at thresholds |
| Occlusion | Fade never changes collision, AI perception or sound truth |
| Doors | Visual, access, collision, audio and save states remain synchronized |
| Windows | Break/traverse states match collision, noise and persistence |
| Fixtures | Interactions are reachable, unambiguous and idempotent |
| Loot | Search and transfer cannot duplicate or silently erase contents |
| Damage | Only permitted components change; no unsupported collapse or debris runaway |
| Navigation | Local updates preserve connected routes and avoid whole-world rebakes |
| Persistence | Save/load and repeated restore reproduce authoritative structure state |
| Compatibility | Missing definition/version fails safely and preserves recoverable data |
| Performance | Representative active interiors meet measured budgets on target hardware |
| Accessibility | Prompts, contrast, occlusion transitions and localized text remain usable |
| Regression | Door, loot, navigation and save changes do not break adjacent systems |

### 21.1 Required edge cases

- Save while a door is mid-animation; restore to a canonical open or closed state.
- Save after a door is damaged but before its visual effect completes.
- Two actors attempt to traverse a doorway in opposite directions.
- Player exits while an AI actor is entering.
- A searchable fixture is interacted with repeatedly or by interrupted actions.
- A destructible segment changes navigation while an actor is approaching it.
- The camera crosses an interior threshold during a floor transition.
- A room becomes inactive and later reloads with persistent changes.
- A definition version is missing or intentionally invalid.
- A save references a building instance whose placement is no longer valid.
- Repeated restore does not emit sound, duplicate debris or regenerate loot.

## 22. MVP 0.1 boundary

This document is not permission to implement the full building system during MVP.

The MVP building implementation is limited to the approved `MVP.md` requirements:
- one small connected neighborhood;
- one home/safehouse and a few limited buildings;
- readable streets and routes;
- building entry and exit;
- basic door and searchable-container interactions;
- collision and navigation sufficient for the approved player/zombie loop;
- only the persistence required to complete and restore the MVP session.

Explicitly deferred from MVP:
- general partial structural destruction;
- systemic breakable windows unless separately required by an approved acceptance criterion;
- multi-floor building simulation as a general feature;
- procedural floor-plan generation;
- city-scale interior streaming and distant building simulation;
- broad building catalogs and signature landmarks;
- player construction/reconstruction of complete buildings;
- advanced environmental transfer between rooms;
- systemic sound propagation through complex building graphs.

If an MVP test scene needs a simple blocked/unblocked door or a fixed interior layout, implement only that minimal behavior. Do not build a generalized destruction framework to support a single test fixture.

## 23. Dependencies and handoff contracts

- **World & District:** supplies placement, category, district identity and deterministic instance identity.
- **Art & Animation:** supplies modular kits, exterior/interior assets, damage variants, LOD and occlusion group authoring.
- **Player & Interaction:** supplies interaction validation, player arrival anchors and control handoff.
- **Camera & Visibility:** consumes room/floor context and occlusion groups; presentation-only.
- **Navigation & AI:** consumes static geometry, portal links and bounded blocker changes.
- **Audio & Zombie Perception:** consumes sound event metadata and portal/material transmission profiles.
- **Loot & Economy:** owns container contents, item transfer and loot determinism.
- **Crafting & Construction:** owns repair work orders and permitted reconstruction.
- **Persistence:** owns atomic save, identity/version validation, restore ordering and compatibility behavior.
- **UX/UI & Localization:** owns prompts, state communication, accessible feedback and translated strings.
- **QA:** owns reproducible fixtures, regression coverage and target-machine measurements.

Cross-system changes require an explicit contract update and regression review. A building content change must identify affected rooms, portals, anchors, navigation, audio, loot, quests and saves.

## 24. Open design and content work

These are production tasks, not immediate Product Owner questions unless a proposal changes approved direction:
- implement the finite 18-archetype roster and the room/portal/fixture grammar mapped in BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §18; do not create a second building roster;
- build a small modular interior kit and authored floor-plan grammar for the selected level briefs;
- select and validate a bounded set of destructible component types;
- tune door/lock/barricade frequency and resource requirements against the existing access and economy contracts;
- define room-level environmental transfer only if playtests demonstrate value;
- establish exact per-tier art, physics, navigation and memory budgets;
- validate multi-floor camera/occlusion behavior on the target hardware;
- decide which building changes are meaningful enough to persist;
- create seed fairness tests for progression-critical interior resources.

The active building-archetype count is 18. Exact building-instance count, authored placement, unique landmark assets, final durability values, loot outcomes and structural material strengths remain level-design/production or balance deliverables; they must not be used to expand the archetype roster without a product decision.

## 25. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain the product authority.
- `TECHNICAL_ARCHITECTURE.md` and the approved P0 plan govern current technical implementation.
- This document remains Proposed until explicitly reviewed and approved by the Product Owner.
- Any change to approved enterable-building expectations, camera identity, destruction philosophy or MVP scope requires Product Owner approval.
- Detailed building catalogs and balance data should be versioned separately from this system specification.
- No document status implies implementation, testing, performance validation or release readiness.

---

**End of document.**
