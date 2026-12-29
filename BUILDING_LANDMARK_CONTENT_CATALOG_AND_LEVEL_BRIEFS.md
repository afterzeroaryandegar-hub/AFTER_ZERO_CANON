# AFTER ZERO — Building & Landmark Content Catalog and Level Briefs

- Document version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: subordinate to `GDD.md`, `WORLD_DISTRICT_BIBLE.md`, `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md`, `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md`, `MVP.md`, and approved technical architecture.
- Scope: proposed building archetypes, landmark roles, level-design brief templates, identity rules, access tiers, and content validation.
- This is a content framework, not a final city map, geographic commitment, authored production asset list, or MVP expansion.

## 1. Purpose

Translate the approved six district families and the existing building/interior system contract into a practical content-planning catalog. It gives World Design, Level Design, Environment Art, Narrative, Gameplay, Audio, and QA a shared vocabulary for proposing locations without prematurely fixing the city, its geography, or the final building roster.

This document distinguishes:
- **Archetype** — reusable building or landmark type.
- **Definition** — authored reusable content record with stable identity.
- **Instance** — one placed building/landmark in a specific world.
- **Level brief** — the intended player experience and constraints for one authored location.
- **District assignment** — the contextual family and neighborhood role, not a claim about a real-world location.

A catalog entry does not automatically become a placed location, guarantee loot, or authorize bespoke interior production.

## 2. Authority and design invariants

### 2.1 Approved foundations

- The full game is designed around one large, continuous city with six district families: Residential, Commercial, Industrial, Medical, Military/Security, and Outskirts.
- Most buildings should be enterable, but not every building requires a complete bespoke interior.
- Building content uses a controlled mix of authored landmark interiors, modular enterable buildings, and exterior/limited-access structures.
- Partial, purposeful destruction is the product direction; unrestricted physical collapse is not.
- Authored anchors preserve urban coherence. Any future deterministic variation must respect authored entrances, routes, building footprints, and interior/exterior relationships.
- MVP 0.1 is one small authored connected neighborhood with one home/safehouse, a few limited buildings, readable streets, basic entry/exit, doors, and searchable containers. It does not require a city-scale building catalog or systemic destruction.

### 2.2 Proposed content only

All archetypes, IDs, example functions, landmark roles, room programs, and placement patterns below are proposals. They do not establish:
- the city, country, climate, map scale, district boundaries, or neighborhood names;
- final landmark names, exact building counts, or coordinates;
- guaranteed item/loot placement;
- faction ownership or narrative canon;
- final floor counts, room counts, or interior dimensions;
- new MVP content or acceptance criteria.

## 3. Identity and naming

### 3.1 Definition IDs

Use lowercase stable IDs with explicit namespaces:
- `building.residential.*`
- `building.commercial.*`
- `building.industrial.*`
- `building.medical.*`
- `building.security.*`
- `building.outskirts.*`
- `landmark.*`
- `levelbrief.*`

Illustrative examples:
- `building.residential.detached_home`
- `building.commercial.corner_shop`
- `building.medical.clinic_small`
- `landmark.civic_tower`

These are proposed archetype IDs, not approved final content names.

### 3.2 Definition versus instance

A definition contains reusable geometry/layout constraints, access tier, functional tags, and art requirements. A placed instance has a separate stable `building_instance_id`, world/district assignment, transform, authored state, and references to the definition version.

Rules:
- Never use a display name or scene path as the sole persistent identity.
- Instance IDs must be unique within the world and stable across supported saves.
- Renaming an archetype does not silently change its ID.
- A materially incompatible layout or state contract requires a new definition version or explicit compatibility review.
- Room, door, container, and destruction-state IDs are scoped beneath a stable building instance.
- Do not generate instance IDs from mutable display strings.

## 4. Building definition contract

A proposed `BuildingDefinition` should include:

