# AFTER ZERO — Actor Movement, Collision & Camera Profile Contract

- Version: 0.1
- Document status: **PROPOSED SYSTEM CONTRACT — NOT IMPLEMENTED**
- Scope: Player, zombie and survivor movement-profile ownership; collision-envelope authoring; traversal constraints; animation/collision synchronization; elevated oblique camera constraints; blockout measurement and validation.
- Authority: GDD.md, ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md, ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md, CHARACTER_BIBLE.md, and the building/level-brief source.
- This document does not approve new movement mechanics, numerical actor dimensions, final speeds, camera distances, or MVP expansion.

## 1. Purpose and authority

Building dimensions must be derived from the actual actor profiles that use them. This document establishes a shared authoring contract and identifies the missing values that must be supplied by the owning system specifications.

The contract separates:
1. **Gameplay capability** — what an actor is allowed to do.
2. **Collision envelope** — the physical volume used for collision and navigation.
3. **Visual representation** — mesh, proportions, posture and animation.
4. **Navigation profile** — which routes and transitions an actor can traverse.
5. **Camera presentation** — what the player can see and understand from the approved view.

These are related but not interchangeable. Character mesh bounds do not define collision size; an animation does not grant traversal capability; a navigation region does not prove physical clearance.

## 2. Evidence-backed profile baseline

| Actor | Established design direction | Movement capability currently supported by source | Collision / navigation values |
|---|---|---|---|
| Player | Ordinary survivor; elevated third-person oblique / isometric-readable view | Idle, start/stop/turn, walk, fast movement, stealth movement; run remains conditional/not established as a mandatory capability | Numeric capsule dimensions, crouch profile, step-up, slope, turning radius, acceleration, braking and speed are not specified |
| Zombie, healthy/functional | Distinctive slow-walking infected; zombies never run | Shuffle / slow walk, turn, approach and pursuit; navigation only through physically valid traversable paths | Numeric capsule, walk speed, step-up, slope, turning radius and door clearance are not specified |
| Zombie, impaired | Damage changes appearance, movement, balance, pursuit and attack capability | At 1–50 HP, movement speed is reduced by 20% and attack recovery increased by 20%; further limb-specific capability loss requires an explicit justified damage event | Each supported impairment needs an explicit movement/collision capability mapping; no inferred crawling profile from appearance alone |
| Zombie, incapacitated | No meaningful movement/attack capability | Remains incapacitated unless a supported recovery transition exists | No standing traversal profile while incapacitated |
| Survivor NPC | Shared NPC locomotion and task movement | Locomotion, work, interact, alert/evade; detailed movement envelope and speed are not specified | Numeric collision and navigation values are not specified |

### 2.1 Rules already established by authoritative sources

- Player camera direction is elevated third-person oblique / isometric-readable, with free 360-degree rotation, adjustable distance and smart obstruction handling. First-person and over-the-shoulder are not the primary presentation.
- Player movement presentation includes walk, fast and stealth locomotion. Stealth movement is slower and substantially quieter, but not silent; it has no independent time limit and does not itself add fatigue.
- Zombie locomotion remains a slow-walk movement model. Zombies never run.
- Zombie navigation must use physically valid routes, collision geometry and traversal constraints. Navigation failure must not produce wall penetration or teleportation.
- Zombie damage can affect movement and balance. The documented 1–50 HP band reduces movement speed by 20%; other capability losses require explicit supported damage events.
- Animation is presentation, not movement authority. Prefer predictable code-driven movement with animation presentation for MVP/target hardware unless a tested use case justifies root motion.
- Character-specific mesh proportions must remain separate from gameplay collision dimensions.
- Doors, walls, windows, cover, navigation and collision must agree. Zombies never enter buildings through windows.

These are design constraints, not evidence that corresponding runtime behavior has been implemented or validated.

## 3. Profile ownership and data contract

Each actor movement profile should be versioned and owned by the system responsible for its gameplay truth. At minimum, the profile must expose:

| Field | Meaning | Owner |
|---|---|---|
| profile_id / profile_version | Stable profile identity and revision | Actor/system owner |
| collision_shape_type | Shape family used for physical collision | Physics/actor implementation |
| standing_height / effective_height | Collision height in each supported posture | Actor/physics |
| horizontal_radius_or_diameter | Effective horizontal collision envelope | Actor/physics |
| posture_profiles | Supported standing, crouched, crawling, downed or incapacitated states; only where explicitly supported | Actor gameplay owner |
| movement_modes | Exact supported modes (walk, fast, stealth, shuffle, impaired, etc.) | Actor gameplay owner |
| speed_by_mode | Tuned speed for each supported mode | Actor movement owner |
| acceleration / braking | Start, stop and reversal response | Actor movement owner |
| turn_rate / turning_envelope | Rotational and swept movement constraints | Actor movement owner |
| max_step_up / max_slope | Traversable step and slope limits | Movement/navigation owner |
| stair_or_ramp_policy | Supported vertical transition behavior | Movement/navigation owner |
| local_avoidance_envelope | Space required for avoidance and opposing traffic | Navigation owner |
| damage_capability_map | Explicit movement changes caused by supported damage states | Health/combat/actor owner |
| camera_visibility_tags | Presentation/occlusion behavior; never changes collision | Camera/presentation owner |

