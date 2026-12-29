# AFTER ZERO — Building, Interior & Landmark Catalog / Level Design Briefs

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: `GDD.md`, `DECISIONS.md`, `MVP.md`, `WORLD_DISTRICT_BIBLE.md`, `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md`.
- Related references: Art/Animation Bible, Economy/Resource Distribution, Zombie AI, Audio, UX/UI, QA/Performance and Technical Architecture.
- Purpose: translate the district and building design framework into a reusable candidate content taxonomy, authoring briefs and validation templates.
- Scope: building archetypes, interior archetypes, landmarks, points of interest, room grammars, level-design briefs, content tiers, stable IDs, resource/route roles and production handoff.
- MVP boundary: no new content is added to MVP 0.1. The MVP uses only its approved small neighborhood, one home/safehouse and a few limited buildings.
- The recommended setting baseline is a compact fictional town with five broad areas and one main river; Greybridge is a working name and the country/real-world coordinates remain unnamed. This catalog's IDs, archetypes, exact placements, building counts and loot locations remain Proposed.

## 1. Purpose

The World & District Bible defines how the city should function as a coherent place. The Building/Interior specification defines how a building is structured and behaves. This catalog bridges those documents by giving level designers and content authors a consistent set of reusable building and landmark briefs.

The objective is not to fill the city with interchangeable interiors. Each authored place should serve a clear combination of:
- navigation and spatial identity;
- scavenging and resource context;
- shelter, risk and tactical decisions;
- environmental storytelling;
- quest/community use where relevant;
- memorable exterior silhouette and interior layout.

The catalog is a content planning reference, not a procedural-generation mandate.

## 2. Content authority and invariants

1. Six district families remain the approved high-level taxonomy: Residential, Commercial, Industrial, Medical, Military/Security and Outskirts.
2. Buildings are selected according to district logic, local history, access and gameplay purpose.
3. Most important buildings should be enterable; not every exterior needs a full interior.
4. The city should feel continuous and learnable, with readable streets and meaningful routes.
5. Destruction is partial and purposeful, not universal physics simulation.
6. Building identity and state use stable, versioned IDs.
7. Resource placement is contextual and deterministic where required; no district guarantees a specific item.
8. The setting is a compact fictional town with five broad areas; Greybridge is the proposed working name. Country and real-world coordinates remain intentionally unnamed. See `WORLD_DISTRICT_BIBLE.md` for the controlling compact layout.
9. This document cannot alter MVP 0.1 or approve new gameplay systems.
10. All candidate content remains Proposed until approved through the project governance process.

## 3. Catalog taxonomy

### 3.1 Content object types

| Object | Meaning | Primary owner |
|---|---|---|
| District | Coherent urban or peri-urban area | World / District |
| Landmark | Distinctive navigation or narrative anchor | World / Level Design |
| Building archetype | Reusable functional/exterior/interior pattern | Building Content |
| Building instance | Placed occurrence in a world seed | World Generation / Placement |
| Interior archetype | Reusable room/portal grammar | Building Content |
| Room archetype | Reusable semantic space | Building Content |
| POI | Local point of interest that supports discovery or interaction | Level Design |
| Encounter space | Authored area where threat/route choices are composed | Level Design / AI |
| Resource anchor | Location where a loot/resource system may place content | Loot / Economy |
| Narrative anchor | Location for authored information, character or quest content | Narrative / Quest |

### 3.2 Content tiers

- **A — Signature:** unique or highly authored; major narrative, navigation or gameplay value.
- **B — Important:** distinct function or gameplay value; modular but carefully authored.
- **C — Common enterable:** reusable layouts with bounded variation.
- **D — Exterior-only:** skyline and street-density contribution without traversable interior.
- **E — Set dressing:** non-interactive visual context.

Tier determines authoring effort and runtime budget, not player-facing prestige.

## 4. Proposed stable ID namespaces

- District definition: `district.def.<stable_area_id>`
- District instance: `district.inst.<world_id>.<stable_placement_key>`
- Building definition: `building.def.<family>.<archetype>`
- Building instance: `building.inst.<world_id>.<stable_placement_key>`
- Room archetype: `room.<function>.<variant>`
- Room instance: a stable local room key qualified by its building instance/definition context
- Portal: a stable local portal key qualified by its building instance/definition context
- Landmark definition/instance: `landmark.def.<archetype>` / `landmark.inst.<world_id>.<stable_placement_key>`
- POI definition/instance: `poi.def.<type>.<archetype>` / `poi.inst.<world_id>.<stable_placement_key>`
- Level brief: `level_brief.<family>.<purpose>`