| Field | Requirement | Purpose |
|---|---|---|
| `building_definition_id` | Required | Stable archetype identity |
| `definition_version` | Required | Semantic revision |
| `district_families` | Required | Allowed district context |
| `functional_tags` | Required | Home, retail, storage, care, maintenance, civic, etc. |
| `access_tier` | Required | A, B, or C |
| `footprint_class` | Required | Relative footprint family; not a fixed city measurement |
| `floor_profile` | Required | Allowed floor arrangement |
| `interior_profile_id` | Conditional | Reference to an authored/modular interior plan |
| `entrance_profile` | Required | Valid exterior/interior transition points |
| `navigation_profile` | Required | Walkable regions, stairs, blockers, and route links |
| `visibility_profile` | Required | Roof/occlusion behavior and camera readability |
| `destruction_profile_id` | Optional | Finite supported damage states |
| `prop_set_ids` | Optional | Reusable art/interaction sets |
| `loot_profile_id` | Optional | Reference only; no implied guaranteed stock |
| `audio_profile_id` | Optional | Interior/exterior ambience and occlusion context |
| `lighting_profile_id` | Optional | Authored lighting intent |
| `performance_class` | Required | Measured/targeted complexity class |
| `content_status` | Required | Proposed, approved, retired, or disabled |

A placed instance additionally needs stable identity, transform, district/zone reference, definition version, authored overrides, and persistent deltas. Do not duplicate immutable definition data into save records.

## 5. Access tiers and production policy

| Tier | Meaning | Typical use | Production rule |
|---|---|---|---|
| A — Authored landmark/interior | Distinctive high-value place with bespoke spatial and narrative/gameplay design | Major civic, medical, industrial, or story location | Use selectively; requires a full level brief and dedicated review |
| B — Modular enterable | Reusable shell and interior kit with constrained layout variation | Homes, shops, small workshops, service buildings | Primary scalable enterable family |
| C — Exterior/limited access | Credible exterior, limited interior, or non-enterable structure | Background density, distant blocks, low-value structures | Use when full entry adds little player value |

Selection rules:
- Tier A is justified by navigation, gameplay, narrative, or systemic importance—not merely visual size.
- Tier B must preserve plausible structure, entrances, circulation, and camera readability.
- Tier C must not falsely advertise a usable entrance or a loot interaction.
- A high-value location must not be reduced to a generic shell if its function depends on a meaningful interior.
- Reuse must not create obvious repeated clones within one visible block.
- Do not require a complete interior for every building to satisfy the “most buildings enterable” direction; the city-level distribution remains a content planning decision.

## 6. Proposed archetype catalog

The following roster is a starting vocabulary. It is not a commitment to include every archetype.

### 6.1 Residential

| Proposed ID | Archetype | Candidate tier | Spatial/gameplay role |
|---|---|---|---|
| `building.residential.detached_home` | Detached home | B | Domestic scavenging, rooms with varied visibility, one or more entrances |
| `building.residential.row_house` | Row/terrace house | B | Dense street frontage, shared party-wall logic |
| `building.residential.apartment_block` | Apartment block | A/B | Vertical navigation, repeated units, controlled stair access |
| `building.residential.small_apartment` | Small apartment building | B | Compact multi-unit interior |
| `building.residential.community_housing` | Shared/community housing | A/B | Human presence, common areas, social/narrative use |

### 6.2 Commercial

| Proposed ID | Archetype | Candidate tier | Spatial/gameplay role |
|---|---|---|---|
| `building.commercial.corner_shop` | Corner shop | B | Small retail floor, counter, storage, street access |
| `building.commercial.grocery_store` | Grocery store | A/B | Broad scavenging space, shelves, back room, multiple sightlines |
| `building.commercial.pharmacy` | Pharmacy | A/B | Medical retail context; no guaranteed medicine stock |
| `building.commercial.market_hall` | Market hall | A | Multiple stalls, long sightlines, dense cover and access choices |
| `building.commercial.service_office` | Service office | B/C | Public-facing rooms and limited staff areas |
| `building.commercial.warehouse_retail` | Bulk retail/warehouse store | A/B | Large interior footprint with high navigation and threat cost |

### 6.3 Industrial and logistics

| Proposed ID | Archetype | Candidate tier | Spatial/gameplay role |
|---|---|---|---|
| `building.industrial.small_workshop` | Small workshop | B | Work area, tool storage, service access |
| `building.industrial.repair_garage` | Repair garage | A/B | Vehicle-related full-game location; outside MVP |
| `building.industrial.distribution_warehouse` | Distribution warehouse | A/B | Loading bays, storage aisles, multiple access routes |
| `building.industrial.factory_hall` | Factory hall | A | Large industrial volume with controlled hazard and navigation |
| `building.industrial.utility_station` | Utility facility | A/C | Infrastructure anchor; access may be limited |
| `building.industrial.storage_yard` | Storage yard | B/C | Outdoor/covered stock areas and perimeter routes |

