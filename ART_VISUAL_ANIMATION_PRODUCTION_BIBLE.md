# AFTER ZERO — Art, Visual Identity & Animation Production Bible

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: approved GDD.md, DECISIONS.md, MVP.md and approved P0 technical architecture.
- Scope: visual production principles, environment/character/prop art, animation, lighting, materials, VFX, asset pipeline, content tiers and visual QA.
- MVP boundary: this document does **not** expand MVP 0.1 and does not authorize final-art production in P0.
- Target: Windows PC, Godot 4.8 Stable, Compatibility Renderer, GDScript; low-end target hardware is a mandatory production constraint.

> This bible turns the approved Stylized Realistic 3D identity and camera direction into a proposed art-production framework. It does not approve a final palette, city location, character designs, named asset roster, polygon budgets, texture resolutions, animation counts or a final rendering technique. Those require prototypes and target-machine evidence.

## 1. Purpose and visual identity

AFTER ZERO is a grounded 3D survival game set several months after civilizational collapse. Its visual identity must balance:
- recognizable contemporary human environments;
- believable wear, abandonment and adaptation;
- readable threats and navigable spaces from an elevated oblique camera;
- emotional human presence and the possibility of rebuilding;
- visual richness with strict performance discipline.

The approved art direction is **Stylized Realistic 3D**. The game is not Pixel Art, generic low-poly, cubic voxel or 2D. Stylization is used to support readability, production consistency and performance; it must not erase material credibility or the grounded tone.

The player camera is Elevated Third-Person Oblique / Isometric-readable, with free 360-degree rotation around the character, adjustable distance and smart obstruction handling. First-person and over-the-shoulder views are not the primary presentation.

## 2. Authority and precedence

1. Approved product decisions in GDD.md and DECISIONS.md control identity and experience.
2. MVP.md controls the approved vertical-slice content boundary.
3. TECHNICAL_ARCHITECTURE.md controls current P0 technical constraints.
4. This bible proposes production methods and quality standards.
5. Visual prototypes and performance measurements inform iteration but do not silently alter approved product identity.

### 2.1 Approved constraints

- Stylized Realistic 3D identity.
- Elevated Third-Person Oblique / Isometric-readable camera.
- Smart camera follow, free 360-degree rotation and adjustable distance.
- Indoor readability through controlled fading, transparency or hiding of obstructing geometry.
- One compact, connected fictional city with exactly four functional map areas; service-use categories are not additional districts.
- Most buildings should be enterable, but not every building needs a complete interior.
- Partial, purposeful destruction rather than full physical collapse of every structure.
- Character customization includes gender, face, hair and base clothing, with later appearance changes through clothing/equipment.
- The world should feel worn and credible; hope and human rebuilding remain visually present.
- Performance and readability take priority over unnecessary simulation or detail.

### 2.2 Proposed details

Palette, color scripts, material response, geometry density, character proportions, animation style, camera parameters, VFX, asset budgets and production tiers in this document are proposals.

## 3. Visual pillars

1. **Grounded stylization:** believable form and material cues, selectively simplified for readability and performance.
2. **Camera-first composition:** silhouettes, landmarks, interaction points and threats remain readable from the gameplay camera.
3. **Material storytelling:** wear, damage, repairs, weathering and reuse communicate history.
4. **Human-scale contrast:** personal spaces, community activity and traces of ordinary life counterbalance urban decay.
5. **Functional art:** every high-cost detail must support navigation, gameplay, identity or narrative.
6. **Consistent world logic:** exterior, interior, props, lighting and damage states agree.
7. **Selective destruction:** damage is authored and purposeful, not unrestricted physics.
8. **Scalable fidelity:** near-player assets receive detail; distant assets use efficient silhouettes and material grouping.
9. **Accessibility and clarity:** color and VFX do not obscure essential information.
10. **Production sustainability:** modular kits and reuse support a coherent large world without asset sprawl.

## 4. Visual non-goals

- Photorealism at any performance cost.
- Generic low-poly or voxel presentation.
- Pixel-art or 2D visual identity.
- Unrestricted procedural asset generation without authored quality control.
- Full destructible buildings and soft-body simulation.
- Unique bespoke interiors for every building.
- High-frequency surface detail that is invisible at the gameplay camera.
- Excessive post-processing that harms readability or low-end performance.
- Visual effects that communicate mechanics not supported by gameplay systems.
- A fixed real-world city or climate before it is approved.
- Final-art requirements for P0 technical blockout.

## 5. Visual hierarchy and camera readability

### 5.1 Primary gameplay view

All critical art assets must be evaluated at the actual elevated oblique gameplay camera, not only in close-up editor views.

