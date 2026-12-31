# AFTER ZERO — Actor Movement, Collision & Camera Profile Contract

- Version: 0.1
- Document status: **PROPOSED SYSTEM CONTRACT — NOT IMPLEMENTED**
- Scope: Player, zombie and survivor movement-profile ownership; collision-envelope authoring; traversal constraints; animation/collision synchronization; elevated oblique camera constraints; blockout measurement and validation.
- Product/design authority: GDD.md, ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md, ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md, CHARACTER_BIBLE.md, and the building/level-brief source. Implementation baseline: TECHNICAL_ARCHITECTURE.md (within its approved P0/MVP scope). Test ownership and evidence: QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md §13.6. Neither technical architecture nor QA may expand or override approved product behavior.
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


### 6.1 Camera presentation and gameplay-truth separation — Proposed evidence contract

For camera/occlusion validation, apply the companion `BUILDING_CAMERA_LIGHTING_VISIBILITY_AUDIT.md`:
- Camera fade/hide is presentation-only. It never changes collision, navigation, zombie/survivor line of sight, sound propagation, interaction eligibility or discovery state.
- Review the full supported rotation and zoom range at every authored entrance, threshold, stair landing and major interaction anchor.
- Use the smallest useful stable semantic occluder group; prevent flicker, stale transparency, actor disappearance, prompt switching and unrelated-room reveal.
- Roof/upper-floor fade does not remove physical floors or create vertical traversal.
- Floor assignment and vertical transitions require placed-instance evidence; a floor cap or stair room archetype is not proof.
- All camera and occlusion numeric parameters remain tuning inputs until tested in a versioned scene.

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

The central QA register mirrors these test IDs in `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md` §13.6. This contract defines profile-specific pass conditions; the QA plan owns central traceability, evidence recording and execution status. Adding or maintaining a case does not mean it has been run.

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
| Validate the GDD-aligned Proposed movement bands and profile-specific NPC values through controlled movement/pursuit tests | Product Owner + Player/Movement + Zombie AI | Point candidates remain Proposed until measured and explicitly reviewed; no physical geometry freeze before collision/traversal evidence |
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


## 11. Initial numerical tuning hypothesis — PROPOSED / NOT CANON

This section supplies a practical first-prototype starting point so movement, blockout and camera tests can be planned. Every value below is a **tuning hypothesis**, not an approved product rule, final physical specification, or evidence of runtime implementation. The profile owner may revise it after controlled testing. Do not use these values to freeze building dimensions before collision and traversal validation.

### 11.1 Candidate starting values

| Parameter | Player | Zombie (functional) | Survivor NPC | Candidate rationale / status |
|---|---:|---:|---:|---|
| Standing collision height | 1.78 m | 1.78 m | 1.75 m | Initial human-scale capsule hypothesis; validate against final body proportions and headroom |
| Horizontal collision radius | 0.34 m | 0.36 m | 0.34 m | Allows readable separation without oversized corridor demand; validate at doors and crowd contact |
| Normal walk / shuffle speed | 2.50 m/s | 0.60 m/s | 1.35 m/s | Player point candidate is the midpoint of GDD's 2.3–2.7 band; zombie point candidate remains within 0.55–0.75; survivor NPC remains profile-specific Proposed |
| Fast player movement | 4.10 m/s | Not supported | Not specified | Midpoint of GDD's 3.8–4.4 Proposed band; fast movement is not a separate Run/sprint state; MVP inclusion remains governed by MVP.md |
| Stealth player movement | 1.40 m/s | Not applicable | Not specified | Midpoint of GDD's 1.2–1.6 Proposed band; preserves the approved stealth/noise trade-off |
| Zombie stimulated movement | Not supported | 0.85 m/s | Not specified | Midpoint of GDD's 0.75–0.95 Proposed band; limited reaction increase, never a run state |
| Zombie injured movement (1–50 HP) | Not supported | 0.48 m/s | Not specified | 0.80 × 0.60 m/s; within GDD's 0.30–0.50 Proposed band; arithmetic only, not a new damage rule |
| Acceleration | 7.0 m/s² | 3.0 m/s² | 6.0 m/s² | Responsive player control; heavier, less reactive zombie onset |
| Braking deceleration | 9.0 m/s² | 4.0 m/s² | 8.0 m/s² | Test stopping distance near doors, fixtures and attack ranges |
| Maximum turn rate | 540°/s | 240°/s | 420°/s | Responsive player orientation; slower zombie turn supports readable threat approach |
| Step-up candidate | 0.22 m | 0.18 m | 0.20 m | Must not imply vaulting or climbing; test only ordinary walkable thresholds |
| Maximum walkable slope | 30° | 25° | 28° | Conservative initial traversal envelope; validate ascent, descent and lateral stability |