IDs use lowercase ASCII dotted tokens, are language-independent and do not encode a real-world city, final district location, rarity or localized display name. Definition IDs are immutable after use by persistent content. Instance IDs are deterministic within a world and must not depend on runtime node paths or scene-tree order.

### 4.1 Identity scope rules

- Definition IDs identify reusable authored archetypes; instance IDs identify a placed occurrence in one world.
- Room and portal local keys are stable within a definition version and are resolved through the owning building definition.
- A room's runtime node name is never its persistent identity.
- A new layout that changes room/portal meaning receives a new definition version or a new definition ID; it must not silently reuse incompatible local keys.
- The world ID and deterministic placement key must resolve the same building instance for the same supported world-generation revision.

## 5. District family reference

These are functional families already established by the World & District Bible. The candidate building types below are illustrative content pools, not guarantees.

| District family | Candidate building functions | Spatial identity questions |
|---|---|---|
| Residential | detached homes, apartment blocks, row housing, small residential services | density, household access, courtyards, shared entries |
| Commercial | shops, markets, storage, offices, service premises | frontage, back-of-house access, loading and pedestrian flow |
| Industrial / Logistics | workshops, depots, warehouses, utility buildings | yards, service roads, large spans, hazardous work areas |
| Medical | clinics, pharmacies, care facilities, larger medical buildings | public/private zones, treatment access, restricted areas |
| Military / Security | checkpoints, security offices, depots, controlled facilities | perimeter, layered access, sightlines, controlled routes |
| Outskirts | farms, workshops, roadside services, low-density compounds | open approaches, long sightlines, natural barriers, service access |

Do not place a function merely because its district label suggests it. Every instance needs local plausibility and a route/resource/narrative rationale.

## 6. Candidate building archetype catalog

### 6.1 Residential

| Candidate ID | Archetype | Interior grammar | Primary design value |
|---|---|---|---|
| `building.def.residential.small.home` | Small detached home | entry, living area, kitchen, bedrooms, wash/service room | intimate environmental storytelling and basic scavenging |
| `building.def.residential.row.home` | Attached/row home | compact entry, vertical circulation where needed, shared wall logic | dense street frontage and varied access |
| `building.def.residential.apartment.low` | Low-rise apartment | shared entry, corridor/stair, repeated units | layered navigation and shared resource spaces |
| `building.def.residential.apartment.mid` | Mid-rise apartment | lobby, stairs, repeated floor grammar | vertical traversal and distinct floor states |
| `building.def.residential.communal` | Shared residence | common room, sleeping spaces, service/storage | human history and community context |

### 6.2 Commercial

| Candidate ID | Archetype | Interior grammar | Primary design value |
|---|---|---|---|
| `building.def.commercial.corner.shop` | Small street shop | sales floor, counter, back room | fast scavenging and street-level access |
| `building.def.commercial.grocery` | Grocery/market | public aisles, cold/storage area, service access | food-resource context and sightline choices |
| `building.def.commercial.pharmacy` | Pharmacy | public counter, restricted storage, back room | medical-resource context; no guaranteed special medicine |
| `building.def.commercial.office.small` | Small office | reception, work rooms, records/storage | information and environmental storytelling |
| `building.def.commercial.warehouse.retail` | Retail storage | loading, racks, staff access | logistics and resource movement |

### 6.3 Industrial / Logistics

| Candidate ID | Archetype | Interior grammar | Primary design value |
|---|---|---|---|
| `building.def.industrial.workshop` | Repair workshop | work bay, tool storage, service entry | repair/crafting context |
| `building.def.industrial.warehouse` | Small warehouse | loading, storage zones, office/service core | bounded storage navigation and resource risk |
| `building.def.industrial.depot` | Transport depot | vehicle/service bays, dispatch, storage | route and logistics context |
| `building.def.industrial.utility` | Utility building | control/service rooms, restricted access | infrastructure storytelling and system dependencies |
| `building.def.industrial.factory.small` | Small production facility | work floor, utility, storage, office | industrial history and material context |

