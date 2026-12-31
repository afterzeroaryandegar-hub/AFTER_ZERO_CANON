# AFTER ZERO — Technical Architecture Baseline

- Date: 2026-12-28
- Status: **Approved under the Product Owner's delegated technical authority for P0**
- Product scope: MVP 0.1 only
- Technology baseline: D-013 — Godot 4.8 Stable, Compatibility Renderer, GDScript
- Target: Windows PC, fully offline
- This document defines technical architecture. It does not expand or amend product scope.

## 1. Authority and constraints

The Product Owner delegated full authority to the Project Director for the technical and architectural matters covered by P0. The decisions below are therefore adopted as the P0 technical baseline. Product identity, MVP scope, and previously approved product decisions remain unchanged.

Hard constraints:
- Windows 10 Pro, Intel Core i3-1005G1 (2 cores / 4 threads), 4 GB RAM, Intel UHD Graphics.
- No hardware or OS upgrade is assumed.
- Development tools and workflows must be lightweight and free where possible.
- 40–50 FPS is a validation target, not a guarantee.
- No implementation, Godot test, or benchmark is implied by this document.

## 2. Architecture decisions

| ID | Decision | Rationale / trade-off |
|---|---|---|
| TA-001 | Use a single Godot project with a modular-monolith structure. | Lowest operational complexity for a single-player offline MVP; no process, network, or service boundaries. |
| TA-002 | Use scene composition and shallow component nodes; avoid deep inheritance. | Keeps actor behavior separable while fitting Godot's scene model. |
| TA-003 | No project Autoloads initially. | Main scene owns session and persistence services; avoids hidden global state. Add an Autoload only if a demonstrated cross-scene lifetime requirement appears. |
| TA-004 | Use typed GDScript, typed signals, and typed collections for production scripts. | Reduces runtime ambiguity and improves editor/static inspection. |
| TA-005 | Separate static definitions from mutable runtime state. | Godot Resources hold authored definitions; runtime state is held by live components / typed runtime objects, not by shared mutable definition Resources. |
| TA-006 | Keep UI as a presentation layer. | UI reads state and sends player commands; it does not own gameplay rules. |
| TA-007 | Use one authored, connected neighborhood for MVP. | No procedural city, chunk streaming, distant simulation, or world-generation framework is needed for the approved vertical slice. |
| TA-008 | Use a small finite-state machine for the single zombie archetype. | Sufficient for Idle, Detect, Pursue, Attack, and Search; excludes group AI and migration. |
| TA-009 | Use a versioned JSON save envelope with validated payload and generation-based recovery. | Human-inspectable, easy to validate, and avoids serializing live Godot objects or SceneTree state. |
| TA-010 | Keep the initial architecture synchronous and single-threaded for gameplay and save orchestration. | The MVP scale does not justify thread coordination; asynchronous work can be introduced only after profiling demonstrates need. |

## 3. Project layout

The following is the canonical target layout for the MVP project:

```text
AFTER_ZERO/
├── project.godot
├── scenes/
│   ├── app/main.tscn
│   ├── world/neighborhood.tscn
│   ├── actors/player/player.tscn
│   ├── actors/zombie/zombie_basic.tscn
│   ├── interactables/door.tscn
│   ├── interactables/loot_container.tscn
│   ├── interactables/safehouse.tscn
│   └── ui/{hud,inventory,pause_menu}.tscn
├── scripts/
│   ├── app/
│   ├── player/
│   ├── survival/
│   ├── inventory/
│   ├── interaction/
│   ├── world/
│   ├── zombie/
│   ├── persistence/
│   └── ui/
├── data/
│   ├── items/
│   └── configuration/
├── assets/
│   ├── models/
│   ├── materials/
│   ├── textures/
│   ├── animations/
│   └── audio/
└── tests/
    ├── unit/
    ├── integration/
    └── fixtures/
```

Do not create placeholder folders or empty scripts merely to match this tree. Create each directory when its first real file is introduced.

## 4. Main scene and ownership

`Main.tscn` is the application composition root:

```text
Main (Node)
├── SessionController (Node)
├── WorldRoot (Node3D)
├── ActorRoot (Node3D)
├── UIRoot (CanvasLayer)
└── SaveCoordinator (Node)
```

Responsibilities:
- **SessionController:** starts a new MVP session, coordinates load/restore order, pause/focus behavior, and session teardown.
- **WorldRoot:** owns the instantiated neighborhood and its static environment.
- **ActorRoot:** owns the Player and active Zombie instances.
- **UIRoot:** owns HUD, Inventory, and Pause presentation.
- **SaveCoordinator:** captures, validates, writes, reads, and validates save snapshots. It does not own gameplay rules.

The Main scene is the only composition root. Child scenes must not assume arbitrary parent/sibling paths; dependencies are supplied through explicit setup methods, exported references, or typed signals.

No global EventBus is created initially. Local interactions use direct typed signals. A global event mechanism may be introduced only when a real cross-scene lifetime need is demonstrated.

## 5. Player, camera, and interaction

### Player scene

