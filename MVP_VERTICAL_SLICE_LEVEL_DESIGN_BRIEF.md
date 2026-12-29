# AFTER ZERO — MVP 0.1 Vertical Slice Level Design Brief

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: approved `GDD.md`, `MVP.md`, `DECISIONS.md`, `TECHNICAL_ARCHITECTURE.md` and `P0_EXECUTION_PLAN.md`.
- Related references: `WORLD_DISTRICT_BIBLE.md`, `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md`, `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md`, `ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md`, `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md`, `AUDIO_MUSIC_SOUNDscape_BIBLE.md`, `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md`.
- Purpose: translate the approved MVP 0.1 requirements into one compact, authored and testable neighborhood layout brief.
- Scope: block layout, player route, Safehouse, a few buildings, scavenging locations, one bounded zombie encounter, stealth/combat/escape options, navigation, interaction anchors, save-state expectations and level QA.
- MVP boundary: this brief only proposes how to realize existing MVP requirements. It adds no new system, platform, feature or acceptance criterion.
- The P0 blockout is a completed technical test space. This brief is for the later MVP gameplay neighborhood and does not retroactively change P0-03.

## 1. Design objective

The MVP neighborhood must demonstrate the complete approved loop in a small space:

**Start at home → leave the Safehouse → explore and scavenge → encounter one zombie archetype → choose combat, stealth or escape → manage Hunger/Thirst and health → return to Safehouse → save and continue.**

The level should feel like a believable piece of a larger city while remaining deliberately small enough for the target laptop and the first vertical slice. Its purpose is to test player experience and system integration, not to represent the final city scale or all district families.

## 2. Authority and hard boundaries

### 2.1 Approved constraints

- One small connected neighborhood.
- One starting home/Safehouse.
- A few limited buildings and understandable streets/routes.
- Building entry/exit, basic doors and searchable containers.
- Scavenging and a basic weight-based inventory.
- Limited resources and threats.
- One zombie archetype with detection, pursuit and attack.
- At least one defense/combat method, plus viable stealth and escape.
- Hunger, Thirst, Health, injury feedback and death behavior within MVP scope.
- Safehouse interaction/rest and reliable Save/Load.
- Essential HUD, Inventory, Pause and essential environment/threat audio.

### 2.2 Explicit exclusions

This brief does not authorize:
- a complete city or multiple districts;
- procedural generation, world seeds or runtime streaming;
- distant/regional simulation;
- faction settlements, community management or survivor recruitment;
- vehicles, agriculture, full crafting or base construction;
- broad destruction or structural collapse;
- multi-floor building simulation as a general system;
- advanced weather/season simulation;
- quest chains, dynamic event systems or full narrative production;
- additional zombie archetypes, hordes or group AI;
- any change to the approved MVP acceptance criteria.

## 3. Recommended neighborhood concept

<badge color="info">Proposed level composition</badge>

Use a **residential neighborhood with a small commercial edge**. This provides a plausible starting home, a readable local street network and one distinct scavenging destination without requiring a large city or a complex district transition.

The concept is a design recommendation, not a selected real-world location. No city, country, climate, architectural period, street name or exact geography is assumed.

### 3.1 Candidate content composition

A compact first pass may contain:
- one starter home/Safehouse;
- one additional enterable residential or service building;
- one small commercial scavenging location;
- a small number of exterior-only building shells to frame streets;
- one primary street connection and one secondary route/loop;
- a limited number of searchable containers;
- one authored zombie encounter setup.

The exact number of shells, rooms, containers and props should be minimized and justified by the acceptance tests. A structure that does not support a test or improve orientation should be removed.

### 3.2 Spatial scale

Do not begin by specifying a real-world kilometer scale. Define scale through player traversal:
- Safehouse to first point of interest should be a short, understandable trip.
- The player should see or infer a return route without needing a large map.
- The encounter space must provide room to maneuver and read the zombie.
- The neighborhood must be small enough that the player can learn its layout after a few runs.
- No long empty road should exist merely to imply a larger city.