### 6.4 Medical

| Candidate ID | Archetype | Interior grammar | Primary design value |
|---|---|---|---|
| `building.def.medical.clinic` | Local clinic | reception, consultation, treatment, storage | believable small-scale medical context |
| `building.def.medical.care.home` | Care facility | shared living, care rooms, service areas | human narrative and complex occupancy history |
| `building.def.medical.hospital.wing` | Selected hospital wing | public circulation, treatment zones, restricted rooms | signature multi-zone level; high authoring cost |
| `building.def.medical.lab.small` | Small diagnostic/research facility | controlled entry, work rooms, storage | information and specialized resource context |

### 6.5 Military / Security

| Candidate ID | Archetype | Interior grammar | Primary design value |
|---|---|---|---|
| `building.def.security.checkpoint` | Checkpoint | approach, control point, shelter/service room | route control and tactical decisions |
| `building.def.security.station` | Security station | public desk, offices, holding/service spaces | local history and access control |
| `building.def.security.depot` | Security equipment depot | controlled storage, loading, office | specialized equipment context, not guaranteed loot |
| `building.def.security.compound` | Controlled compound | perimeter, gate, multiple structures | landmark-scale route and encounter composition |

### 6.6 Outskirts / Agricultural

| Candidate ID | Archetype | Interior grammar | Primary design value |
|---|---|---|---|
| `building.def.outskirts.farm.home` | Farm residence | home core, storage, service spaces | low-density survival history |
| `building.def.outskirts.barn` | Barn / agricultural storage | open bay, partitions, loft where supported | agricultural production context |
| `building.def.outskirts.roadside.service` | Roadside service building | public room, service bay, storage | travel route and resource context |
| `building.def.outskirts.small.compound` | Small compound | multiple outbuildings, yard and perimeter | defensible but exposed space |

The candidate roster is intentionally broad. The final production roster should be selected after city geography, content capacity and representative performance tests are available.

### 6.7 Recommended default-release building roster — Proposed

Select ten reusable building archetypes for the default scenario:
1. Small detached home — North Homes and selected South Edge lots.
2. Low-rise apartment — North Homes / Old Centre edge.
3. Corner shop — Market Ward.
4. Grocery — Market Ward.
5. Pharmacy — Market Ward or Old Centre.
6. Local clinic — Old Centre.
7. Repair workshop/garage — Riverside Works.
8. Small warehouse/depot — Riverside Works.
9. Small security checkpoint/station — one limited access point only, not a military base.
10. Farm residence/barn — South Edge.

These ten archetypes provide the required residential, commercial, medical, industrial, security and agricultural functions. The hospital wing, lab, large compound, large factory, transport depot and mid-rise apartment remain optional signature content or alternate-scenario assets. Reuse modular interior grammar; reserve unique authored layouts for the clinic, workshop and a small number of story-critical locations.

## 7. Candidate interior and room archetypes

### 7.1 Circulation rooms

- `room.entry.vestibule` — threshold, sightline and access decision.
- `room.corridor.short` — connects nearby rooms without becoming a dead-end maze.
- `room.stair.core` — explicit vertical circulation and floor identity.
- `room.lobby.shared` — shared access, orientation and optional social history.
- `room.service.passage` — restricted or secondary circulation.

### 7.2 Residential rooms

- `room.living`
- `room.kitchen`
- `room.bedroom`
- `room.bathroom`
- `room.storage`
- `room.laundry.utility`

### 7.3 Commercial and work rooms

- `room.sales.floor`
- `room.counter.service`
- `room.back.office`
- `room.stockroom`
- `room.loading.bay`
- `room.workshop.bay`
- `room.control.room`

### 7.4 Medical and restricted rooms

- `room.reception`
- `room.consultation`
- `room.treatment`
- `room.medical.storage`
- `room.restricted.lab`

Room archetypes are semantic starting points. A final room must be composed and tested for circulation, visibility, interaction anchors and collision. Reusing a room tag does not require identical geometry.

## 8. Landmark and POI catalog

### 8.1 Landmark roles