**GDD alignment — Proposed, not approved:** the point candidates above are selected within the controlling product-level bands in GDD §19.3.1 for first-prototype planning: player walk 2.50 m/s within 2.3–2.7; fast movement 4.10 m/s within 3.8–4.4; stealth 1.40 m/s within 1.2–1.6; zombie shuffle 0.60 m/s within 0.55–0.75; stimulated zombie 0.85 m/s within 0.75–0.95. The existing 1–50 HP 0.80 multiplier yields 0.48 m/s from the 0.60 m/s zombie candidate, within GDD's 0.30–0.50 injured band. Survivor NPC 1.35 m/s remains a profile-specific Proposed value because GDD does not define a separate survivor speed band. These are unvalidated point candidates, not final physical specifications or Canon values. Confirm through controlled movement/pursuit tests before tuning or blockout dimensions freeze. No distinct Run/sprint mode is added.

The existing zombie impairment rule remains unchanged: at 1–50 HP, apply the 0.80 movement multiplier to the current valid movement speed. At the proposed 0.60 m/s functional candidate, this yields 0.48 m/s. This is a consistency calculation only; it does not establish a new damage rule. Further capability loss remains tied to explicit supported damage states.

### 11.2 Initial test ranges

Use these bounded ranges for the first controlled tuning pass; do not silently widen them to make a scene pass:

| Parameter | Initial exploration range |
|---|---:|
| Player standing height | 1.70–1.85 m |
| Player collision radius | 0.30–0.38 m |
| Zombie standing height | 1.70–1.90 m |
| Zombie collision radius | 0.32–0.42 m |
| Player walk speed | 2.3–2.7 m/s |
| Player fast movement speed | 3.8–4.4 m/s |
| Player stealth speed | 1.2–1.6 m/s |
| Zombie shuffle speed | 0.55–0.75 m/s |
| Zombie stimulated speed | 0.75–0.95 m/s |
| Zombie injured speed (1–50 HP) | 0.30–0.50 m/s |
| Survivor walk speed | 1.20–1.50 m/s |
| Player acceleration | 5.0–8.0 m/s² |
| Player braking deceleration | 7.0–10.0 m/s² |
| Player turn rate | 420–600°/s |
| Zombie turn rate | 180–300°/s |
| Step-up | 0.15–0.25 m |
| Walkable slope | 20–30° |

These ranges are for sensitivity testing, not a guarantee that every combination is physically or visually acceptable. Test a small representative set rather than exhaustively combining every endpoint.

### 11.3 Camera starting hypothesis

| Parameter | Initial candidate | Exploration range | Status |
|---|---:|---:|---|
| Perspective vertical FOV | 50° | 45–55° | Proposed; technical architecture currently identifies perspective Camera3D as the first comparison baseline |
| Follow distance | 12.0 m | 8.0–16.0 m | Proposed; aligned with GDD §19.3.1 starting value/range |
| Camera elevation above horizontal | 50° | 45–55° | Proposed; aligned with GDD §19.3.1 camera-angle baseline; FOV remains a separate parameter |
| Follow smoothing time constant | 0.18 s | 0.12–0.30 s | Proposed; avoid input-lag sensation |
| Rotation | Full 360° | Fixed by current design direction | Existing direction; numeric speed/sensitivity still tunable |