### 6.4 Medical

| Proposed ID | Archetype | Candidate tier | Spatial/gameplay role |
|---|---|---|---|
| `building.medical.clinic_small` | Small clinic | A/B | Consultation, treatment rooms, waiting area |
| `building.medical.urgent_care` | Urgent-care facility | A | Higher-value treatment space with access constraints |
| `building.medical.hospital_wing` | Hospital wing | A | Complex high-risk interior; not a generic loot container |
| `building.medical.laboratory` | Laboratory | A/C | Specialized rooms, controlled access, narrative potential |
| `building.medical.pharmacy_store` | Medical dispensary | B | Compact medical retail function; distinct from guaranteed loot |

### 6.5 Military and security

| Proposed ID | Archetype | Candidate tier | Spatial/gameplay role |
|---|---|---|---|
| `building.security.checkpoint` | Security checkpoint | B/C | Gate, cover, controlled passage |
| `building.security.police_station` | Police/security station | A | Public desk, secure rooms, evidence/storage spaces |
| `building.security.training_facility` | Training facility | A/B | Open training area and support rooms |
| `building.security.armory` | Restricted equipment store | A/C | High-security access; no guaranteed weapons or ammunition |
| `building.security.guard_post` | Guard post | C | Small defensive node and sightline control |

### 6.6 Outskirts

| Proposed ID | Archetype | Candidate tier | Spatial/gameplay role |
|---|---|---|---|
| `building.outskirts.farmhouse` | Farmhouse | B | Domestic and agricultural interface |
| `building.outskirts.barn` | Barn | B | Large open volume, storage and animal-related potential |
| `building.outskirts.rural_workshop` | Rural workshop | B | Repair/crafting context in full game |
| `building.outskirts.service_station` | Roadside service station | A/B | Travel node, shelter, fuel-related full-game role |
| `building.outskirts.waystation` | Roadside waystation | B/C | Route support and temporary shelter |
| `building.outskirts.utility_shed` | Utility shed | C | Small storage/maintenance structure |

No archetype implies a fixed loot table, faction owner, exact footprint, or real-world city placement.

## 7. Proposed landmark role catalog

Landmarks should provide navigation value through silhouette, skyline, material, lighting, sound, or distinctive spatial form. Avoid relying on arbitrary color coding alone.

| Proposed ID | Landmark role | Candidate district context | Design purpose |
|---|---|---|---|
| `landmark.civic_tower` | Tall civic/administrative silhouette | Commercial/civic | Long-range orientation |
| `landmark.water_tower` | Elevated utility structure | Industrial/outskirts | Recognizable skyline marker |
| `landmark.radio_mast` | Communications structure | Industrial/outskirts | Visual and potential audio/navigation anchor |
| `landmark.hospital_complex` | Medical massing | Medical | High-value district identity |
| `landmark.rail_depot` | Transport/logistics complex | Industrial | Route and industrial orientation |
| `landmark.market_hall` | Distinctive roofline/covered hall | Commercial | Local navigation anchor |
| `landmark.stadium` | Large civic gathering structure | Commercial/outskirts | Distant silhouette and major route node |
| `landmark.bridge` | Crossing structure | Any suitable geography | Route choke point and spatial connection |
| `landmark.religious_building` | Distinctive community building | Residential/civic | Human-scale skyline and community memory |
| `landmark.industrial_stack` | Industrial chimney/stack | Industrial | District silhouette |
| `landmark.radio_station` | Broadcast building | Civic/commercial | Potential information/narrative node |

The final landmark roster depends on the selected city identity, geography, map topology, and narrative. No landmark above is Canon.

## 8. Interior program and spatial grammar

A building interior should be designed around its function, not a random list of rooms.

A proposed room record includes:
- stable `room_id` scoped to the building instance;
- room function and access class;
- floor and vertical connectivity;
- entrance/exit links;
- navigation region and collision profile;
- visibility/occlusion behavior;
- interaction anchors;
- optional container/loot placement references;
- threat and encounter affordances;
- lighting and audio context;
- persistent state references only when gameplay changes the room.

Spatial principles:
- A room must have a readable entrance and plausible circulation.
- Doorways, stairs, and narrow corridors must preserve character clearance and navigation continuity.
- Avoid rooms whose only purpose is to add empty traversal time.
- Place cover, sightline breaks, and alternate routes where they support meaningful stealth/combat/escape decisions.
- Keep interactive containers visible and reachable from the gameplay camera.
- Interior routes must remain understandable under roof fade/cutaway behavior.
- Multi-floor layouts must not make the player or threats disappear without clear floor/visibility feedback.
- Do not create hidden one-way traps unless the level brief explicitly communicates the risk and provides a fair response.