Root: `CharacterBody3D`.

Composition:
- collision body and shape;
- visual/model pivot;
- movement controller;
- camera rig;
- interaction controller;
- health component;
- needs component;
- inventory component.

The root owns movement and collision. Components own their respective rules and expose typed methods/signals. Do not add a separate Node for every field or trivial calculation.

Movement is camera-relative on the horizontal plane. The visual body rotates toward movement / action direction without forcing the camera to rotate with it.

### Camera

Use a dedicated elevated oblique camera rig attached to the Player, with adjustable follow smoothing, distance, elevation, and projection parameters. The first implementation uses a perspective Camera3D as the default baseline; projection and framing remain data/configurable so the visual test can compare perspective and orthogonal presentation without restructuring Player.

Exact angle, FOV, distance, and smoothing values are tuning parameters, not canon decisions.

### Interaction

Use a shared typed interaction contract on interactable physics bodies:
- `can_interact(actor)`
- `get_interaction_prompt(actor)`
- `interact(actor)`

Door, loot container, and Safehouse implement the same contract with their own behavior. The Player interaction controller performs a short camera-center ray query, checks player-to-target distance, and presents the current prompt. Gameplay effects are executed by the target, not by UI.

## 6. World and navigation

- The MVP neighborhood is one authored connected 3D scene.
- Static geometry uses static collision bodies.
- Buildings, doors, containers, and Safehouse have stable authored IDs.
- Navigation data is authored/baked for the small static neighborhood.
- No runtime world streaming, procedural district generation, or distant-world simulation.
- Building visibility/interior readability is handled locally by the relevant building/visibility setup; no general-purpose world-occlusion framework is required for MVP.

## 7. Zombie AI

Root: `CharacterBody3D`, with a `NavigationAgent3D` child and a small typed state controller.

States:
1. Idle
2. Detect
3. Pursue
4. Attack
5. Search

Perception:
- vision uses range, facing cone, and line-of-sight checks;
- hearing is stimulus-based (explicit gameplay noise events), not continuous simulation of every sound source;
- perception checks run at a controlled interval rather than every rendered frame;
- navigation path following updates in physics processing while pursuing;
- avoidance/crowd simulation is disabled for the initial single-archetype MVP unless profiling and encounter tests show it is necessary.

The AI stores only the state needed for the current encounter. Group behavior, migration, distant simulation, and persistent city ecology are excluded.

## 8. Survival, inventory, and authored data

- Health, Hunger, and Thirst are separate typed components with explicit methods and typed change signals.
- Need decay is driven by one session-owned game-time source; pause stops progression.
- Safehouse rest advances the same authoritative clock at the approved GDD rest rate where required by the MVP flow. No independent per-component timers.
- Inventory owns runtime stacks and capacity rules. The approved product model is weight/carry-capacity based, not grid/slot based; exact base capacity, equipment contribution and overload effects remain design/tuning values to be validated against GDD and MVP usability evidence.
- Static item definitions are custom Godot Resources stored under `data/items/`.
- Runtime inventory stacks are mutable runtime objects/records; never mutate shared item-definition Resources.
- Item IDs are stable strings and are validated for uniqueness.

No fatigue, temperature, infection, illness, crafting, or community systems are pulled into MVP unless already explicitly included by the approved MVP scope. Their presence in the broader GDD does not authorize MVP implementation.

## 9. Save / Load design

### Save format

Use `user://saves/` for persistent data. Save files contain JSON primitives only; do not serialize Nodes, Object references, PackedScenes, or full Godot objects.

Each save envelope contains:
- `format_version`
- `game_build`
- `world_id`
- `world_content_version`
- `save_sequence`
- `created_at`
- `payload_json` (serialized payload string)
- `payload_sha256`

The checksum is calculated over the exact UTF-8 bytes of `payload_json`, then verified before parsing the payload.

The payload is limited to MVP state:
- Player transform and relevant runtime state;
- Health, Hunger, and Thirst;
- Inventory stacks;
- session/game time;
- changed interactables (doors, containers, Safehouse state);
- active MVP zombie state required to restore the encounter.

Static geometry and authored definitions are not duplicated into the save.

### Write and recovery protocol

1. Capture a snapshot from explicit system save interfaces.
2. Validate required fields, IDs, ranges, and version before writing.
3. Serialize payload once and calculate its checksum.
4. Write to a new uniquely numbered temporary generation file in the save directory.
5. Flush and close; reopen and validate the temporary file.
6. Rename it to its final generation filename.
7. Only after the new generation is validated, retain the newest two valid generations and clean older generations.

The loader scans generations newest-first, verifies envelope, checksum, schema, world/content identity, and payload constraints, then loads the newest valid generation. If the newest is damaged, it attempts the previous valid generation. Unknown schema/content versions fail closed with a clear error; no speculative migration is performed.

Windows rename/replacement behavior and crash-recovery behavior must be verified by automated tests before calling Save/Load reliable. The generation scheme is designed to avoid overwriting the last known-good save.

### Restore order