The camera numbers are an initial visual-test setup only. They must be checked in open streets, small rooms, doorways, multi-floor interiors and against imminent threats. If perspective distortion at the near/far range harms navigation readability, compare the orthogonal presentation already permitted as a configurable visual test; do not silently replace the approved camera identity.

### 11.4 Derived movement checks

At the candidate player walk speed (2.50 m/s), fast movement speed (4.10 m/s), stealth speed (1.40 m/s), and zombie shuffle speed (0.60 m/s):
- Fast movement is approximately 1.64× walk speed.
- Stealth movement is approximately 0.56× walk speed.
- Zombie shuffle is approximately 0.24× player walk speed and 0.15× fast movement speed.
- Stimulated zombie movement at 0.85 m/s remains below player stealth movement; the 0.48 m/s injured candidate follows the existing 0.80 multiplier.
- The zombie remains slower than the player in all currently proposed player movement modes; this is a balance hypothesis and must be tested in pursuit scenarios with obstacles, turns and only those fatigue/encumbrance modifiers that are actually in scope.

For an idealized constant-speed 10 m unobstructed route, the corresponding travel-time estimates are 4.0 s (player walk), about 2.4 s (fast movement), about 7.1 s (stealth), 16.7 s (zombie shuffle), 11.8 s (stimulated zombie) and about 20.8 s (injured zombie). These are arithmetic planning examples only; they exclude acceleration, braking, turning, path detours, attack wind-up, collision and frame-time effects.

### 11.5 Performance-aware first prototype

The reference target remains the QA plan's i3-1005G1 / approximately 4 GB RAM / Intel UHD machine, with 40 FPS minimum and 50 FPS preferred. This implies a 25 ms frame budget at 40 FPS and a 20 ms frame budget at 50 FPS. The target resolution/settings combination must be recorded; 1080p is not mandatory.

For the first movement/camera prototype:
- Use the existing architecture baseline: player and zombie roots are `CharacterBody3D`; movement and collision remain root-owned.
- Use code-driven movement with animation presentation; do not add root-motion dependency.
- Keep the MVP neighborhood as one authored connected scene; do not add world streaming or procedural city simulation.
- Keep initial MVP zombie avoidance/crowd simulation disabled unless measured collision/navigation tests demonstrate it is required.
- Use the existing controlled perception interval and physics navigation update; do not add per-render-frame global searches.
- Profile one player, one zombie, then a small controlled encounter and the representative route; record frame-time distribution, memory and settings, not only average FPS.
- Do not set a full-product memory budget or maximum actor count without representative profiling.
- A movement/camera scene passing does not prove the full game meets 40/50 FPS.

### 11.6 Decision gates and unresolved approvals

1. **Movement prototype gate:** compare the candidate player walk/fast/stealth speeds, zombie shuffle/stimulated/injured bands and survivor-NPC profile over measured routes with repeatable start/stop/turn trials.
2. **Threat fairness gate:** verify that the slow zombie remains threatening through positioning, sound, numbers and environmental pressure without needing to run. If the player can trivially disengage in every representative encounter, tune encounter composition and route constraints before changing zombie identity.
3. **Traversal gate:** test the candidate collision capsules through the narrowest authored doorway, corridor, corner, threshold and interaction approach. Only after this may the building team derive provisional clearances.
4. **Camera gate:** evaluate the proposed FOV/distance/elevation across the full 360-degree rotation, indoors/outdoors, and at the intended display resolution.
5. **Performance gate:** capture warm and cold runs on the actual reference laptop with the exact build, resolution, settings, actor counts, route and frame-time distribution.
6. **Product Owner gate:** any proposal to make fast movement a formal run/sprint ability, add crouch/crawl/vault/jump, change zombie locomotion identity, or alter MVP scope requires explicit approval.

Until these gates are completed, every value in §11 remains **PROPOSED / NOT CANON**. The numeric-freeze gate in §7 remains in force.