The final dimensions should be tuned against movement speed, camera distance, collision, navigation and target-machine performance.

## 4. Topology and route graph

### 4.1 Logical topology

The recommended topology is a compact loop with one short branch:

```text
                    [Secondary Building]
                           |
[Safehouse] -- [Residential Street] -- [Encounter Junction]
      |                                  /          \
      |                         [Commercial POI]   [Side Route]
      |                                  \          /
      +------------------------------- [Return Link]
```

This is a logical relationship diagram, not a final coordinate plan or scene layout.

### 4.2 Route requirements

- At least one clear route from Safehouse to the main scavenging point.
- At least one alternate route that changes exposure to the zombie encounter.
- A readable return path that does not require a one-way jump or hidden interaction.
- No accidental dead-end that traps the player without an intentional risk/reward reason.
- Doorways, corners and narrow passages must be wide enough for the player collision capsule.
- Zombie navigation must use the same valid traversable geometry as the authored route graph.
- Any shortcut or alternate interior path must be explicit in the navigation data.

### 4.3 Route roles

| Route | Role | Test purpose |
|---|---|---|
| Main street | Fast and legible approach | Basic navigation and encounter readability |
| Side route | Breaks direct line of sight or changes approach angle | Stealth and route-choice viability |
| Interior/threshold route | Optional traversal through one enterable building where useful | Building entry/exit and local occlusion |
| Return link | Reliable path back to Safehouse | Safehouse return and complete loop |

No route should require a feature outside MVP, such as vaulting, climbing, vehicle use or advanced barricade destruction.

## 5. Safehouse and starting experience

### 5.1 Starter home

The home should establish:
- the player's ordinary starting position;
- a clear main exit;
- basic orientation to the immediate street;
- the Safehouse interaction needed by MVP;
- a coherent location for returning, resting and saving as supported by the implementation.

The opening space should avoid tutorial clutter. Controls and interactions should be introduced contextually and in small steps.

### 5.2 Safehouse boundaries

The Safehouse is a gameplay location, not a complete player-built base. MVP does not require:
- modular construction;
- storage networks;
- survivor assignments;
- facility upgrade trees;
- advanced defensive structures;
- full shelter simulation.

Only the Safehouse state and interaction necessary for the approved MVP loop should be authored and saved.

## 6. Building and interior plan

### 6.1 Minimum interior coverage

Use the smallest set of interiors that proves:
- entering and exiting a building;
- navigating a simple interior;
- interacting with a door;
- searching a container;
- maintaining camera/player readability;
- preserving relevant object state through Save/Load.

The starter home may satisfy the Safehouse requirement. One additional small enterable structure can provide a contrasting scavenging layout if it materially improves acceptance coverage.

### 6.2 Candidate interior grammar

- one entry/threshold space;
- one main room with clear circulation;
- one optional secondary room or back room;
- one or more searchable container anchors;
- one valid exit path.

Avoid multi-floor requirements, complex room graphs and systemic destruction in MVP.

### 6.3 Visibility and camera

- The player must remain readable in every supported camera rotation.
- Walls/roof may use a local presentation fade only if required.
- Fading must not change collision, zombie line of sight or sound truth.
- Do not build a general-purpose city occlusion framework for this slice.
- Avoid props that obscure interaction anchors or create collision traps.

## 7. Scavenging and resource placement

### 7.1 Placement goals

The player should discover a small number of useful resources that demonstrate:
- a container can be identified and searched;
- an item can be collected;
- inventory quantity and weight are updated correctly;
- food/water can be consumed;
- resource state remains consistent after save/load.

### 7.2 Candidate anchors

| Anchor | Location logic | Purpose |
|---|---|---|
| Household container | Starter home or nearby residence | Basic orientation and initial inventory interaction |
| Commercial container | Small shop or service building | Demonstrate scavenging outside the home |
| Optional exterior resource point | Only if it tests a valid interaction | Provide a route choice without adding a new system |