| Candidate ID | Role | Player-facing purpose |
|---|---|---|
| `landmark.def.tall.silhouette` | One modest vertical anchor (e.g. water tower or steeple) | orientation across the compact town; no high-rise skyline required |
| `landmark.def.civic.node` | Civic/public anchor | district identity and route convergence |
| `landmark.def.transport.node` | Transit/transport anchor | route structure and travel history |
| `landmark.def.industrial.mass` | Bounded industrial/service anchor | Riverside Works readability without a large factory district |
| `landmark.def.medical.anchor` | Medical landmark | high-level orientation, not a guaranteed resource |
| `landmark.def.water.edge` | Water/river/canal edge where geography supports it | natural boundary and route choice |
| `landmark.def.green.edge` | Park/green-space edge | contrast, sightline and environmental context |
| `landmark.def.elevated.route` | Bridge/overpass/raised route | vertical navigation and chokepoint |
| `landmark.def.perimeter` | Wall/fence/perimeter structure | communicates controlled or restricted space |

These are reusable landmark roles. The current recommended town baseline includes one main river, an old bridge, a short rail/industrial spur and a local medical facility; exact placement and final building form remain production choices. A hospital tower is not required. The North Homes school/community site is a single authored civic landmark that reuses the small civic/community interior grammar; it does not add an eleventh reusable building archetype or require a large school campus.

### 8.2 POI roles

- resource discovery point;
- sheltered rest point;
- blocked or alternate route;
- environmental storytelling cluster;
- human trace / community evidence;
- encounter space;
- observation point;
- service/utility access;
- quest/narrative anchor;
- safehouse or outpost candidate.

A POI must provide a reason to notice it and a clear interaction or interpretation, even when the reward is information rather than loot.

### 8.3 Landmark placement rules

- Landmark silhouettes should be distinguishable at the expected viewing distance.
- A landmark must not be used as a false navigational promise; if inaccessible, its role should remain understandable.
- Use multiple scales of navigation anchors: district-scale, neighborhood-scale and street-scale.
- Landmarks should reinforce route learning, not replace the street network.
- Avoid visual clutter where several landmarks compete for the same sightline.
- Landmark placement must account for camera rotation and building occlusion.

## 9. Level design brief format

Every authored signature or important building receives a brief before detailed modeling.

### 9.1 Required brief fields

- Brief ID / revision / status
- Building or POI candidate ID
- District family and local context
- Intended player purpose
- Exterior silhouette and street relationship
- Entry points and access states
- Floor/room graph
- Main route and optional routes
- Sightlines and camera occlusion risks
- Threat entry/exit paths
- Player stealth/combat/escape options
- Resource/narrative anchors and owning systems
- Environmental and audio identity
- Lighting and readability goals
- Destructible elements, if any, and their gameplay purpose
- Persistent changes and save implications
- Performance tier and budgets
- Accessibility checks
- QA acceptance and known limitations

### 9.2 Level design review questions

1. Can the player identify the building's function from its exterior?
2. Is the main entry readable without a UI marker?
3. Does the interior layout create meaningful choices rather than confusion?
4. Are alternate routes legible and physically valid?
5. Can the camera preserve player/threat readability through supported rotations?
6. Can zombies and other actors traverse the authored spaces without obvious navigation failure?
7. Are sound and visibility consequences consistent?
8. Does the building provide a distinct reason to exist in this district?
9. Are resources plausible without being guaranteed?
10. Does the level remain within art, memory, physics and navigation budgets?

## 10. Candidate level-design briefs

These are abstract briefs for future authoring. They are not approved final locations or commitments to build all of them.

### 10.1 `level_brief.res.starter.home` — Starter home

- Candidate archetype: `building.def.residential.small.home`.
- Role: opening safehouse and first orientation space.
- Required experience: understand movement, camera, basic interaction, inventory access and the relationship between shelter and street.
- Layout: compact entry, one main living space, a service/food space and limited secondary rooms. Avoid a maze.
- Exterior: readable door, clear approach, plausible connection to the first street.
- Threat: no mandatory combat inside the opening room; threat pressure is authored according to the approved opening sequence.
- Resource placement: limited, intentional and consistent with the opening scenario; do not guarantee an unapproved item.
- Persistence: only the state required by MVP session continuation.
- MVP relevance: the only candidate brief intended to map directly to the approved home/safehouse requirement, subject to actual MVP scene design.