1. Validate the entire snapshot without mutating the live session.
2. Instantiate the authored neighborhood.
3. Restore world/interactable state by stable ID.
4. Restore Player state and inventory.
5. Restore active Zombie state.
6. Restore session time and enable gameplay.
7. Refresh UI from restored component state.

If validation fails, do not partially apply the snapshot.

## 10. Test strategy

Tests are introduced alongside real systems, not as empty scaffolding.

- **Unit:** health/needs rules, inventory stack rules, interaction eligibility, save schema and checksum validation.
- **Integration:** Player ↔ interactables, Player ↔ Zombie damage/escape, Safehouse rest, full save/load round trip.
- **Regression:** stable IDs, version rejection, corrupted newest generation fallback, duplicate item IDs, pause/focus behavior.
- **Performance:** measured on the actual target laptop at 1366×768 first; 40 FPS minimum design target and 50 FPS preferred remain unproven until measured.

Headless Godot validation is preferred for logic and integration tests where possible. Visual acceptance requires the actual game/editor and evidence; static/Python checks cannot certify visual quality or runtime performance.

## 11. Performance constraints

Initial implementation rules:
- one small authored neighborhood;
- limited active actor count;
- no crowd avoidance or distant AI simulation;
- no runtime procedural world generation;
- simple collision geometry;
- controlled perception cadence;
- avoid per-frame allocations and repeated scene-tree searches in hot paths;
- avoid unnecessary textures/material variants and expensive real-time effects;
- profile before introducing object pools, threads, custom render pipelines, or complex optimization frameworks.

The Compatibility renderer is the approved renderer. Visual features must be evaluated against its capabilities and the actual Intel UHD target.

## 12. Deferred / explicitly excluded architecture

Do not implement during MVP:
- microservices, multiplayer/network layers, cloud services, account systems;
- ECS framework, dependency injection container, global event bus by default;
- chunk streaming, procedural city generation, distant simulation;
- zombie group AI, migration, or full world ecology;
- general-purpose plugin/mod framework;
- generalized quest/event framework;
- advanced crafting, economy, community, legacy, or succession architecture;
- multithreaded simulation or custom engine modules without measured necessity.

## 13. Implementation sequence

P0 — Foundation is complete for its defined scope. The historical P0 implementation sequence and its evidence remain in `P0_EXECUTION_PLAN.md`; the following sequence describes the remaining MVP 0.1 implementation dependencies.

1. **P1 — Core MVP gameplay primitives:** interaction contract, doors/containers/Safehouse anchors, item definitions, scavenging, weight-based inventory, Health/Hunger/Thirst, authoritative session clock, and the minimum integration UI.
2. **P2 — World state and production persistence:** stable authored IDs for MVP interactables, bounded MVP save schema, atomic save/load, restore ordering, integrity validation and recovery.
3. **P3 — Zombie encounter and response choices:** one zombie archetype, bounded perception/search/pursuit/attack, minimal damage/defense, viable stealth and escape.
4. **P4 — MVP content and presentation integration:** compact neighborhood content, essential HUD/Inventory/Pause, essential audio and a complete offline loop.
5. **P5 — MVP acceptance and performance:** execute MVP-AT-01 through MVP-AT-10, verify recovery, benchmark the integrated MVP on the target laptop and obtain Product Owner review.

The dependency-ordered work packages, gates and evidence requirements are detailed in `MVP_IMPLEMENTATION_EXECUTION_PLAN.md`. That execution plan is Proposed and does not amend `MVP.md`.

The phase sequence is an implementation plan, not a claim that P1–P5 have started or passed. Full-product community, legacy, regional simulation, vehicles, agriculture and other systems outside MVP remain deferred.

## 14. Acceptance gates

The architecture is not considered validated until evidence demonstrates:
- project opens and runs with the approved Godot 4.8 renderer;
- all core scenes instantiate without hidden parent assumptions;
- one complete MVP loop works;
- all three zombie response options are viable;
- save/load round-trip preserves the required MVP state;
- corrupt newest save falls back safely;
- no MVP requirement depends on a network or paid API;
- measured performance is reported honestly on the target laptop.

## 15. Official technical references

- Godot 4.8 Camera3D: https://docs.godotengine.org/en/4.8/classes/class_camera3d.html
- Godot 4.8 CharacterBody3D player input / movement baseline: https://docs.godotengine.org/en/4.8/getting_started/first_3d_game/02.player_input.html
- Godot 4.8 NavigationAgents: https://docs.godotengine.org/en/4.8/tutorials/navigation/navigation_using_navigationagents.html
- Godot 4.8 ResourceLoader: https://docs.godotengine.org/en/4.8/classes/class_resourceloader.html
- Godot 4.8 file paths and user:// persistence: https://docs.godotengine.org/en/4.8/tutorials/io/data_paths.html
- Godot 4.8 FileAccess: https://docs.godotengine.org/en/4.8/classes/class_fileaccess.html

## 16. Evidence status

This document is an architecture decision baseline, not implementation evidence. No project files were created, no Godot runtime test was run, and no FPS benchmark was performed as part of authoring this document.