Exact item IDs, quantities, weights and restoration values must come from the approved MVP item subset and owning Survival/Inventory rules. This brief does not create loot tables or guarantee rare items.

### 7.3 Resource fairness

- The MVP scenario must be completable with its authored item availability.
- Required food/water should not be hidden behind a random outcome that can soft-lock the slice.
- Do not introduce special infection medicine, vehicle fuel, advanced crafting materials or other full-game resources into the MVP merely to make the world look populated.
- Search completion must persist; returning to a container must not duplicate its contents.

## 8. Zombie encounter composition

### 8.1 Purpose

The encounter exists to test perception, pursuit, attack, combat/defense, stealth and escape in a controlled environment. It is not a horde showcase.

### 8.2 Encounter setup

Use one primary zombie encounter with:
- a known initial placement for repeatable QA;
- a clear but not artificial detection opportunity;
- a route that supports pursuit through valid navigation;
- a nearby line-of-sight break;
- sufficient maneuvering space for a defensive/combat response;
- a viable retreat route toward the Safehouse.

The exact initial position and activation conditions should be selected after the current AI and navigation implementation are available.

### 8.3 Three valid responses

**Combat / defense**
- The player can choose to confront the threat using the minimum approved combat method.
- The space must not guarantee a hit or trap the zombie in an unreachable location.
- Damage occurs only through validated attack/contact rules.

**Stealth**
- The player can avoid or reduce detection by using line-of-sight and sound conditions already supported by MVP.
- Do not require advanced crouch, disguise, cover or scent systems unless those features are separately in MVP.md.

**Escape**
- The player can break contact and reach a safe route.
- The route must be physically traversable and not depend on a hidden door state.
- The zombie's pursuit/search behavior must remain causal and bounded.

The level should not make one response artificially mandatory.

## 9. Lighting, weather and sound

- Use a consistent authored lighting setup for the MVP test environment.
- Do not require dynamic day/night or full weather simulation to complete the slice unless already included in the current approved build requirements.
- Essential ambient and threat sounds should communicate nearby space and danger.
- Sound assets and gameplay hearing stimuli remain separate.
- Master volume, mute and sound-effect volume must not change zombie perception.
- Avoid expensive dynamic lights, large particle effects or many simultaneous sound sources on the target laptop.

## 10. Navigation, collision and interaction validation

### 10.1 Static geometry

- Use simple static collision bodies for buildings, walls and street boundaries.
- Render meshes and collision meshes remain separate.
- Walkable surfaces must be continuous and free of unintended gaps.
- Decorative props must not block the primary route unless explicitly intended.

### 10.2 Zombie navigation

- Bake or author navigation for the small static neighborhood.
- Validate the main street, side route and any interior transition used by the encounter.
- Dynamic blockers must use the simplest tested MVP contract.
- Do not rebake an entire large world; there is no large world in this slice.

### 10.3 Interaction anchors

Every MVP door/container/Safehouse interaction must have:
- stable authored ID;
- valid approach position;
- range/facing/line-of-sight validation as applicable;
- clear feedback;
- deterministic state transition;
- save behavior where required.

## 11. Save-state expectations

The level brief requires the following state to survive save/load only where it is part of the approved MVP implementation:
- player location/state;
- inventory stacks and consumption;
- Hunger/Thirst and other implemented MVP survival state;
- changed doors/containers/Safehouse state;
- active zombie state needed to restore the encounter;
- session/game time as defined by the approved architecture.

Static building geometry, lighting, camera fade, particle effects and other derived presentation are not saved as mutable gameplay facts.

A saved player position must restore to a valid walkable location. A saved container must not refill, and a consumed item must not reappear.

## 12. Suggested scene/content decomposition

The exact Godot scene tree remains governed by `TECHNICAL_ARCHITECTURE.md` and implementation contracts. The content may be authored as a single connected neighborhood with separately reusable building scenes.

