# AFTER ZERO — Building Camera, Lighting & Visibility Readability Audit

- Status: **PROPOSED DOCUMENTATION AUDIT — NOT CANON**
- Audit date: 2026-12-31
- Scope: camera readability, 360-degree rotation/zoom, wall/roof/partition/prop occlusion, multi-floor presentation, day/night and weather lighting, threat/interactable contrast, visual/gameplay visibility separation, and target-hardware rendering constraints across all 18 building archetypes.
- Sources: `ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md` §6 and §11; `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` §§5, 6.2, 13–15; `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` §§10.1–10.18, 18.10–18.14, §§10.26–10.27 and §10.31; `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` §9; `TECHNICAL_ARCHITECTURE.md` §§5–6; `WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md` §§2–5 and §9; `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` §§11–12; `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json`; QA plan §13.5.
- Evidence class: static cross-document and graph-catalog review. No scene, image, render capture, lighting bake, occlusion group, camera rig, AI perception or runtime behavior was executed or inspected.

## 1. Executive findings

The current design contract already establishes the correct high-level principles:
- Elevated third-person oblique / isometric-readable camera with free 360-degree rotation, adjustable distance and smart obstruction handling.
- Camera and presentation may fade or hide obstructing geometry, but must not alter collision, navigation, AI line of sight, sound propagation or authoritative world state.
- Player, nearby threats, route boundaries, portals and critical interactables must remain readable at normal gameplay zoom.
- Lighting must support navigation and mood; darkness must not require pixel-perfect inspection.
- High-cost dynamic shadows are prioritized near the player; distant areas use simplified/baked or otherwise low-cost techniques where appropriate.
- Building visibility/interior readability is local to the building/visibility setup for MVP; no general-purpose world-occlusion framework is required.
- Weather/environment visibility inputs are owned separately from rendering; rendering does not own zombie detection or exposure.

The audit identifies four substantial evidence gaps:
1. **No placed camera/occlusion evidence:** all 18 semantic graphs remain templates; no authored camera sweep, occlusion group assignment, tested camera envelope or recorded view coverage is linked.
2. **No floor realization:** the graph JSON has no floor-membership or vertical-transition records. The detached/row-house, apartment and small-service-office profiles allow more than one floor, but graph templates remain floor-agnostic. A floor cap is not a floor layout.
3. **No lighting scenario/evidence matrix:** the Art Bible defines principles and prototype-dependent lighting choices, but no archetype-specific daylight/night/interior/weather captures, exposure values, baked-light strategy or measured shadow cost are accepted.
4. **No rendering/gameplay visibility proof:** visual fade, atmospheric fog, actual actor line of sight, interaction targeting and sound propagation need independent owner-level evidence; no single opacity or visibility switch may silently control all of them.

No numeric camera, exposure, color-temperature, light intensity, shadow-distance, fade-opacity or occlusion threshold is approved by this audit.

## 2. Authority and non-negotiable separation

### 2.1 Presentation visibility is not gameplay visibility

Keep these separate:
- **Camera obstruction/presentation:** which meshes are faded, hidden, clipped or simplified so the player can see the controlled character and relevant nearby space.
- **Actor visual perception:** what a zombie or survivor can actually see under its AI/perception rules, including physical occluders and environment visibility inputs.
- **Interaction eligibility:** whether the player can physically reach and interact with a target, using the interaction controller's authoritative query and distance/obstruction rules.
- **Navigation/collision:** physically valid movement and traversability.
- **Sound propagation:** acoustic transmission and attenuation.
- **Discovery/knowledge:** which rooms, routes, actors or information the player has actually discovered.

Changing one of these must not implicitly change the others. A faded wall remains physically present; a hidden ceiling does not create a new route; camera visibility does not grant zombie line of sight; fog rendering does not independently rewrite AI perception; and a visible interactable is not automatically reachable.

### 2.2 Smallest useful semantic occluder

The current source contract calls for the smallest useful semantic occluder group. Apply this at authored room/portal/floor/building boundaries, not as a broad global "make building transparent" switch.

Required invariants:
- Occlusion groups have stable authored identity and revision; they are not derived from scene-node order or mesh names.
- A camera may fade only the obstructing group needed for the current view.
- Fading must preserve enough structural context to understand room boundaries, doors, floors and route continuity.
- Adjacent groups must not flicker, alternate rapidly or cause the selected actor/target to jump.
- An occlusion response must not reveal unrelated undiscovered rooms or future content.
- When the camera exits an occlusion condition, the correct presentation is restored without leaving stale transparency or hidden geometry.
- Camera collision/obstruction handling and geometry fading are complementary; fading must not be used to conceal camera penetration or a broken camera rig.