### 10.2 `level_brief.res.common.home` — Common residential interior

- Role: routine scavenging and environmental storytelling.
- Layout: compact room graph with one primary circulation route and at most a small number of optional spaces.
- Risk: partial visibility, clutter and uncertain access; avoid artificial trap geometry.
- Resource context: household supplies may be present, but loot is not guaranteed.
- Variation: furniture/prop sets and bounded room combinations.
- Tier: C — Common enterable.

### 10.3 `level_brief.com.corner.shop` — Corner shop

- Role: fast, readable commercial scavenging.
- Layout: street-facing public area, counter and a back-of-house room.
- Route: front entry and an optional service access only when authored.
- Encounter: shelves create partial cover and sightline decisions without blocking all movement.
- Audio: glass/door/interior material profiles communicate entry events.
- Resource context: commercial goods may be present; no guaranteed food/medicine.
- Tier: B or C depending on narrative/gameplay importance.

### 10.4 `level_brief.ind.workshop` — Repair workshop

- Role: communicate local industrial function and support later repair/crafting content.
- Layout: service bay, work area, storage and small office.
- Traversal: wide main path for player/AI; heavy props outside primary navigation corridors.
- Resource context: tools/materials only where plausible; no guaranteed rare components.
- Damage: selected fixtures only if there is a specific gameplay reason.
- Tier: B — Important when tied to a quest/community function; otherwise C.

### 10.5 `level_brief.med.clinic` — Local clinic

- Role: medical storytelling, resource context and potential narrative discovery.
- Layout: reception, consultation/treatment rooms, restricted storage.
- Access: public and restricted zones must be visually understandable.
- Resource context: medical supplies are plausible but not guaranteed; special infection medicine must follow the Survival distribution fairness rule.
- Risk: visibility and route choices, not arbitrary locked-door frustration.
- Tier: B or A only if it has major narrative/quest significance.

### 10.6 `level_brief.sec.checkpoint` — Security checkpoint

- Role: route control, evidence of organized human activity and tactical choice.
- Layout: approach, control point, sheltered post and a limited service area.
- Routes: multiple visible approaches where possible; no unavoidable kill funnel.
- Resource context: specialized equipment is possible but not guaranteed.
- Tier: B or A based on world significance.

### 10.7 `level_brief.out.roadside.service` — Roadside service site

- Role: travel-oriented POI and contrast with dense urban blocks.
- Layout: open approach, service building, storage/service yard.
- Sightlines: long exterior sightlines with localized cover.
- Resource context: transport/maintenance goods only where the authored history supports them.
- Tier: B or C.

## 11. Resource, encounter and narrative placement matrix

A level brief should identify candidate anchors, not hardcode inventory contents.

| Anchor class | Owner | Design question |
|---|---|---|
| Searchable container | Loot / Inventory | What is the plausible container and search access? |
| Medical anchor | Loot / Medical | Is medical placement contextually justified and fairly distributed? |
| Material anchor | Economy / Crafting | Is the resource consistent with the building's prior function? |
| Narrative anchor | Narrative / Quest | What does the player learn and how is knowledge recorded? |
| Threat anchor | Zombie AI / Encounter | What can the player see, hear, avoid or escape? |
| Shelter anchor | Survival / World | Does the space meaningfully alter exposure or rest conditions? |
| Access anchor | Building / Interaction | What opens, blocks or changes the route? |
| Community anchor | Faction / Survivor | Is there evidence of occupancy, control or prior activity? |

Do not place an item because a level designer wants a reward. The owning system must approve its ID, eligibility and persistence behavior.

## 12. Variation strategy

Variation should preserve navigation, functional identity and gameplay readability.

Allowed variation candidates:
- prop and clutter set;
- furniture arrangement within validated bounds;
- door/window initial state;
- room dressing and environmental storytelling;
- bounded material/color variation;
- container placement among authored anchors;
- limited room-graph variants for common building tiers.

Do not randomize:
- critical portal connectivity;
- player arrival anchors;
- quest-critical room access;
- required progression resources without fairness tests;
- structural geometry outside validated bounds;
- collision/navigation in ways not covered by content validation.

Variation must be deterministic for a given world seed and definition revision.

## 13. MVP 0.1 content lock

The approved MVP is a small vertical slice, not a sample of every district or building family.