## 9. Level-design brief template

Every Tier A location and every MVP-critical location should have a brief containing:

1. **Brief ID / version** — stable identity and revision.
2. **Purpose** — why the location exists in the player experience.
3. **District context** — one of the six district families; exact geography remains open.
4. **Building archetype / tier** — definition reference and access tier.
5. **Player entry assumptions** — known, visible, blocked, locked, or concealed.
6. **Primary route** — expected readable route through the space.
7. **Alternate routes** — stealth, escape, or tactical options where justified.
8. **Verticality** — floor/stair/lift assumptions; elevators are not required.
9. **Room program** — only rooms needed for function and gameplay.
10. **Interaction anchors** — doors, containers, switches, shelter points, and other authored interactions.
11. **Threat composition** — bounded encounter intent, not a fixed guarantee unless authored.
12. **Resource intent** — categories and scarcity intent; exact stock belongs to placement profiles.
13. **Visibility plan** — camera, roof, occlusion, and floor readability.
14. **Audio plan** — indoor/outdoor acoustics and gameplay stimulus sources.
15. **Lighting plan** — readable path, threat visibility, and environmental tone.
16. **Destruction/access states** — finite authored states and persistent deltas.
17. **Narrative/environmental storytelling** — optional, with truth/knowledge boundaries.
18. **Performance budget** — geometry, materials, lights, actors, and visibility expectations.
19. **QA cases** — entry, exit, navigation, collision, occlusion, persistence, and encounter checks.
20. **MVP classification** — Included only if explicitly traceable to MVP.md; otherwise full-game/deferred.

## 10. Example level briefs (generic, proposed)

### 10.1 MVP home/safehouse brief template

- Brief ID: `levelbrief.mvp.home_safehouse`
- Status: Proposed template; exact house layout remains an implementation/content choice within the approved MVP.
- Purpose: support the approved return-to-safehouse and rest/save loop.
- Tier: B-sized authored MVP location; not a city-scale reusable production commitment.
- Required functions: readable entry/exit, basic door interaction, safehouse interaction, rest flow, and any approved searchable container.
- Exclusions: community management, construction progression, full crafting, systemic building damage, and multi-floor simulation unless specifically needed by the approved MVP implementation.
- Acceptance: player can enter/exit, orient themselves, interact with required objects, return from the neighborhood, and preserve required state through the approved save flow.

### 10.2 MVP searchable building brief template

- Brief ID: `levelbrief.mvp.searchable_building`
- Status: Proposed template for one of the few approved limited buildings.
- Purpose: support basic entry, scavenging, and return to safety.
- Required functions: one clear entrance, simple interior circulation, a limited number of searchable containers, readable exits, and a controlled threat possibility only if required by the MVP encounter.
- Exclusions: full loot simulation, multi-floor streaming, procedural room generation, and structural destruction.
- Acceptance: search state persists as required, items are granted exactly once, and navigation/visibility remain readable.

### 10.3 Full-game clinic brief template

- Brief ID: `levelbrief.fullgame.clinic_small`
- Status: Proposed; outside MVP.
- Purpose: create a medical location with a believable public-to-restricted access gradient.
- Spatial concept: reception/waiting, consultation rooms, treatment room, staff-only storage, and a service/back entrance only if supported by the selected layout.
- Gameplay intent: exploration, resource decisions, potential survivor services, and narrative/environmental storytelling.
- Constraints: no guaranteed special medicine; distribution must follow the separate validated item/loot rules.
- Acceptance: access, navigation, visibility, medical interactions, and resource custody remain consistent.

### 10.4 Full-game warehouse brief template

- Brief ID: `levelbrief.fullgame.distribution_warehouse`
- Status: Proposed; outside MVP.
- Purpose: large-scale logistics location with multiple access and risk choices.
- Spatial concept: loading bays, storage zones, staff rooms, and bounded vertical/office spaces where useful.
- Gameplay intent: route planning, scavenging cost, stealth/combat/escape alternatives, and possible community logistics.
- Constraints: avoid huge empty floor area; split sightlines and traversal into readable zones; no guaranteed stock.
- Acceptance: performance, navigation, threat readability, and finite stock depletion remain valid.