### 2.3 Lighting and AI fairness

- Rendering luminance, shadow quality and post-processing are presentation controls.
- AI visual detection remains under the AI/perception owner and consumes only its declared environment/perception inputs.
- A dark material or unlit room must not silently make a zombie blind; a bright shader must not grant it sight through a wall.
- Fog and heavy rain may affect zombie sight according to the approved Environment/AI rules; their presentation intensity must not become a second gameplay authority.
- Wind/rain sound masking remains an audio/perception input, not a camera or lighting side effect.
- The player must be able to read immediate threats, attack commitment and traversable routes without receiving unfair information through wall fade.

## 3. Camera coverage and failure modes

The camera must be reviewed across the complete supported 360-degree rotation and supported zoom range, not a single showcase angle. Exact zoom endpoints, FOV, camera height and obstruction envelope remain unresolved tuning parameters. The current perspective Camera3D is a comparison baseline; perspective versus orthogonal presentation remains a visual-test decision.

Required camera review points:
- Exterior approach and entrance threshold.
- Every mandatory room transition and restricted portal.
- Every major interaction anchor.
- Narrow rooms, short corridors, corners and door-to-corner approaches.
- Stair lower landing, stair run, upper landing and floor transition where a multi-floor variant is actually authored.
- Large props, shelves, workbenches, beds, counters, vehicles and animal enclosures.
- Overlapping building shells and adjacent building entrances.
- Exterior retreat route and immediate threat approach.
- Camera close/far endpoints and all rotations that put the player behind structural geometry.

Failure classes to record separately:
1. Player fully hidden or silhouette merged with background.
2. Nearby threat hidden, unreadable or falsely exposed.
3. Required portal/route boundary hidden with no readable fallback.
4. Interactable visible but prompt/selection target is wrong or unreachable.
5. Camera clips through geometry or crosses a wall/ceiling.
6. Occluder flicker, transparency residue or rapid group switching.
7. Fade exposes unrelated room, actor, loot or route.
8. Multi-floor overlap makes the player appear on the wrong floor or hides a valid landing.
9. Camera readability is achieved only by changing collision, AI sight or world state.
10. Visual readability fails at normal gameplay zoom even though close-up editor view looks acceptable.

## 4. Multi-floor and roof presentation gate

The source contract explicitly states that floor assignment is a placement-time requirement. For each multi-floor placed building instance, the level brief must supply:
- stable floor IDs and version;
- floor elevation / walkable-height reference;
- assignment of every instantiated room node to exactly one floor;
- each vertical transition's lower and upper floor IDs;
- stair/ramp/lift identity where the relevant traversal type is authored;
- landing and portal local keys;
- navigation connection and return-path evidence;
- floor/room visibility and occlusion grouping;
- camera review from both floors and across the transition.

The v1 graph JSON currently has no floor-membership or vertical-transition records. The detached/row-house and apartment templates remain floor-agnostic; the small service office also has a 1–2 floor profile cap and must not be assumed to be multi-floor without authored evidence. No upper floor, roof access, stair destination or camera layer may be inferred from a graph node or profile cap.

Roof/upper-floor fade is presentation only:
- It cannot remove the floor from collision/navigation.
- It cannot create a line-of-sight opening for AI.
- It cannot hide an actor on a different floor as if it were on the player's floor.
- It must not expose an unvisited room beneath/above the camera.
- It must preserve structural context around stairs, landings and openings.
- The authored physical floor and stair geometry remains explicit even when a roof/ceiling is faded.

Single-floor archetypes must not receive invented upper floors merely to test the system. Multi-floor test cases are conditional on an actually authored and versioned variant.

## 5. Lighting and environment test basis

The Art Bible requires plausible interior sources, fair player/threat readability, bounded local-light cost and priority for high-cost dynamic shadows near the player. Exact exposure, color temperature, shadow quality and lighting style remain prototype decisions.