A missing field is **UNSPECIFIED**, not zero, unlimited, or permission to invent a value. A profile may explicitly mark a capability unsupported.

## 4. Collision and navigation invariants

1. Collision is derived from the actor profile, not visual mesh proportions or animation pose.
2. The same authoritative collision envelope is used by physical collision, door-clearance checks and navigation validation, subject to documented engine-specific margins.
3. A posture transition changes collision only through an explicit gameplay state transition; visual bending, leaning or hit reaction does not silently shrink the body.
4. Damage-impaired movement uses an explicit capability profile. A damaged appearance alone cannot grant crawling, squeezing, vaulting or alternate traversal.
5. A zombie can traverse only a physically valid route permitted by its current movement/damage profile.
6. Navigation failure results in a grounded behavior (stop, reorient, crowd or investigate another valid stimulus); never teleport or penetrate solid geometry.
7. Door, window, wall, destructible barrier, collision and navigation state must update consistently.
8. Zombies never use windows as entry routes, including open, broken or ground-level windows.
9. Animation cannot move an actor through collision, validate a hit, or change an authoritative movement mode without a gameplay event.
10. Camera fading/occlusion cannot modify collision, navigation, line of sight or sound propagation.
11. The largest actor profile that is legitimately expected to use a shared route determines the default clearance requirement. Exceptions require an explicit narrower supported profile and separate validation.
12. Actor identities and profile versions referenced by persistent world state must resolve through the project's content identity/version contract; transient steering and animation blend data are reconstructed rather than saved as competing actor truth.

## 5. Clearance derivation for building authors

Let:
- Dmax = largest horizontal collision diameter among actors expected to use the route;
- Hmax = largest required collision height for those actors in the posture being tested;
- M = approved per-side tolerance margin for collision safety, animation variance and local avoidance.

These are variables sourced from approved actor profiles, not fixed values in this document.

| Building measure | Derivation | Required validation |
|---|---|---|
| Door clear width | At least Dmax + 2M, then account for door leaf, frame, handle, state and approach angle | Measure the narrowest effective opening in each supported door state |
| Door clear height | At least Hmax plus approved vertical margin | Include lintel, beam, ceiling and hanging fixtures |
| Corridor clear width | At least the largest permitted actor envelope plus margins at every pinch point | Include corners, props, shelves and door projections |
| Opposing actor passing | Sum of both effective actor diameters, margins and required separation | Test player vs zombie and survivor traffic where concurrent use is supported |
| Turning/junction area | Must contain the swept collision envelope plus turning/avoidance margin | Test the tightest 90-degree turn and multi-branch junction |
| Door approach | Must allow alignment, stopping, interaction and turning | Test door-to-corner and door-to-door spacing |
| Interaction approach | Must preserve fixture interaction reach without consuming mandatory egress | Test final collision and interaction envelopes together |
| Room usable area | Fixture footprints + access/interaction envelopes + continuous mandatory route | Overlay all envelopes in one coordinate frame |
| Ceiling/headroom | Hmax plus approved margin over the entire walkable and interaction space | Include lights, beams, pipes, signs and stair soffits |
| Threshold/step | Must not exceed profile max_step_up; otherwise require an approved ramp/transition | Measure final collision geometry, not decorative trim |
| Slope/ramp | Must remain within profile max_slope and movement stability limits | Test ascent, descent, stopping and turning |
| Stair transition | Rise, run, width, landing and headroom must fit the actor's supported vertical traversal profile | Explicit floor/landing endpoints and navigation continuity required |
| Exterior retreat | Preserve the same actor clearance from interior threshold through the exterior approach | Test with yard props, door states and expected threat pressure |

No universal door, corridor, room, ceiling, stair or ramp dimensions are set here. Numeric values must be calculated after the relevant profiles are approved.

## 6. Camera and visual-readability contract

- The camera supports free 360-degree rotation around the player, adjustable distance and smart obstruction handling. Numeric rotation limits, zoom endpoints, field of view and camera height remain unspecified.
- Review every authored room, entry, threshold, stair landing and major interaction anchor across the full supported rotation and distance range once those ranges are defined.
- Player, zombie and critical interactables must remain locatable and distinguishable at normal gameplay zoom.
- Walls and ceilings may use a tested occlusion/fade presentation, but must not reveal unrelated undiscovered spaces or alter gameplay truth.
- Occlusion transitions must avoid flicker, sudden exposure, hidden actors and interaction prompts jumping between adjacent fixtures.
- A camera obstruction must not cause the camera to clip through a wall or conceal a required route without an approved readable fallback.
- Camera tests must include narrow rooms, doorways, overlapping buildings, multi-floor spaces and large props/vehicles.
- A screenshot is not sufficient evidence for collision, navigation, interaction, persistence or performance acceptance.