## 11. Loot, interaction, and system interfaces

- Building definitions reference item placement profiles; they do not own stock quantity.
- Containers have stable instance IDs scoped to a building and a single authoritative inventory owner.
- Economy/Inventory validates pickup, transfer, and consumption transactions.
- Survival owns food/water effect interpretation.
- Zombie AI consumes gameplay stimuli and navigation/access state; it does not read presentation-only sound or lighting values as authoritative rules.
- Audio emits soundscape presentation and separately validated gameplay stimulus events.
- Destruction changes only explicitly authored structural/interactable states.
- Persistence records stable instance IDs and authoritative deltas, not a duplicate copy of static building definitions.
- Narrative references stable location IDs and keeps truth, rumor, and character knowledge distinct.

## 12. MVP protection

MVP 0.1 remains the approved small authored neighborhood.

Allowed only where directly required by MVP:
- one home/safehouse;
- a few limited buildings;
- readable streets and paths;
- basic building entry/exit;
- basic doors and searchable containers;
- simple collision and visibility setup;
- authored, finite resource placement needed for the approved scavenging loop.

Not authorized by this catalog:
- city-wide building roster production;
- procedural building or interior generation;
- multi-floor systemic simulation;
- general destruction/reconstruction;
- city-scale streaming;
- vehicles or logistics;
- full faction-controlled buildings or settlement services;
- additional MVP acceptance requirements.

## 13. Validation and QA

Content validation:
1. All definition, instance, room, entrance, landmark, and brief IDs are unique in their scope.
2. Every instance resolves to a valid definition and supported definition version.
3. Every interior entrance resolves to a valid exterior transition.
4. Every room/floor navigation connection is valid and reachable as intended.
5. Every searchable container resolves to one authoritative inventory owner.
6. Loot profile references resolve to valid item IDs and do not imply guaranteed stock.
7. Every destructible state is finite, authored, and compatible with collision/navigation.
8. Camera visibility works across doorways, narrow rooms, roofs, and adjacent buildings.
9. Persistent deltas restore without duplicating doors, containers, loot, or destroyed state.
10. Every brief clearly marks MVP inclusion or full-game/deferred status.

Playtest cases:
- enter and exit each access tier;
- move through narrow doorways and around furniture;
- traverse stairs and floor transitions where present;
- observe roof fade/cutaway and occlusion while moving;
- test visibility of player, zombie, exits, and interaction prompts;
- search a container, save/load, and verify no duplicate reward;
- break/open an authored access point and verify collision/navigation update;
- test audio/visibility differences between interior and exterior;
- profile representative dense and sparse spaces on target hardware.

## 14. Performance and content scaling

- Use modular kits for Tier B and controlled reuse for Tier C.
- Reserve unique meshes/materials and bespoke set dressing for Tier A or high-value authored spaces.
- Avoid per-room unique scripts; use shared typed building/interaction contracts.
- Use simple collision geometry distinct from render meshes.
- Keep occlusion and roof presentation local and measurable.
- Do not introduce city-scale streaming or procedural layout in MVP.
- Measure actual scene complexity before defining numeric draw-call, mesh, light, or actor limits.
- Use representative worst-case interiors for target-machine profiling; do not infer performance from empty blockouts.

## 15. Open decisions and content tasks

Unresolved:
- city/country and real-world geography;
- final city topology, district boundaries, and map scale;
- final landmark roster and names;
- final building archetype count and Tier A/B/C distribution;
- actual neighborhood blockout and exact MVP building selection;
- final floor/room conventions and multi-floor camera policy;
- final authored versus modular interior proportions;
- faction control and narrative ownership of individual locations;
- item placement profiles, loot distribution, and resource scarcity;
- destruction classes and exact persistent-state requirements;
- numeric performance budgets after profiling.

## 16. Change governance

- Keep all IDs and archetypes Proposed until the appropriate content review.
- Product Owner approval is required for city identity, geography, landmark canon, major narrative locations, and any change to MVP scope.
- Specialists may author level briefs and content variants within approved constraints; they must not invent product canon.
- Update the register and README when this catalog is accepted as a current production reference.
- This document does not supersede the World & District Bible or Building/Interior system design; it supplies the content-planning layer between them.

**Final status:** Proposed building and landmark content framework. No city geography, final location roster, loot guarantee, or MVP expansion is approved.