Priority hierarchy:
1. player silhouette and current action;
2. immediate threats and attack/contact readability;
3. traversable ground and route boundaries;
4. doors, containers and valid interaction targets;
5. nearby cover and visibility blockers;
6. navigation landmarks and building identity;
7. environmental storytelling and decorative detail.

Decorative elements must not visually compete with higher-priority gameplay information.

### 5.2 Silhouette and scale

- Player, zombie and key interactables need distinct silhouettes at normal gameplay zoom.
- Important body parts and equipment must not merge into one unreadable shape.
- Zombie damage states must be visually consistent with actual capability changes.
- Scale relationships between doors, furniture, vehicles, characters and world geometry must remain coherent.
- Do not rely on tiny texture details to distinguish important objects.

### 5.3 Camera rotation and distance

Assets and environment compositions must remain readable through the approved 360-degree camera rotation. Avoid relying on a single fixed view to hide weak geometry or reveal a mandatory route.

The camera may adjust distance and obstruction handling, but assets must not assume that the camera always occupies one exact position.

### 5.4 Occlusion and interiors

- The player and nearby threats must remain locatable when walls or ceilings obstruct the camera.
- Obstruction fading/transparency must preserve enough geometry to understand room layout.
- Fading must not make enemies or interactables disappear unpredictably.
- Occlusion transitions should avoid rapid flicker as the camera crosses thresholds.
- The chosen method must be tested with overlapping buildings, narrow rooms and doorways.
- Do not create a general-purpose expensive world-visibility framework before the MVP prototype demonstrates need.

## 6. Color, value and material language

### 6.1 Palette strategy

The palette should be built around environmental identity and visual hierarchy, not a universal brown/grey apocalypse filter.

Proposed palette families:
- neutral structural materials: concrete, plaster, brick, asphalt and weathered metal;
- organic materials: soil, wood, foliage and water;
- human traces: textiles, household objects, signage and personal color accents;
- threat readability: controlled contrast for infected silhouettes and critical interactions;
- rebuilding cues: repaired, maintained or repurposed areas that contrast with neglected surroundings.

The broad city-area identities and proposed reference swatches are now defined; final color scripts and material response remain subject to integrated visual-prototype review.

**Proposed compact reference palette — full-game starting point, not a rigid color code for map areas:**

| Role | Reference color | Hex |
|---|---|---|
| Weathered structural concrete | Warm neutral stone | #8D8B82 |
| Asphalt / deep structural shadow | Charcoal slate | #454B4D |
| Aged metal | Muted steel | #69716E |
| Weathered brick | Desaturated brick | #8A6658 |
| Timber / worn wood | Dark natural wood | #77634E |
| Healthy / unmanaged vegetation | Muted olive | #687550 |
| Dry soil / dust | Earth ochre | #927B59 |
| Water / cool reflections | Muted blue-grey | #617F89 |
| Human-made repairs / lived-in fabric | Faded teal | #5F8581 |
| Rust / aged signage accent | Muted rust | #A06C55 |
| Human warmth / practical light accent | Warm ochre | #C49A5C |
| Interaction/focus accent | Clear amber | #F0C878 |

Area identity uses material/context first and palette second:
- Residential: warm stone, weathered brick and timber; small human-made color traces.
- Central/Commercial: neutral concrete, glass and muted blue-grey/faded signage.
- Industrial/Services: muted steel, charcoal, concrete and localized rust.
- Outskirts: dry earth, muted olive vegetation, timber and open-sky blue-grey.

These values are reference swatches, not mandatory per-object colors. Do not apply a global brown/grey filter, paint all infected green, or make any area identifiable only by color. Critical interaction and threat readability must also use silhouette, value contrast, shape, posture, iconography and placement. Palette variants must preserve readability under daylight, night, rain, fog and indoor lighting. Color-vision accessibility must not rely on red/green distinction.


### 6.2 Value hierarchy

- Walkable surfaces should separate from vertical walls and blocking geometry.
- Interactive objects need clear visual affordances without excessive glowing outlines.
- Threat silhouettes must remain readable in dark interiors and against varied outdoor backgrounds.
- Avoid large areas of equal value that flatten navigation.
- Use color contrast together with shape, edge, material and placement; never rely on color alone.

### 6.3 Material response

Each material family should define:
- base color range;
- roughness/reflectance behavior;
- normal/detail scale appropriate to camera distance;
- wear and damage patterns;
- wetness/dirt response if supported;
- interior/exterior use;
- performance tier and texture reuse strategy.

Do not create unique shader complexity for every prop. Prefer a compact, consistent material library.

### 6.4 Weathering and decay

Weathering should be contextual:
- exposure to rain, sun and wind;
- material age and maintenance;
- human use and repair;
- local contamination or damage;
- post-collapse occupation and scavenging.