## 7. Authoring sequence and numeric freeze gate

Numeric building dimensions must not be frozen until this sequence is complete:

1. Actor owner publishes versioned movement/collision profiles for player, supported zombie damage states and survivor NPCs that can enter buildings.
2. Movement/navigation owner publishes step, slope, turning, avoidance, acceleration and braking limits.
3. Camera owner publishes the supported rotation, distance and obstruction envelope.
4. Level design derives doorway, corridor, room, fixture, stair and exterior clearances from those values.
5. Blockout authors provide dimensioned plans, sections, collision overlays and route traces.
6. QA tests the largest applicable actor through the tightest door, corridor, turn, threshold, stair and retreat route, including relevant door and damage states.
7. The profile versions, selected dimensions, test build, settings, hardware and outcomes are recorded together.
8. Only then may values be proposed for approval; a successful prototype does not automatically change Canon or MVP.

## 8. Required validation matrix

| Test ID | Scenario | Pass condition |
|---|---|---|
| ACT-MOVE-001 | Player walk / fast / stealth on representative surfaces | Mode speed, posture, sound and collision match their authoritative profile |
| ACT-MOVE-002 | Player start, stop, reverse and tight turn | No overshoot, jitter, wall penetration or unintended collision shrink |
| ACT-MOVE-003 | Zombie shuffle / pursuit | Zombie remains within slow-walk model; never enters run animation or run movement |
| ACT-MOVE-004 | Zombie impaired movement at documented HP band | Movement speed applies the documented 20% reduction; attack recovery applies documented 20% increase |
| ACT-MOVE-005 | Explicit supported limb-damage state | Only the justified capability changes; visual pose and collision remain synchronized |
| ACT-MOVE-006 | Zombie reaches closed/locked/blocked portal | It respects physical access and navigation; no wall/window bypass |
| ACT-MOVE-007 | Survivor traverses shared building route | Collision and navigation fit the authored survivor profile; unsupported behavior is not assumed |
| ACT-CLEAR-001 | Largest actor through narrowest doorway | Clear opening and approach support valid traversal in each relevant door state |
| ACT-CLEAR-002 | Opposing actor traffic | No deadlock, clipping or penetration where passing is supported |
| ACT-CLEAR-003 | Tightest turn and door-to-corner | Actor completes the turn and interaction without trapping |
| ACT-CLEAR-004 | Threshold, slope, stair and landing | Within profile limits; continuous valid route in both directions where intended |
| ACT-CAMERA-001 | Full 360-degree rotation and supported zoom | Player, threat and required route remain locatable; no severe clipping/flicker |
| ACT-CAMERA-002 | Wall/ceiling occlusion and multi-floor view | Presentation remains readable without changing gameplay visibility or collision truth |
| ACT-PERSIST-001 | Save/load after door/damage/profile state change | Persistent authoritative state restores exactly; transient steering/animation is reconstructed |

A test may be marked NOT APPLICABLE only with a recorded reason. No test is considered passed until executed in a versioned build.

## 9. Unresolved owner deliverables

| Missing decision/data | Owner | Blocking consequence |
|---|---|---|
| Player collision dimensions and supported posture set | Player/Movement | Numeric door/corridor/room clearances cannot be frozen |
| Player speed, acceleration, braking, turning, step and slope | Player/Movement | Route length, stopping distance and vertical transitions cannot be validated |
| Whether a distinct run mode exists in MVP | Product Owner + Player/Movement | Art bible's conditional fast-walk/run slot cannot be treated as approved run capability |
| Zombie base shuffle speed and collision dimensions | Zombie AI / Movement | Zombie route clearance and encounter timing cannot be dimensioned |
| Exact supported zombie impairment profiles and collision changes | Zombie AI + Combat/Health | Damage-state geometry cannot be finalized |
| Survivor movement/collision envelope | NPC/Movement | Shared NPC building routes cannot be fully accepted |
| Camera distance endpoints, FOV and obstruction limits | Camera/Presentation | Numeric camera-aware room/prop layout cannot be frozen |
| Engine/project physics scale and navigation-agent parameters | Technical Architecture | Profile values cannot be translated safely into Godot collision/navigation settings |

## 10. Non-goals and status

- No actor height, radius, capsule size, walk/run/shuffle speed, acceleration, braking, turn rate, step height, slope limit, door width, corridor width, floor height, stair rise/run, camera zoom or FOV is numerically approved here.
- No new crouch, crawl, vault, squeeze-through, jump, sprint, window entry or zombie running mechanic is authorized.
- No new zombie archetype or survivor traversal ability is introduced.
- No room, portal, graph JSON, building count, MVP scope or approved product rule is changed.
- No Godot scene, physics shape, navigation mesh or runtime behavior is implemented by this document.
- This contract is a proposed design/QA specification. All numeric profiles and blockout tests remain open until owned, versioned and validated.