Conceptual content layers:
- Neighborhood root / static ground and street geometry;
- building exterior shells;
- minimal enterable building interiors;
- doors and searchable containers;
- player start and Safehouse anchor;
- zombie encounter spawn/initial state;
- navigation data;
- lighting/audio environment;
- debug-only QA markers (not shipped player content).

Do not introduce additional global autoloads, streaming managers or world simulation services for this level brief.

## 13. Test routes and acceptance mapping

| MVP acceptance | Level contribution | Evidence expected |
|---|---|---|
| MVP-AT-01 session | Start, explore, encounter, return and continue | Full offline playthrough record |
| MVP-AT-02 movement/camera | Street loop, corners, interiors and thresholds | Control/camera review at supported rotations |
| MVP-AT-03 entry/scavenging | Starter home and secondary enterable location | Entry/exit and container interaction test |
| MVP-AT-04 inventory/consumption | Candidate food/water and basic items | Quantity/effect transaction test |
| MVP-AT-05 zombie AI | Controlled encounter and navigable route | Detection/pursuit/attack test |
| MVP-AT-06 response choice | Combat space, side route and retreat link | Three separate response runs |
| MVP-AT-07 hunger/thirst | Safehouse-to-POI traversal and consumption | Authoritative time/need test |
| MVP-AT-08 Safehouse | Clear return link and interaction anchor | Rest/return test |
| MVP-AT-09 save/load | Persistent doors, containers, inventory and actors | Round-trip and corrupt-save recovery test |
| MVP-AT-10 slice value | Compact but coherent loop | Structured Product Owner play review |

This mapping does not claim that any test has been executed or passed.

## 14. Performance and scope budget

The target machine remains the low-end Windows laptop baseline in `MACHINE_ENVIRONMENT.md`. This brief does not claim an FPS result.

Keep the scene intentionally small:
- limited building count and interior detail;
- simple static collision;
- small number of active actors;
- no city streaming or distant simulation;
- limited shadow casters and dynamic lights;
- bounded VFX and audio emitters;
- no unnecessary per-frame scripts on static props.

Performance acceptance must be measured using the QA plan's target-machine protocol. The 40 FPS minimum and 50 FPS preferred goals remain unproven for production content.

## 15. Level review checklist

- [ ] The neighborhood reads as one coherent place.
- [ ] The Safehouse and return route are easy to understand.
- [ ] Main and alternate routes are both physically valid.
- [ ] The player can enter and exit the required buildings.
- [ ] Searchable containers are discoverable and do not duplicate contents.
- [ ] The zombie encounter is readable, fair and repeatable for QA.
- [ ] Combat, stealth and escape are all viable.
- [ ] No route requires an excluded movement or destruction mechanic.
- [ ] Camera visibility does not alter gameplay collision/perception.
- [ ] Save/load preserves all required mutable state.
- [ ] The level uses only the approved MVP feature set.
- [ ] Target-machine performance is measured on the actual integrated build.

## 16. Open implementation choices

These choices can be resolved by level design and technical testing within the approved MVP:
- exact footprint and street dimensions;
- exact building shell and room counts;
- whether the secondary enterable structure is residential or commercial;
- exact prop placement and visual landmarks;
- zombie encounter spawn position and detection geometry;
- exact resource anchor positions;
- final lighting and ambient audio values.

Escalate to the Product Owner only if a proposed choice changes the approved MVP scope, product identity, or player-facing acceptance criteria.

## 17. Change governance

- `MVP.md` remains the authority for MVP scope.
- `TECHNICAL_ARCHITECTURE.md` and `P0_EXECUTION_PLAN.md` remain the authority for current implementation architecture and completed P0 evidence.
- This brief is Proposed and may guide a future MVP level-design pass only after technical/level review.
- Do not alter the completed P0 blockout on the basis of this brief.
- No new system, feature or acceptance criterion is approved here.
- All changes must preserve the approved small, connected, offline vertical-slice boundary.

---

**End of document.**