Avoid applying the same grunge overlay to every surface. Decay should tell a location-specific story.

## 7. Environment art and city production

### 7.1 Authored structure with controlled reuse

The city uses authored anchors and a coherent four-area framework. The visual pipeline should support:
- authored landmarks and high-value buildings;
- modular building families;
- reusable façade and interior kits;
- area-specific prop and material sets;
- selected procedural variation only where deterministic rules and quality gates exist.

Procedural generation must not produce arbitrary incoherent building entrances, blocked routes or impossible interior/exterior relationships.

### 7.2 Four-area visual identity

The four map areas are:
- Residential;
- Central/Commercial;
- Industrial/Services;
- Outskirts.

Medical, security/watch, agriculture and logistics are building/service-use categories inside these areas, not separate map districts. Each area should have a concise visual profile:

- Residential: weathered plaster/brick, timber, domestic traces and restrained warm accents; keep streets and homes readable rather than uniformly distressed.
- Central/Commercial: concrete, glass, aged signage and faded civic/retail color; preserve clear shopfront and landmark silhouettes.
- Industrial/Services: steel, oxidized metal, concrete and practical work markings; avoid turning the area into a military compound.
- Outskirts: soil, vegetation, weathered wood and more open sky; agricultural and service buildings remain compact and grounded.
- Use one recognizable landmark per area as the primary navigation signature. Do not create additional map districts or elaborate regional sub-zones.
- Area palettes support atmosphere and recognition but are never the sole means of identifying navigation, threat, faction or interaction state.

- building massing and height range;
- street width and block rhythm;
- dominant materials and construction age;
- signage and street furniture;
- vegetation and open-space pattern;
- lighting and night identity;
- damage/abandonment pattern;
- human occupation or adaptation traces.

The exact visual profiles depend on the final city and remain proposed.

### 7.3 Building production tiers

Proposed production tiers:
- **Tier A — Landmark / authored interior:** unique silhouette, authored interior and bespoke narrative/gameplay details.
- **Tier B — Modular enterable:** reusable shell and interior kit with controlled layout variation.
- **Tier C — Exterior / limited access:** credible exterior with limited or no full interior.

These tiers are production tools and should not be exposed as player-facing quality labels.

### 7.4 Interior design

- Interior routes must be readable from the camera.
- Doorways, stairwells and room transitions need clear collision and visibility behavior.
- Furniture placement must preserve traversable space and interaction reach.
- Reusable room modules should vary in layout, clutter and narrative dressing.
- Avoid repeated identical rooms within the same visible block.
- Interiors should have purposeful loot, threat, shelter or narrative value.
- Empty rooms are acceptable where they support pacing or spatial realism, but not as a substitute for useful content in high-value buildings.

### 7.5 Environmental storytelling

Use props, spatial arrangement, damage, signage, personal belongings and repaired objects to imply:
- prior ordinary life;
- evacuation or failed shelter attempts;
- improvised survival;
- human conflict or cooperation;
- local adaptation and rebuilding.

Do not encode critical lore only in a tiny prop that most players cannot see. Environmental clues should have a readable hierarchy and, where necessary, a text/journal support path.

## 8. Props, interactables and destruction

### 8.1 Prop categories

Proposed prop groups:
- structural and architectural;
- household and personal;
- commercial and storage;
- medical and service;
- industrial and maintenance;
- security and defensive;
- natural and environmental;
- gameplay interactables.

Each prop should have a clear purpose: navigation, interaction, resource, cover, narrative, world identity or atmosphere.

### 8.2 Interactable visual states

For each interactable, define:
- idle/available;
- focused or targeted;
- unavailable/blocked;
- active/in progress;
- opened/used;
- damaged or destroyed where applicable.

State changes should be communicated by geometry, animation, material or concise UI feedback. Avoid universal glowing outlines that flatten the world.

### 8.3 Destruction model

The approved product direction is partial, purposeful destruction. Candidate destructible classes:
- doors and locks;
- windows and glass;
- selected barriers;
- selected furniture or cover;
- authored structural sub-elements with clear gameplay value.

Destruction must:
- be tied to a validated gameplay event;
- update collision and navigation consistently;
- preserve stable identity for save/load;
- use bounded debris and effects;
- avoid full building collapse unless a future approved design specifically authorizes it.

### 8.4 Damage states

A destructible asset should define a finite set of authored states rather than arbitrary continuous mesh deformation. Damage state changes should have clear thresholds and persistence semantics.

## 9. Character art and customization

### 9.1 Character identity

Characters are ordinary human survivors, not superhero archetypes. Visual identity should emerge from:
- body proportions and posture;
- clothing and equipment;
- age-appropriate presentation;
- occupation and practical history;
- current condition and environmental context;
- personal details and belongings.