Use a bounded scenario set rather than testing every possible combination:
- **L1 — clear daytime:** exterior and interior transition; material/value separation; readable entrances and threat silhouettes.
- **L2 — low-angle daylight / dusk:** long shadows, backlighting and silhouette separation near doors/windows.
- **L3 — night with authored practical lights:** local light pools, dark corners, player/threat readability and plausible light-source placement.
- **L4 — dark interior / lit exterior:** entering and exiting; avoid sudden exposure changes or crushed interior silhouettes.
- **L5 — rain / wet surfaces:** reflected highlights must not erase floor/portal boundaries or interactable shape.
- **L6 — fog / smoke / reduced atmospheric visibility:** world visibility presentation must agree with Environment/AI ownership; dense smoke may limit or fully block zombie visual detection under the Environment/AI rules, while fog and heavy rain reduce detection. Local indoor geometry must not receive an unjustified fog/smoke blanket; rendering density must not independently set AI detection.
- **L7 — mixed interior/exterior occlusion:** camera rotation through doors/windows and building overlaps while lighting contexts change.

Use pairwise or risk-based combinations. Do not create a combinatorial explosion of weather, time, room, material and camera settings. Prioritize night + interior practical lights, dusk + backlighting, rain + reflective ground, fog + exterior approach, dense smoke + partially enclosed/interior sightlines, and a dark-to-lit threshold.

Readability acceptance must use value, silhouette, shape, edge, posture, iconography and placement together. Do not rely on color alone, red/green distinction, bloom outlines or a universal post-process filter. Darkness creates atmosphere but must not require pixel-perfect inspection.

## 6. Rendering performance and scalable fallback

The target hardware baseline is constrained; the current art/technical contracts call for Compatibility Renderer and bounded local effects. No measured rendering budget for this audit exists.

Required profile behavior:
- Prioritize expensive dynamic shadows near the player and immediate gameplay area.
- Use simplified, baked or low-cost distant lighting where valid for the scene and time-of-day design.
- Keep local light count and shadow participation bounded by measured need.
- Avoid persistent high-count particles and mandatory expensive screen-space effects.
- Provide a visual fallback when optional effects are disabled or unavailable.
- Do not cull gameplay-critical actors, doors, routes or interaction targets incorrectly.
- Keep exterior/interior visibility policy predictable.
- Profile the actual target machine at representative camera views, not only an empty test scene.
- Record frame-time distribution, resolution, renderer, shadow/light settings, scene/build hash and camera state. A static lighting proposal is not proof of 40/50 FPS.

Do not solve performance by silently making rooms unreadable, removing gameplay-critical shadows, hiding threats or changing simulation truth. Fidelity scaling must preserve the minimum gameplay-readable hierarchy.

## 7. Eighteen-archetype review register

The floor column reflects the current §18.10 maximum-floor envelope, not an authored floor count. Risk notes are derived from each archetype's stated function and semantic graph; they are not claims about placed geometry.

| Test ID | Building definition | Floor cap | Camera / lighting review focus |
|---|---|---:|---|
| CAMVIS-ARCH-001 | `building.def.residential.starting_home` | 1 | Opening orientation, player silhouette and safehouse-to-street transition. |
| CAMVIS-ARCH-002 | `building.def.residential.community_shelter` | 1 | Shared-hub orientation, sleeping branches, actor separation and exterior retreat. |
| CAMVIS-ARCH-003 | `building.def.medical.small_center` | 1 | Reception-to-treatment transitions and restricted medical-storage legibility. |
| CAMVIS-ARCH-004 | `building.def.commercial.general_grocery` | 1 | Public aisle readability, shelf occlusion and restricted stock access. |
| CAMVIS-ARCH-005 | `building.def.industrial.main_workshop` | 1 | Large bay/workbench silhouettes, tool/storage branches and overhead fixtures. |
| CAMVIS-ARCH-006 | `building.def.industrial.warehouse_storage` | 1 | Long rack aisles, loading zone scale cues and pedestrian/handling separation. |
| CAMVIS-ARCH-007 | `building.def.industrial.municipal_utility` | 1 | Control/utility rooms, equipment occlusion and restricted access cues. |
| CAMVIS-ARCH-008 | `building.def.outskirts.small_farmstead` | 1 | House-to-yard transition, outdoor exposure and isolated site anchors. |
| CAMVIS-ARCH-009 | `building.def.residential.detached_row_houses` | 1–2 per authored unit | Party walls, repeated-unit identity and any authored upper-floor transition. |
| CAMVIS-ARCH-010 | `building.def.residential.small_apartment_block` | 2 | Shared core, per-unit door identity, stair landings and floor-qualified occlusion. |
| CAMVIS-ARCH-011 | `building.def.commercial.local_pharmacy` | 1 | Public counter vs restricted medical storage, without color-only coding. |
| CAMVIS-ARCH-012 | `building.def.commercial.hardware_general_goods` | 1 | Shelf aisles, service node and overlapping prop occluders. |
| CAMVIS-ARCH-013 | `building.def.commercial.small_service_office` | 1–2 | Reception/records corridor and optional corridor-office variant. |
| CAMVIS-ARCH-014 | `building.def.industrial.garage_vehicle_repair` | 1 | Vehicle bay scale, parked-vehicle occlusion and pedestrian retreat. |
| CAMVIS-ARCH-015 | `building.def.outskirts.agricultural_shed` | 1 | Covered work/storage zones, roof/beam headroom and daylight falloff. |
| CAMVIS-ARCH-016 | `building.def.outskirts.roadside_service_stop` | 1 | Exterior approach, service/stock split and optional bay visibility. |
| CAMVIS-ARCH-017 | `building.def.security.small_watch_post` | 1 | Observation sightline, silhouette against sky and safe retreat route. |
| CAMVIS-ARCH-018 | `building.def.industrial.large_shell` | 1 | Exterior shell silhouette; limited-access area only if actually authored. |