MVP content may include:
- one starter home/safehouse;
- a small number of additional enterable structures;
- a connected, readable neighborhood street layout;
- only the doors, containers, props and interaction anchors required by the MVP loop;
- a bounded number of zombie approach and escape routes.

The following are not authorized by this catalog for MVP:
- signature landmarks from all district families;
- a full district roster;
- multi-floor city-scale building coverage;
- procedural building/interior generation;
- broad POI catalogs;
- advanced destruction;
- large authored quest locations;
- systemic faction occupation of buildings.

Any change to the approved MVP count or content scope must be handled as an explicit Product Owner scope decision, not inferred from this proposed catalog.

## 14. Production handoff

### 14.1 Level designer

Provides brief, room graph, routes, access states, encounter intent, sightline diagrams and validation notes.

### 14.2 Environment artist

Provides exterior/interior modular kits, material profiles, prop sets, lighting and LODs consistent with the Art Bible.

### 14.3 Technical level designer

Validates stable IDs, scene composition, collision, navigation, occlusion groups, portal links and deterministic variants.

### 14.4 Systems designers

Review loot, sound, survival, zombie, quest and community dependencies. No system is allowed to infer its state from decorative props alone.

### 14.5 QA

Validates navigation, visibility, interactions, save/restore, fairness, localization and target-machine performance.

## 15. Content validation checklist

- [ ] Stable ID and definition version assigned.
- [ ] District role and building function justified.
- [ ] Exterior silhouette readable from expected routes.
- [ ] Entry/exit and portal graph valid.
- [ ] Room graph supports player and permitted AI traversal.
- [ ] Camera occlusion groups tested at supported rotations/distances.
- [ ] Collision meshes and navigation are valid.
- [ ] Doors/windows have synchronized visual and authoritative states.
- [ ] Fixture anchors are reachable and unambiguous.
- [ ] Resource/narrative anchors reference owning systems.
- [ ] Loot fairness and deterministic variation verified where required.
- [ ] Audio and environmental profiles assigned.
- [ ] Destruction, if any, has bounded state and persistence.
- [ ] Save/restore and definition compatibility verified.
- [ ] Art, physics, memory and navigation budgets met.
- [ ] MVP inclusion checked against `MVP.md`.
- [ ] Localization and accessibility reviewed.

## 16. Open content decisions and unknowns

The content baseline is selected:
- Five broad areas and 6–8 useful landmarks, as defined in `WORLD_DISTRICT_BIBLE.md`.
- Ten building archetypes: small home, low-rise apartment, corner shop, grocery, pharmacy, local clinic, workshop/garage, small warehouse, limited security station, and farm residence/barn.
- Landmark priority: old river bridge; town square/civic hall; local clinic; North Homes school/community building; Riverside depot/warehouse/workshop; water/power utility site; South Edge allotment/farm.
- Unique authored interiors are reserved for locations with a strong narrative, resource, service or route function. Repeated useful buildings use modular layouts; low-value structures may be exterior-only.

Remaining level-production gates:
- Produce concise one-page briefs for each of the 6–8 landmarks, not a separate bespoke brief for every building.
- Block out the five areas and validate route choices, travel time and sightlines.
- Decide which archetypes need one floor or multiple floors based on gameplay function, not visual scale.
- Assign Tier A/B/C access and interior allocation to actual placed instances.
- Define per-seed resource placement and progression-critical fairness.
- Validate density, navigation, camera, occlusion and performance on the target machine.
- Author only the destruction set-pieces that create a meaningful route, shelter or threat decision.

Exact coordinates, block boundaries, final counts, interior layouts, loot quantities and performance budgets remain level-production parameters. Escalate only if a proposed change expands the compact-town identity or alters approved player experience.

## 17. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain authoritative.
- `WORLD_DISTRICT_BIBLE.md` owns city/district principles; `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` owns building behavior; this catalog owns candidate content taxonomy and level briefs.
- No candidate ID or brief is Canon without approval.
- A content change must identify affected routes, quests, resources, AI, audio, save data, localization and QA.
- Never silently expand MVP or imply that a catalog entry is implemented.
- Exact map dimensions, building counts, final POI coordinates, interior allocation and loot placement remain production parameters until grounded by level prototypes and performance evidence.

---

**End of document.**