Avoid stereotypes that reduce faction, occupation or personality to one costume.

### 9.2 Player customization

Approved customization categories:
- gender;
- face;
- hair;
- base clothing;
- later clothing/equipment changes in the world.

Proposed production approach:
- modular hair and clothing sets;
- bounded face-shape and feature variation;
- shared skeleton/rig where practical;
- controlled material variants;
- equipment compatibility and clipping review.

Do not promise unlimited sliders, full body morphing or bespoke animation per customization option.

### 9.3 NPC differentiation

Important NPCs need distinctive authored visual signatures. Generic survivors may use modular combinations, but must avoid obvious repeated clones in a small visible group.

Visual variation must be data-driven and reproducible where persistent identity matters. A saved survivor must not change appearance randomly on every load.

### 9.4 Character condition

Visual damage or condition cues must correspond to authoritative gameplay state. Do not show severe injury, infection or exposure symptoms that the gameplay system does not actually apply.

Infection is bite-based and follows the approved timing/treatment rules; visual presentation must not invent fever or weakness stages before the approved infection state requires a visible cue.

## 10. Zombie visual identity

### 10.1 Core identity

The approved direction is one primary classic, instinctive zombie type with limited variation. Avoid fantasy mutations, boss monsters, supernatural abilities or an expanding special-infected roster.

### 10.2 Variation

Proposed variation axes:
- body build and proportions;
- clothing from plausible pre-collapse roles;
- age range and physical presentation;
- damage and decay;
- movement posture and capability state.

Variation must not imply a different gameplay archetype unless one is separately approved.

### 10.3 Damage and capability correspondence

- A damaged leg should visually support the actual movement impairment.
- Head/body damage should be consistent with health and capability rules.
- Falls and recovery animations must match the movement state.
- Detached or damaged body parts must be limited to supported gameplay cases.
- Avoid random gore that does not correspond to a valid hit or state transition.

### 10.4 Readability

Zombie silhouettes and motion must remain recognizable in crowds, shadows, interiors and varied area materials. Distinguish idle, detection, pursuit, attack commitment, hit reaction and incapacitation through animation and posture, not color alone.

## 11. Animation principles

### 11.1 General style

Animation should feel weighted and grounded, with readable anticipation and follow-through. Avoid exaggerated cartoon motion or unnecessarily slow simulation that makes controls feel unresponsive.

### 11.2 Player animation coverage

Proposed core set:
- idle and locomotion;
- walk/fast/stealth locomotion; run remains conditional and must not be authored as an enabled player capability unless separately approved;
- start/stop and turn transitions;
- interaction and pickup;
- door/container actions;
- melee and ranged handling for implemented weapons;
- hit reaction, stumble, fall and recovery;
- rest/safehouse interaction;
- death and session end.

Only the animations required by the current production stage should be created. MVP needs a minimum coherent subset.

**Proposed full-game coverage tiers (shared reusable animation library):**

| Actor | Required gameplay-readable coverage |
|---|---|
| Player | Idle; start/stop/turn; walk, fast and stealth locomotion (run only if separately approved); aim/ready; quick melee, committed melee and shove; firearm fire/reload; interact/pickup/open; evade; hit reaction, fall and recovery; rest/sleep; death/session end. |
| Zombie | Idle variation; slow shuffle; detection/turn; approach/pursuit; attack anticipation/contact/recovery; broad hit reactions; impaired locomotion; fall/downed/recovery; neutralized/death. |
| Survivor NPC | Idle and locomotion; work; interact/use; dialogue/listen; alert/evade; broad injury/fall/recovery; death where the gameplay state requires it. |

- Reuse shared base sets for ordinary survivors; only recurring named characters receive selected identity-specific gestures or performance.
- Zombie damage/capability states must change posture/locomotion only where the authoritative Zombie AI state changes. Do not add a new zombie archetype or cosmetic injury state that has no gameplay counterpart.
- Zombies never run. Pursuit may use a more urgent cadence and posture, but locomotion remains within the approved slow-walk movement model. Zombie attack anticipation/contact/recovery must align with ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md; player melee anticipation/active/recovery must align with COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md. These gameplay documents own timing and hit validation.
- Combat timing is owned by Combat/Weapon systems. Animation must visually communicate anticipation, active contact and recovery without becoming the authority for hit/damage resolution.
- No requirement exists to author every animation variant, frame, facial micro-expression, or unique NPC work loop.


### 11.3 Zombie animation coverage

Proposed core set:
- idle variation;
- walk/shuffle;
- detection reaction;
- pursuit;
- attack anticipation and contact;
- recovery and turn;
- hit reactions by broad damage class;
- fall, downed and recovery where supported;
- incapacitation/death.