All 18 archetypes require a camera/lighting review when a placed variant exists. For exterior-only/limited-access variants, mark interior tests NOT APPLICABLE with the authored tier/variant reference; exterior silhouette, approach, visibility and camera obstruction tests remain applicable.

## 8. Required evidence package per placed variant

A camera/lighting acceptance package must contain:
1. Building definition/version, placed instance ID, graph ID/version and authored variant ID.
2. Stable floor IDs, room-to-floor assignment and vertical-transition records where applicable.
3. Camera rig/build version, projection mode, FOV, zoom endpoints, elevation and supported rotation range used for the test.
4. A recorded 360-degree camera sweep at near and far supported zoom; include entry, threshold, major interaction and threat views.
5. Occlusion-group IDs/revisions and a record of which groups fade/hide for each tested obstruction.
6. Before/during/after views for roof, wall, partition and large-prop occlusion transitions.
7. Lighting scenario ID, time-of-day, weather/environment state, local light configuration, shadow profile and render settings.
8. Player, threat, portal, route and interactable readability observations at normal gameplay zoom.
9. Independent AI line-of-sight, interaction reachability, collision/navigation and sound-propagation evidence where those are part of the test.
10. Target-machine build hash, resolution, renderer, frame-time distribution, memory/render settings and defect references for performance acceptance.
11. Owner, date, test outcome, evidence location and unresolved follow-up for each failure or NOT APPLICABLE case.

A screenshot alone cannot prove AI perception, collision, navigation, interaction, discovery fairness or performance. Static graphs and level briefs cannot pass a runtime camera/lighting test.

## 9. Proposed acceptance matrix

- Camera: full supported rotation and zoom; no severe clipping; player, nearby threat, required route and interaction target remain locatable.
- Occlusion: correct smallest useful semantic group; no flicker/residue; no unrelated room reveal; no change to collision, navigation, AI line of sight, sound or discovery.
- Multi-floor: only authored floor IDs are shown; player and threat floor identity remains legible; stair/landing continuity is preserved; no fade-based physical bypass.
- Lighting: daylight, dusk, night, dark interior, rain and fog scenarios preserve gameplay hierarchy and fair threat readability.
- Accessibility: critical distinctions do not depend on color alone; avoid mandatory excessive bloom, motion blur or full-screen distortion. Camera shake, motion blur, camera sensitivity/smoothing and flashing/lightning comfort controls must follow the UX specification; proposed defaults/options are not promises of implementation until tested.
- Performance: local/distant lighting tiers and fallback are measured on target hardware; no unsupported FPS claim.
- Ownership: Camera/Presentation, Environment, AI, Interaction, Building/Access, Navigation and Audio retain separate authoritative responsibilities.

## 10. Change-control disposition

No camera parameter, FOV, zoom endpoint, exposure value, light intensity, color temperature, shadow distance, fade threshold, occlusion algorithm, floor, graph node, portal, room, building archetype, MVP boundary or Canon decision was changed.

This audit adds a Proposed test/evidence contract only. All camera/lighting/occlusion implementation and placed-variant evidence remain open.

## 11. Validation boundary

- Static cross-document review of 18 graph templates, current building profile caps, camera contract, Art Bible and environment ownership rules.
- Confirmed that the graph JSON contains no floor-membership or vertical-transition records.
- No placed building, room, floor, camera rig, occlusion group, light, shadow, render capture or AI sightline was inspected.
- No Godot/Python execution, lighting bake, camera sweep, occlusion test, AI perception test, accessibility playtest or performance benchmark was performed.
- Status remains Proposed / Not Canon.