Animation state must not claim an attack has landed before gameplay hit validation.

### 11.4 Animation state ownership

- Gameplay state machine owns authoritative action state.
- Animation reads state and presents it.
- Animation events may request a gameplay event only at explicitly validated timing points; they must not independently apply damage or inventory changes.
- Hit windows and interaction commits must have a testable owner and not depend on a visual frame that changes with import settings.
- Missing animation must not break the gameplay state transition.

### 11.5 Root motion and movement

For the MVP and target hardware, prefer predictable code-driven movement with animation presentation unless a tested use case proves root motion necessary. Root motion must not create collision divergence, movement exploits or platform-specific behavior.

## 12. Rigging, skeletons and retargeting

Proposed pipeline:
- use a compact number of shared humanoid skeleton profiles;
- separate character-specific mesh proportions from gameplay collision dimensions;
- validate retargeting on representative body types and clothing;
- define attachment sockets for equipment only where needed;
- avoid excessive bone counts and per-character unique rigs;
- keep facial animation scope proportional to camera distance and dialogue importance.

The final rig and toolchain remain open pending asset tests in Godot 4.8.

## 13. Lighting and time-of-day presentation

Lighting should support navigation, mood and spatial continuity without making the world unreadable.

Proposed rules:
- day/night changes are visible and coherent with the authoritative clock;
- interiors have plausible sources and readable gameplay lighting;
- player visibility and threat readability remain fair;
- darkness should create atmosphere, not require pixel-perfect inspection;
- local light sources have bounded cost and sensible shadow behavior;
- high-cost dynamic shadows are prioritized near the player;
- distant areas use simplified lighting and baked/low-cost techniques where appropriate.

Exact exposure, color temperature, shadow quality and lighting style remain prototype decisions.


### 13.1 Camera readability, lighting fairness and scalable visibility — Proposed acceptance controls

- Review assets at normal gameplay zoom and through the full supported camera rotation/zoom range, not only close-up or a showcase angle.
- Player, nearby threats, traversable ground, portals, interactables and route boundaries retain the Art Bible's priority hierarchy in daylight, dusk, night, dark interiors and relevant weather conditions.
- Lighting and post-processing remain presentation systems; AI perception and Environment own gameplay visibility/attenuation rules.
- Camera fade/hide is presentation-only and cannot change collision, navigation, AI line of sight, sound propagation, interaction eligibility or discovery state.
- Roof/wall/partition/prop occlusion uses the smallest useful stable semantic group and must not reveal unrelated undiscovered spaces.
- Local light and shadow costs remain bounded; prioritize high-cost dynamic shadows near the player and use measured low-cost/baked distant approaches where appropriate.
- Reduced-fidelity fallbacks must preserve silhouettes, value hierarchy, route boundaries and critical interactable cues. No numeric lighting/camera/fade threshold is canonized here.
- See `BUILDING_CAMERA_LIGHTING_VISIBILITY_AUDIT.md` and QA plan §13.5 for the Proposed 18-archetype and 18-global-case evidence matrix.

## 14. VFX and screen-space effects

VFX should be brief, purposeful and bounded:
- impact and debris;
- muzzle flash and projectile feedback;
- dust, rain, fog and weather effects;
- blood and damage feedback where appropriate;
- interaction confirmation;
- selected environmental effects.

Rules:
- VFX must not obscure critical silhouettes or route boundaries.
- Avoid large numbers of persistent particles.
- Prefer low-cost particle counts and short lifetimes on target hardware.
- Screen shake and post-processing must be configurable where practical.
- Avoid excessive motion blur, chromatic aberration, bloom or full-screen distortion.
- A visual effect must not communicate a gameplay state that has not occurred.

## 15. Rendering and technical art constraints

Current technical baseline:
- Godot 4.8 Stable;
- Compatibility Renderer;
- GDScript;
- Windows PC;
- target laptop approximately Intel Core i3-1005G1, 4 GB RAM, Intel UHD Graphics.

### 15.1 Asset budgets

Do not invent universal polygon/texture budgets before profiling. Instead, create measured tiers for:
- hero/player character;
- nearby NPC/zombie;
- common prop;
- interactable prop;
- building shell;
- authored landmark;
- foliage cluster;
- VFX emitter.

Each tier should record:
- triangle/vertex count;
- material and surface count;
- texture dimensions and memory;
- skeleton/bone count;
- animation count and compression;
- shadow participation;
- LOD/culling behavior;
- measured scene impact.

### 15.2 Materials and shaders

- Prefer shared materials and simple shader features.
- Avoid unique shader permutations for minor visual differences.
- Keep transparency usage limited; overlapping transparent surfaces are especially costly and can harm sorting.
- Use texture atlases or shared texture sets where they reduce state changes without creating oversized assets.
- Shader complexity must be profiled in the Compatibility Renderer.
- No mandatory screen-space effect may be introduced without a fallback.

### 15.3 LOD and visibility

- Use authored LODs or simplified distant representations where measured benefit exists.
- Occlusion and frustum culling must not hide gameplay-critical actors incorrectly.
- Small decorative props can be culled at distance.
- Avoid per-object update logic for distant static art.
- Interiors and exteriors should have a predictable visibility policy.

### 15.4 Memory and import

- Import only required assets into the active project.
- Avoid oversized source textures and uncompressed audio/animation data in runtime.
- Use consistent import presets and document exceptions.
- Large source files should not be duplicated across variants.
- Keep temporary source and final runtime assets distinguishable.
- Profile clean import and runtime memory on the target machine.

## 16. Asset identity, naming and versioning

Every production asset should have:
- stable asset ID;
- asset type/category;
- authored version;
- source file and owner;
- intended scene/use;
- dependency references;
- licensing/provenance where relevant;
- import settings;
- LOD/variant relationships;
- performance tier;
- approval status;
- known limitations.

Use consistent naming for source files, imported assets, materials, skeletons, animations, VFX and scene instances. Human-readable names are useful, but stable IDs should be used for persistent gameplay references.

### 16.1 Placeholder policy

P0 and early prototypes may use primitive geometry and temporary assets. Placeholders must:
- be clearly marked as temporary;
- not be mistaken for final art direction;
- not create permanent content dependencies;
- be replaceable without changing gameplay IDs or system contracts;
- remain within the approved test purpose.

Do not spend time polishing a technical placeholder before the gameplay requirement is validated.

### 16.2 Minimum visual/animation asset manifest — PROPOSED

This is a bounded production mapping for the core gameplay-readable visual set. IDs identify reusable assets, not actors, world instances or persistent gameplay records. Each asset must still receive a production revision, source file, owner, import profile, measured tier, provenance and approval record under §16. The manifest does not imply that any asset file has been created.

| Proposed asset ID | Asset family / required coverage | Gameplay authority and trigger | Required variants / readability | Fallback and production gate |
|---|---|---|---|---|
| art.anim.player.locomotion.core.v1 | Player idle, start/stop/turn, walk, fast and stealth locomotion (run only if separately approved) | Player/Movement state changes; animation does not own movement | Directional transitions readable from elevated camera; shared base set | Neutral locomotion placeholder; validate root-motion-off movement and collision |
| art.anim.player.combat.melee.core.v1 | Quick strike, committed strike, shove; anticipation/contact/recovery presentation | Combat action state and hit-window timing | Distinct commitment silhouettes; contact aligns with validated Combat timing | Safe non-damaging placeholder; Combat remains sole hit/damage authority |
| art.anim.player.combat.firearm.core.v1 | Aim/ready, fire, reload, lower/holster | Weapon/Combat action state | Weapon-family compatible; no model-specific animation proliferation | Static ready pose; weapon event still resolves through Combat |
| art.anim.player.interaction.core.v1 | Pickup, inspect, open/close, search, use | Interaction owner confirms accepted action | Reach/hand pose variants only where object class requires them | Generic interaction pose; no item transfer from animation event |
| art.anim.player.injury.core.v1 | Hit reaction, stumble, fall, downed and recovery | Health/Combat result and actor capability state | Broad severity/posture variants; no hidden injury tier | Brief neutral reaction; durable injury remains Health-owned |
| art.anim.player.terminal.core.v1 | Death/session-end presentation | Survival/Health commits terminal outcome | One readable terminal transition; no alternate gameplay state | Fade/pose fallback; no death inferred from animation |
| art.anim.survivor.shared.core.v1 | Shared NPC idle, locomotion, work, interact, dialogue/listen, alert/evade | Character task/AI/Dialogue state | Reuse shared skeleton and role-compatible props; identity gesture optional | Shared idle/work fallback; no bespoke animation per NPC |
| art.anim.survivor.injury.core.v1 | Broad NPC hit, fall, recovery and death presentation | Health/Combat lifecycle result | Shared reusable variants; named characters inherit baseline | Generic reaction; no character death or role transfer inferred |
| art.anim.zombie.shared.core.v1 | Idle, shuffle, detection/turn, approach, slow pursuit, attack anticipation/contact/recovery, hit, fall/downed/recovery, neutralized | Zombie AI state; attack timing remains AI/Combat-owned | Readable posture/capability silhouettes; zombies never run | Shuffle/idle fallback; never show a successful hit before validation |
| art.anim.world.door.interaction.v1 | Door/portal open, close, blocked, damaged and broken presentation | Building/Access authoritative portal state | Reuse by portal family; clear open/closed/blocked silhouette | Static state swap; no duplicate access state |
| art.anim.vehicle.motion.presentation.v1 | Wheel/door/occupant motion cues for three baseline archetypes | Vehicle movement/operational state | Reuse shared rig logic; no new vehicle archetype | Static vehicle body with movement/audio cues; Vehicle owns transform/fuel/condition |
| art.vfx.combat.hit.feedback.v1 | Hit-confirm, armor/contact and broad impact feedback | Combat validated hit result only | Small effect families by material/damage class; restrained screen clutter | Non-blood impact cue; no VFX-driven damage |
| art.vfx.world.breakage.core.v1 | Glass/selected fixture/structure break and debris | World/Building commits break state | Bounded debris and persistent broken-state visual | Static broken mesh/state swap; no repeated break event |
| art.vfx.environment.weather.core.v1 | Rain, storm, snow, fog and wind presentation | Environment weather state | Distance/quality tiers; weather intensity follows authoritative state | Low-cost particles/material state; no gameplay exposure modifier from VFX |
| art.vfx.interaction.feedback.core.v1 | Contextual highlight, selection and blocked-placement preview | UI/Interaction/Construction state | Shape/value/icon cue in addition to color; accessible contrast | Text/icon state; never color-only |
| art.env.area-kit.residential.v1 | Residential shell/material/prop family | Authored building and four-area placement | Warm stone, weathered brick, timber; shared modular kit | Neutral material kit; no fifth map area |
| art.env.area-kit.central-commercial.v1 | Central/Commercial shell/material/prop family | Authored building and four-area placement | Neutral concrete, glass, muted blue-grey signage | Shared neutral kit; no extra commercial district |
| art.env.area-kit.industrial-services.v1 | Industrial/Services shell/material/prop family | Authored building and four-area placement | Muted steel, charcoal, concrete, localized rust | Shared industrial kit; no factory campus |
| art.env.area-kit.outskirts.v1 | Outskirts shell/material/prop/vegetation family | Authored building and four-area placement | Dry earth, muted olive vegetation, timber and open-sky blue-grey | Shared outskirts kit; no sprawling compound |
| art.prop.interactable.common.v1 | Doors, containers, work surfaces, switches and authored access fixtures | Owning World/Inventory/Construction interaction state | Distinct silhouettes and state changes; shared materials/LODs | Static prop plus UI state; no prop-owned gameplay facts |

**Manifest rules**
- Asset IDs are stable, lowercase, language-independent and versioned independently from gameplay definition IDs and save-record schema versions.
- An asset may be shared by multiple actors/instances; each placed or spawned instance references the asset ID but does not become the asset's identity.
- Gameplay authority emits a state/result; the asset presents it. Animation/VFX cannot commit damage, inventory, access, health, construction or vehicle state.
- The same asset must not be assigned to materially different actions if that causes player misrecognition. Variants are added only for a readable gameplay or production need.
- Color is never the only signal for threat, damage, selection, access or interaction. Use silhouette, pose, value, shape, iconography and text as applicable.
- Every asset row remains UNASSIGNED_NOT_SHIP until a source/creator, rights/provenance, production file, import profile, performance measurement, review and approval record exists.

**Production boundary:** the manifest completes the proposed asset-family mapping, not actual modeling, rigging, animation, VFX, licensing, import or performance. No art file or production asset is claimed as delivered.

## 17. Production workflow and gates

Proposed asset workflow:
1. **Brief:** purpose, camera context, gameplay role, visual priority and target tier.
2. **Reference:** gather licensed/reference material without copying protected work.
3. **Blockout:** validate scale, silhouette, route and interaction.
4. **Style test:** validate material, palette and camera readability.
5. **Model/author:** create geometry and modular variants.
6. **Texture/material:** apply shared material language.
7. **Rig/animate:** only where needed.
8. **Integrate:** import into Godot and connect stable IDs/contracts.
9. **Optimize:** profile draw calls, geometry, texture memory and animation.
10. **Review:** art, gameplay, accessibility and performance checks.
11. **Approve:** record asset version and evidence.

### 17.1 Review gates

- **Blockout gate:** scale, route, camera and collision are valid.
- **Visual gate:** style and readability match the approved identity.
- **Gameplay gate:** interaction, damage and state changes are represented correctly.
- **Technical gate:** target renderer, import and performance constraints pass.
- **Content gate:** licensing, localization and asset metadata are complete.

A screenshot alone is insufficient to pass collision, interaction, performance or persistence requirements.

## 18. MVP 0.1 art and animation boundary

MVP requires a coherent, low-cost visual slice:
- one small authored connected neighborhood blockout;
- one player character representation sufficient for movement and interaction testing;
- one zombie archetype representation sufficient for detection, pursuit and attack;
- essential doors, containers and Safehouse representation;
- collision and navigation geometry required by the approved slice;
- minimal feedback animations/effects only where needed for readability.

MVP does not require:
- final city-wide environment art;
- a full character customization system;
- a broad NPC roster;
- final cinematic animation;
- a full destruction system;
- advanced weather/season visual effects;
- vehicle art and animation;
- extensive facial animation;
- procedural city asset generation.

P0 technical blockout is not final art. Do not expand the approved MVP by treating this bible's full-game asset categories as immediate deliverables.

## 19. Visual QA and acceptance

### 19.1 Camera review
- player, zombie and key interactables remain readable at normal gameplay zoom;
- 360-degree camera rotation does not reveal broken or missing environment presentation;
- indoor obstruction handling does not hide the player or important threats;
- route boundaries and walkable surfaces are clear.

### 19.2 Art consistency
- exterior and interior geometry align;
- material scale is consistent;
- area identity is recognizable without arbitrary color coding;
- damage states match gameplay state;
- character appearance persists across save/load;
- repeated modular assets do not create obvious copy-paste patterns in nearby views.

### 19.3 Animation review
- movement matches collision and gameplay state;
- attack anticipation/contact/recovery are readable;
- no visual hit is shown without validated gameplay contact;
- no animation event duplicates gameplay effects;
- transitions do not produce snapping or stuck states.

### 19.4 Accessibility and readability
- important information is not conveyed by color alone;
- effects do not obscure critical threats;
- visual warnings are not dependent on rapid flashing;
- text and UI contrast are reviewed with the UX/UI specification;
- camera and screen effects are tested at intended settings.

### 19.5 Performance review
Record:
- target hardware and OS;
- Godot version and renderer;
- resolution and graphics settings;
- scene and active actor counts;
- triangle/mesh/material counts;
- texture and animation memory;
- frame time and frame rate;
- shadow, transparency and VFX cost;
- reproducible test route and camera conditions.

The 40 FPS minimum and 50 FPS preferred target must be validated in representative scenes on the actual target machine. No art bible can guarantee performance.

## 20. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Close-up art looks good but fails at gameplay zoom | Poor readability | Camera-first review gates |
| Excessive material/shader variety | Low-end rendering cost | Shared materials and measured tiers |
| Every building receives bespoke interior | Unmanageable content cost | Authored/modular/exterior tiers |
| Procedural variation breaks urban logic | Incoherent city | Authored anchors and deterministic constraints |
| Visual damage diverges from gameplay state | Misleading feedback | State ownership and QA |
| Transparency/occlusion flickers | Lost player/threat visibility | Bounded local obstruction system |
| Overuse of VFX/post-processing | Visual clutter and performance loss | Accessibility and target-machine review |
| Asset duplication and unstable IDs | Persistence/content defects | Asset registry and versioned identity |
| Placeholder becomes permanent | Visual quality debt | Explicit placeholder policy |
| Art scope expands MVP | Schedule and integration risk | Explicit MVP boundary |

## 21. Open production decisions

Delegated art/technical-art tasks:
- create a camera-scale visual target scene;
- establish palette and material reference boards;
- define representative player, zombie and environment style targets;
- select modular building kit strategy;
- test indoor visibility/obstruction methods in Godot;
- define measured asset tiers and import presets;
- prototype one representative interior and one exterior block;
- define animation coverage for MVP and later milestones;
- validate Compatibility Renderer lighting, shadows, transparency and VFX;
- create asset registry and provenance process.

Product Owner approval is required if a proposal changes the approved visual identity, camera perspective, zombie identity, world tone or MVP scope.

## 22. MVP protection and change control

- This bible does not authorize a full art pass during P0.
- The approved visual identity remains Stylized Realistic 3D.
- Pixel Art, generic low-poly, voxel and 2D are not substitutes for the approved identity.
- P0 placeholders remain technical blockout only.
- MVP art is limited to what is needed to validate the approved vertical slice.
- Full city production, final customization, broad animation coverage and advanced VFX remain later work.
- Any scope change must state cost, dependencies, performance implications and affected approved decisions before Product Owner review.

## 23. Definition of completion

This bible is ready for production breakdown when:
- every asset family has a role, priority and target camera context;
- environment and character tiers are defined;
- art, gameplay and technical ownership are explicit;
- placeholder replacement is safe;
- animation events cannot bypass gameplay validation;
- import and performance tiers are measured;
- visual QA can be repeated on the target machine;
- final palette and style targets are supported by an integrated prototype.

Document completion is not final-art approval, asset completion, animation completion, performance acceptance or product release approval.
