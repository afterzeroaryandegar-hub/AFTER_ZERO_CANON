# AFTER ZERO — Building, Interior & Landmark Catalog / Level Design Briefs

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: `GDD.md`, `DECISIONS.md`, `MVP.md`, `WORLD_DISTRICT_BIBLE.md`, `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md`.
- Related references: Art/Animation Bible, Economy/Resource Distribution, Zombie AI, Audio, UX/UI, QA/Performance and Technical Architecture.
- Purpose: translate the district and building design framework into a reusable candidate content taxonomy, authoring briefs and validation templates.
- Scope: building archetypes, interior archetypes, landmarks, points of interest, room grammars, level-design briefs, content tiers, stable IDs, resource/route roles and production handoff.
- MVP boundary: no new content is added to MVP 0.1. The MVP uses only its approved small neighborhood, one home/safehouse and a few limited buildings.
- The city identity is fictional and compact per GDD 1.1; no real city or country is required. All IDs, archetypes, example briefs and placements in this document are Proposed. Exact district layout, named landmarks, building count and final loot placement remain content-production details.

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

1. The only map areas are Residential, Central/Commercial, Industrial/Services and Outskirts. Medical, security, agricultural and logistics are building/service-use functions inside those four areas, not extra districts. Military/Security is an optional small site function, never a separate district.
2. Buildings are selected according to district logic, local history, access and gameplay purpose.
3. Most important buildings should be enterable; not every exterior needs a full interior.
4. The city should feel continuous and learnable, with readable streets and meaningful routes.
5. Destruction is partial and purposeful, not universal physics simulation.
6. Building identity and state use stable, versioned IDs.
7. Resource placement is contextual and deterministic where required; no district guarantees a specific item.
8. The city is fictional and compact; exact authored area layout, named locations and landmark placement remain Proposed. No real-world geography or country is needed.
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

These functional uses must be mapped to the four approved map areas in WORLD_DISTRICT_BIBLE.md. The old district-family table below is retained only as historical candidate taxonomy; it does not authorize extra districts or additional building archetypes. The finite 18-archetype roster in WORLD_DISTRICT_BIBLE.md Section 7.4 is the current controlling content boundary.

| District family | Candidate building functions | Spatial identity questions |
|---|---|---|
| Residential | detached homes, apartment blocks, row housing, small residential services | density, household access, courtyards, shared entries |
| Commercial | shops, markets, storage, offices, service premises | frontage, back-of-house access, loading and pedestrian flow |
| Industrial / Logistics | workshops, depots, warehouses, utility buildings | yards, service roads, large spans, hazardous work areas |
| Medical | clinics, pharmacies, care facilities, larger medical buildings | public/private zones, treatment access, restricted areas |
| Military / Security | checkpoints, security offices, depots, controlled facilities | perimeter, layered access, sightlines, controlled routes |
| Outskirts | farms, workshops, roadside services, low-density compounds | open approaches, long sightlines, natural barriers, service access |

Do not place a function merely because its district label suggests it. Every instance needs local plausibility and a route/resource/narrative rationale.

## 6. Legacy candidate building archetype catalog — traceability only

The IDs in this section are historical candidate vocabulary, not the active 18-definition roster. They must not be instantiated as additional building definitions. The controlling version-1 Proposed definition IDs are listed in Section 18.1–18.3; Section 18.8 gives the explicit disposition of every legacy building.def candidate ID. No automatic save migration or alias is implied.

> **Superseded taxonomy notice (2026-12-30):** The candidate rows in Sections 6.1–6.6 predate the four-area city and finite 18-archetype roster. They are not additional building types. Section 18 is the controlling crosswalk: retain, merge, downgrade to a modular variant, or retire every candidate below. No candidate in Sections 6.1–6.6 is independently authorized unless it maps to one of the 18 roster entries.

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
| `building.def.industrial.warehouse` | Warehouse | loading, storage zones, office/service core | large-scale navigation and resource risk |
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

Room archetypes are semantic starting points. The current grammar contains 23 room definitions across circulation, residential, commercial/work and medical/restricted functions. A final room must be composed and tested for circulation, visibility, interaction anchors and collision. Reusing a room tag does not require identical geometry. A room definition is not a room instance; a placed room uses a stable local_key qualified by its owning building definition/version.

## 8. Landmark and POI catalog

### 8.1 Landmark roles

| Proposed definition ID | Role | Player-facing purpose |
|---|---|---|
| `landmark.def.tall.silhouette` | Distant skyline anchor | orientation across multiple streets |
| `landmark.def.civic.node` | Civic/public anchor | district identity and route convergence |
| `landmark.def.transport.node` | Transit/transport anchor | route structure and travel history |
| `landmark.def.industrial.mass` | Large industrial silhouette | industrial district readability |
| `landmark.def.medical.anchor` | Medical landmark | high-level orientation, not a guaranteed resource |
| `landmark.def.water.edge` | Water/river/canal edge where geography supports it | natural boundary and route choice |
| `landmark.def.green.edge` | Park/green-space edge | contrast, sightline and environmental context |
| `landmark.def.elevated.route` | Bridge/overpass/raised route | vertical navigation and chokepoint |
| `landmark.def.perimeter` | Wall/fence/perimeter structure | communicates controlled or restricted space |

These roles do not assert that the final city contains a river, rail line, bridge, hospital tower or any specific real-world feature.

### 8.2 POI roles — Proposed definition roster

| Proposed definition ID | Role | Player-facing purpose |
|---|---|---|
| poi.def.resource.discovery | Resource discovery point | A bounded resource lead or cache; no guaranteed loot. |
| poi.def.shelter.rest | Sheltered rest point | A readable temporary rest opportunity; not automatically a safehouse. |
| poi.def.route.blocked_alternate | Blocked or alternate route | Communicates a route constraint and a plausible alternative. |
| poi.def.story.environmental_cluster | Environmental storytelling cluster | Delivers local history through attributable environmental evidence. |
| poi.def.story.human_trace | Human trace / community evidence | Shows a credible human presence without asserting current survival. |
| poi.def.encounter.space | Encounter space | Composes a threat/route decision using existing world entities. |
| poi.def.observation.point | Observation point | Supports sightline, scouting or information gathering. |
| poi.def.service.utility_access | Service/utility access | Provides access to an existing utility/service node; not a new district. |
| poi.def.narrative.quest_anchor | Quest/narrative anchor | Hosts a quest interaction only when its actor, evidence and prerequisites exist. |
| poi.def.shelter.outpost_candidate | Safehouse or outpost candidate | A candidate site for a player/community decision; not a guaranteed base. |

A POI must provide a reason to notice it and a clear interaction or interpretation, even when the reward is information rather than loot. These are ten reusable POI role definitions, not ten guaranteed placed locations.

### 8.2.1 Landmark/POI identity and placement boundary

- The nine landmark definitions in §8.1 and ten POI definitions in §8.2 are Proposed reusable role/archetype definitions. Their existence does not assert that a river, rail line, bridge, hospital tower, park, wall, or other specific feature exists in the fictional city.
- Every placed landmark or POI requires a separate world-scoped instance ID using the shared identity contract and a stable authored placement key. Repeated instances may share a definition but never an instance identity.
- No final landmark names, exact coordinates, district assignments or placement counts are fixed by this catalog. Level Design may place only the roles supported by the four-area city topology and scenario truth; it must not create extra districts or building archetypes.
- A POI may reference a building, route, character, service, resource batch or narrative record, but does not own or duplicate those records.
- A POI/landmark that becomes unavailable remains a historical instance/state where required; it is not recreated under the same identity to restore a quest or navigation cue.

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

- Proposed roster archetype: `building.def.residential.starting_home` (Section 18.1); the legacy ambiguous `building.def.residential.small.home` candidate is retired under Section 18.8.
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

### 10.6 `level_brief.sec.checkpoint` — Optional small watch post (legacy checkpoint brief ID)

- **Archetype mapping:** `building.def.security.small_watch_post` (Tier C, Section 18.3). The retained brief ID `level_brief.sec.checkpoint` is traceability for the merged legacy checkpoint concept, not a separate building archetype.
- **Role:** optional compact observation/route-awareness post with limited access control context. It is not a security station, fortified base, military compound or guaranteed location.
- **Layout:** one small sheltered post and a limited service area, with a readable approach and safe egress. Keep the footprint compact; no large perimeter, multiple outbuildings or complex checkpoint lanes.
- **Observation anchor:** `fixture.observation.primary` is a proposed fixture anchor only where the site has a validated sightline and safe access. The optional `construction.module.def.defense.observation_point` may use that anchor; the building does not automatically include the module or observation service.
- **Routes/access:** preserve visible approaches and at least one viable retreat route; do not create an unavoidable kill funnel. Any gate/barrier must attach to an existing authored portal/perimeter anchor and retain normal navigation access.
- **People/services:** no patrol, security faction, guard roster or staffed checkpoint is created. Any survivor presence must come from an existing character/community assignment or authored narrative event.
- **Resource context:** specialized equipment may appear only when justified by authored history and Economy's finite-stock rules; no guaranteed weapons, ammunition, vehicle or security supplies.
- **Tier:** C — optional exterior/limited-access archetype.

### 10.7 `level_brief.out.roadside.service` — Roadside service site

- Role: travel-oriented POI and contrast with dense urban blocks.
- Layout: open approach, service building, storage/service yard.
- Sightlines: long exterior sightlines with localized cover.
- Resource context: transport/maintenance goods only where the authored history supports them.
- Tier: B or C.



### 10.8 `level_brief.out.small_farmstead` — Small farmstead/garden

- **Status / authority:** Proposed full-game level-design brief for the existing `building.def.outskirts.small_farmstead` archetype in Section 18.1. It does not create another building, barn, compound or district.
- **Role:** one compact farm residence with a modest garden and limited service/storage context. It is a supplementary food-production site, not a self-sufficient settlement or large agricultural complex.
- **Exterior:** one readable residence and a small attached yard/service area with a clear local-road approach. Avoid a large barn complex, fortified perimeter, multiple outbuildings or sprawling fields.
- **Interior graph:** one main floor; the instantiated v1 graph uses `room.entry.vestibule`, `room.living`, `room.kitchen`, `room.bedroom` and `room.storage`. The optional `room.laundry.utility` node in the proposed graph template is a deferred, non-instantiated candidate: it has no portal edge and is not included in the proposed stable child-key list. Do not create a utility-room instance, door, portal, fixture anchor or traversable space from this candidate. Reconsider it only in a separately versioned graph revision that defines its intended function, stable child key, portal endpoints and QA route. Keep one clear primary circulation route; exact room count and geometry remain blockout work.
- **Proposed stable child keys:** `floor.main`; `room.entry.main`, `room.living.main`, `room.kitchen.main`, `room.bedroom.primary`, `room.storage.utility`; `portal.main_entry`, `portal.yard_service_access`. These are semantic local keys within the farmstead definition/version, not new global IDs; final authored graph validation must confirm uniqueness and endpoints.
- **Garden anchors:** `fixture.garden_plot.primary` and, only for a larger authored variant, `fixture.garden_plot.secondary`. The site supports one or two standard plot-equivalents, consistent with Agriculture §6.4.2. Each plot is a separate Agriculture-owned persistent plot instance; the construction.module.def.agriculture.garden_plot definition adds the capability at a valid anchor. Do not exceed two plots in this compact archetype.
- **Goat host anchor:** `fixture.husbandry.goat_enclosure` is a Proposed authored site fixture/host anchor, not a construction module. Its nominal clear footprint target is 4.0 × 3.0 m under Agriculture §8.3.3; it is contained, sheltered and accessible and has capacity for exactly one standard goat group (two goats). Exact placed geometry/transform and containment/collision/navigation evidence remain blockout work. If the anchor is absent or invalid, this farmstead cannot host a goat group. No goat group is implied merely by the building archetype.
- **Poultry option:** `fixture.husbandry.poultry_pen_anchor` is a candidate placement anchor for the optional `construction.module.def.husbandry.poultry_pen`. The module remains poultry-only and supports one standard poultry group (4–6 laying birds); the module is not pre-installed or guaranteed. No goat compatibility is inferred.
- **Water and production:** no well, river, utility supply, rain-capture tank or potable source is guaranteed. A water-storage module adds capacity only. Crop irrigation follows Agriculture's 250 L per active plot per seven in-game days, with its defined maximum rainfall offset; animal-care water and human drinking reserves remain separate. Production pauses when valid inputs or care are unavailable.
- **Storage/resource context:** on-site food stock remains subject to the 8 FDSU local cap and valid harvest/transfer rules. Seed, compost and feed stock follow Economy's bounded site-stock table and are not guaranteed. A harvest exceeding local capacity remains pending or moves through an explicit capacity-checked transfer; it is never deleted or duplicated.
- **Threat and access:** the yard is exposed space, not a safe zone. Any fence/gate is only an authored physical boundary; it does not grant invulnerability or security/patrol services. Keep entry, yard access and retreat routes legible for the elevated camera and permitted actor navigation.
- **Persistence:** building/child identity follows the shared identity contract. Garden plots, animal groups, host references, crop cycles and output claims remain separately owned by Agriculture; Economy/Storage owns physical stock and freshness; the building owns only authored anchors and physical site state.
- **Performance:** crop state is plot-level and animals remain group-level. No per-plant simulation, individual feeding/egg/milking schedules, breeding, slaughter or veterinary simulator is added.
- **QA acceptance:** validate the instantiated v1 room/portal graph without the deferred utility candidate, both authored exterior access paths, fixture-key uniqueness, plot anchor count, goat-host containment/capacity if present, poultry module anchor if selected, navigation/egress, storage-cap behavior, water-reservation boundaries and save identity. The utility candidate must be absent from the placed room instance and must not be treated as a failed required route. Exact dimensions, collision, visual kit and performance remain unvalidated until blockout.
- **MVP boundary:** full-game proposal only. This brief does not add agriculture, husbandry or construction to MVP 0.1.





### 10.9 `level_brief.ind.municipal_utility` — Municipal utility building

- **Status / authority:** Proposed level brief for `building.def.industrial.municipal_utility`; one bounded utility site, not a city-scale plant or network.
- **Purpose / player read:** communicate a small local control point and the physical limits of one utility function. Exterior silhouette should read as a compact fenced or service-oriented municipal facility without implying active power, water or network service.
- **Functional layout:** control room as the primary decision/interaction space; one utility/service room containing the single authored utility apparatus; one finite storage room. The optional staff/back-office room is a secondary variant only. The entry vestibule is threshold/circulation and is excluded from the §18.10 functional-room count, but remains required traversal geometry.
- **Graph mapping:** retain existing local keys `entry`, `control`, `utility`, `storage`, optional `staff`. The current `utility` node references `room.service.passage`; this archetype does not semantically describe a utility plant room. Treat this as an explicit room-archetype mismatch requiring a later room-grammar/graph review; do not silently rename it or claim a new archetype now.
- **Route/access:** exterior → entry → control → utility (restricted) → storage. The staff room branches from control and remains optional/restricted. Keep the control-to-utility transition readable and provide a safe return route; restricted access is a state, not a new exterior portal.
- **Threat / camera:** avoid a long blind corridor; preserve a view of the primary control interaction from the entry/control threshold where possible. Equipment must not obstruct the main egress path.
- **Resources / persistence:** utility operation, output and repair state belong to the owning utility/service domain. Building presence grants no power, water, network coverage, operator or spare parts. Storage stock remains finite and separately owned.
- **Lighting / audio:** restrained industrial task lighting; distinct low mechanical/electrical ambience only when the corresponding authored apparatus is present and active. No active hum implies an operational service.
- **Destruction:** damage to the apparatus may disable only the single represented utility function; no cascading city-wide outage is implied.
- **QA / unresolved:** verify entry/control/utility/storage traversal, restricted-state behavior, apparatus clearance, safe egress, camera occlusion and finite stock ownership. Resolve the `room.service.passage` versus utility-room semantic mismatch before blockout acceptance. Exact dimensions, equipment, doors and transforms remain unauthored.

### 10.10 `level_brief.res.detached_row_unit` — Detached / row-house unit

- **Status / authority:** Proposed per-unit brief for `building.def.residential.detached_row_houses`; applies to each explicitly authored unit, not to an assumed whole street or building count.
- **Purpose / player read:** ordinary domestic interior with a compact, legible route and distinct private/public spaces. Detached and row variants share the same semantic unit graph; exterior shell, party walls and access relationship vary by authored variant.
- **Functional layout:** living, kitchen and bedroom are the mandatory functional spaces. Storage is optional. Entry is threshold circulation; the upper-floor stair is optional vertical circulation and is never counted as a functional room. The 3-room minimum is achievable; the §18.10 upper allowance of five is unused flexibility, not a requirement to add rooms.
- **Graph mapping:** instantiate `unit.<stable_unit_key>.entry`, `living`, `kitchen`, `bedroom`, optional `storage`, and optional `stair` under one stable unit namespace. Stair exists only for the approved upper-floor variant. The graph's optional stair must not be interpreted as proof that the current profile's maximum-floor variant is already authored.
- **Route/access:** entry → living; living branches to kitchen and bedroom; optional storage branches from living; optional stair branches from entry. No cross-unit portals. Row party walls do not create openings; detached units retain a clear exterior approach.
- **Threat / camera:** preserve a readable retreat to the unit entry. Furniture may create local concealment but must not choke the primary path or hide the player under supported camera rotations.
- **Resources / persistence:** household stock and occupancy are not guaranteed. Per-unit building/room identities must remain stable across repeated units; no occupant or sleeping slot is inferred from a bedroom node.
- **QA / unresolved:** test detached and row party-wall variants, per-unit namespace uniqueness, optional storage/stair presence, floor mapping for upper-floor variants, actor traversal and egress. The profile's 5-room ceiling is not currently represented by the graph; retain as unused headroom unless a later approved graph revision supplies another functional room. Exact unit count, dimensions and transforms remain open.

### 10.11 `level_brief.res.small_apartment_block` — Small apartment block

- **Status / authority:** Proposed brief for `building.def.residential.small_apartment_block`; maximum two floors and only the bounded authored unit set in §18.10.
- **Purpose / player read:** a shared residential access core serving separately identifiable compact units. The exterior must communicate a small walk-up block, not a high-rise or a guaranteed occupied building.
- **Functional layout and count:** per unit, living, kitchen and bedroom are mandatory functional spaces; storage is optional. Unit entry is threshold circulation. Shared lobby, corridor and stair are building-core circulation and are excluded from the per-unit room envelope. Thus the current graph yields 3–4 functional rooms per unit; the profile's 2-room lower variant is not represented by the current graph and remains an explicit graph/profile variant gap.
- **Graph mapping:** shared keys `lobby`, `corridor`, `stair`; per-authored-unit keys use `unit.<stable_unit_key>.<local_key>` for entry/living/kitchen/bedroom/optional storage. Unit count must be explicitly authored and within §18.10; do not infer it from the graph template.
- **Route/access:** exterior.main → lobby → corridor; corridor connects to shared stair and each authored unit entry. Inside each unit, entry → living; living branches to kitchen and bedroom; optional storage branches from entry. No unit-to-unit portals or implied roof access.
- **Threat / camera:** shared core should offer clear orientation and at least one readable retreat to exterior. Door swings, clutter and stair geometry must not create navigation bottlenecks. Keep shared-core sightlines short enough for the elevated camera to preserve actor readability.
- **Resources / persistence:** no implied occupancy, beds, community service or shared inventory. Each unit's stock and any sleeping slot require separate owner-domain records.
- **QA / unresolved:** validate stable unit namespaces, shared-vs-per-unit graph identity, floor IDs and stair landings, all unit doors, exterior egress, navigation and camera occlusion. Decide whether a 2-room-per-unit variant is required; if yes, revise graph/profile together under change control rather than deleting a mandatory room informally. Exact unit count, geometry and transforms remain open.

### 10.12 `level_brief.out.agricultural_shed` — Agricultural shed

- **Status / authority:** Proposed brief for `building.def.outskirts.agricultural_shed`; a small agricultural work/storage building, not a barn complex or animal facility.
- **Purpose / player read:** identify a practical rural work/storage space through a simple roofed mass, broad service opening where justified and a compact approach from the site. The building does not imply active production or livestock.
- **Functional layout:** one tool/storage function and one covered work function; optional small office. Entry remains circulation. The current graph has `bay` (`room.loading.bay`), `storage` (`room.storage`), and `work` (`room.service.passage`). The work node's service-passage archetype is semantically suspicious for a covered work area; do not count it as circulation merely to force the profile count. This requires an explicit archetype/role decision.
- **Graph / route:** entry → bay; bay connects to storage and work; optional restricted office branches from work. Keep a continuous actor route between entry and the functional work/storage spaces. Large vehicle access is not implied by the loading-bay tag; vehicle compatibility requires explicit clearance and site access evidence.
- **Threat / camera:** avoid deep blind storage aisles; preserve a visible approach and retreat. Exterior work apron is exposed site space, not an interior room or safe zone.
- **Resources / persistence:** seed, feed, tools and harvested goods are finite and owner-domain controlled. No animal group, crop plot, water source or production rate is implied.
- **QA / unresolved:** decide whether loading bay and storage are distinct functional areas or a combined tool/storage zone; decide the correct semantic role/archetype for the covered work node. Verify roof/clearance, access opening, navigation, safe egress and storage ownership. No new room archetype or dimensions are authorized here.

### 10.13 `level_brief.out.roadside_service_stop` — Roadside service stop

- **Status / authority:** Proposed brief for `building.def.outskirts.roadside_service_stop`; a small roadside POI, not a functioning fuel station or full vehicle service center.
- **Purpose / player read:** offer a recognizable pause point on a travel route, with a public-facing room and limited back-of-house service/storage.
- **Functional layout:** public room and a service/storage function; optional small bay. Entry is circulation. Existing graph keys are `entry`, `public`, `service`, `stock`, optional `bay`. The `service` node uses `room.service.passage`, while the profile calls for a service/storage room. Its semantic role must be resolved in the level brief; do not automatically treat it as circulation or as a fully equipped service room.
- **Route/access:** exterior → entry → public → service; restricted storage branches from service; optional bay branches from service. Keep public and restricted zones visually distinct. Secondary exterior access, if needed, must be explicitly authored as a distinct exterior portal and validated against the 2-portal profile.
- **Threat / camera:** open approach and long exterior sightlines with localized cover; avoid a single unavoidable funnel at the public entrance. Interior clutter must not block retreat.
- **Resources / persistence:** no guaranteed fuel, food, staff, repair capability or vehicle. Stock is finite and separately owned; repair requires compatible tools, parts, labor and a valid work order.
- **QA / unresolved:** resolve whether `service` is a distinct functional service area or circulation and whether `stock` is separate or combined with it. Validate public/restricted access, optional bay clearance, exterior approach, egress and camera readability. Exact exterior door count and geometry remain open.

### 10.14 `level_brief.sec.small_watch_post` — Small watch post

- **Status / authority:** Proposed full-game brief for `building.def.security.small_watch_post`; replaces no other roster entry and does not create a staffed checkpoint.
- **Purpose / player read:** a compact sheltered observation position with minimal supporting storage only in an authored optional variant.
- **Functional layout:** the shelter and observation/control position may be one compact combined post or two distinct small spaces. The current graph separates `shelter` (entry vestibule) and `post` (control room), while the profile permits 1–2 areas. The level brief must decide the physical combination; until then, count 1–2 according to the placed variant rather than asserting a universal mapping. Optional `store` is a separate restricted storage space.
- **Route/access:** exterior.access → shelter → post; optional restricted post.store. Maintain a visible approach, validated observation sightline and safe retreat. No gate, perimeter or secondary access is implied.
- **Threat / camera:** observation is useful only if the player and approaching threats remain legible; do not sacrifice safe egress for a long sightline. Avoid a fortified kill-box.
- **People / services:** no guard, patrol, security faction, roster, weapon cache or active alert service is created.
- **QA / unresolved:** author whether shelter/post are combined or distinct; verify sightline, camera, access/egress, optional store and actor navigation. Observation module eligibility remains conditional on the validated anchor; no observation service is present by default.



### 10.15 `level_brief.ind.large_shell` — Large industrial shell

- **Status / authority:** Proposed brief for `building.def.industrial.large_shell`; exterior shell only unless one limited-access interior area is explicitly authored. Not a factory floor or production facility.
- **Purpose / player read:** establish industrial scale and environmental history through the exterior mass, structural condition and site relationship. The silhouette must not promise an enterable interior where none is authored.
- **Functional layout / graph mapping:** existing `shell` key references `room.loading.bay` **or** an exterior-only shell representation; these are not equivalent. If exterior-only, the shell must be treated as non-interior envelope/site scope and not as a traversable room. Optional `service` is the sole permitted limited-access interior area and is counted only when explicitly authored, accessible and connected. The current graph encoding is ambiguous and requires a later schema/graph disposition; do not infer interior traversal from the mandatory shell node.
- **Route/access:** no interior route exists in the exterior-only variant. In the limited-access variant, author one explicit portal from shell/site threshold to service and validate it; blocked/unsafe access remains blocked rather than silently passable.
- **Threat / camera:** exterior mass may occlude camera and sightlines; test approach, retreat and threat readability around the perimeter. No internal navigation mesh is implied by the shell.
- **Resources / persistence:** no production line, machinery, stock, power service or factory capacity is implied. Any found object must be separately authored and finite.
- **QA / unresolved:** settle the exterior-shell versus traversable-loading-bay representation, ensure the graph node kind and portal endpoint reflect that choice, and test the optional service area only when present. Confirm no unsupported interior route, module anchor or capacity is exposed. Exact dimensions, structural state and geometry remain unvalidated.

### 10.16 `level_brief.res.community_shelter` — Community shelter

- **Status / authority:** Proposed brief for `building.def.residential.community_shelter`; a bounded shared shelter, not a settlement headquarters, hospital or guaranteed staffed refuge.
- **Purpose / player read:** communicate communal refuge through a clearly readable shared entrance, gathering space and limited sleeping/storage functions. Its presence does not guarantee safety, occupancy, supplies or faction control.
- **Functional layout:** shared living/gathering, kitchen, two separately keyed sleeping rooms and storage are the current graph's functional spaces. Entry is threshold circulation. The profile's optional treatment/service room is absent from the graph and remains a documented coverage gap; do not repurpose the shared room or either sleeping room as treatment.
- **Graph mapping:** retain `entry`, `shared`, `living`, `kitchen`, `sleep.a`, `sleep.b`, `storage`. A future treatment/service space requires a separately reviewed node/archetype and explicit access edge; it is not part of this brief's current room count.
- **Route/access:** exterior → entry → shared hub; shared hub branches to living, kitchen, both sleeping rooms and storage. Keep restricted stock or private sleeping access legible if later authored; no additional lock or staff-only state is implied by the graph.
- **Threat / camera:** shared hub must allow orientation and multiple readable exits into branches without turning sleeping rooms into dead-end traps. Keep furniture and beds outside primary navigation paths.
- **Resources / persistence:** no guaranteed residents, bed occupancy, food, medical supplies or active community service. Occupancy, stock and any treatment capability belong to their owning systems and require explicit records.
- **Lighting / audio:** warm, practical communal lighting is conditional on available power/light sources; avoid implying an operational generator. Ambient evidence may communicate prior use without asserting current occupants.
- **QA / unresolved:** validate all six hub branches, actor traversal, bed/door clearance, privacy/readability and egress. Reconcile the missing optional treatment/service room through graph/profile change control before claiming that capability. No MVP refuge or NPC roster is created.

### 10.17 `level_brief.com.general_grocery` — General grocery

- **Status / authority:** Proposed brief for `building.def.commercial.general_grocery`; the existing `level_brief.com.corner.shop` is its high-level concept reference, not a second building definition.
- **Purpose / player read:** a compact neighborhood grocery with an immediately readable public sales floor, service counter and restricted stockroom.
- **Functional layout:** sales floor, counter/service and stockroom are the current graph's distinct functional areas. Entry is circulation. Optional back office branches from stockroom. The profile's cold-storage wording is not fulfilled by the optional office node; cold storage remains unmodeled unless separately authored as an explicit room/module and backed by Economy/temperature rules.
- **Graph mapping:** `entry` → `sales` → `counter` → restricted `stock` → optional restricted `office`. Keep the existing keys and access states; do not infer a rear exterior delivery portal.
- **Route/access:** public route must be legible from entry to sales/counter. Stockroom access is restricted and should be visually distinct without requiring an arbitrary lock. Any delivery access is a separate authored exterior portal, not implied by stockroom adjacency.
- **Threat / camera:** shelf rows provide partial cover and sightline choices but retain at least one readable continuous public route. Avoid shelf spacing that creates AI navigation traps or fully occludes the player.
- **Resources / persistence:** merchandise is finite stock with Economy ownership; no guaranteed food, medicine, refrigeration, powered cold chain or active shop operation. Loot distribution must not promise a fixed item set.
- **Lighting / audio:** retail lighting and refrigeration sounds only when corresponding fixtures and power state exist. No refrigeration sound or cold-storage capability is implied by the office node.
- **QA / unresolved:** test sales/counter/stock traversal, restricted stock access, shelf collision, camera occlusion and stock persistence. Cold-storage coverage remains a separate design gap. Tier B/C follows authored importance; no quest or service is guaranteed.

### 10.18 `level_brief.ind.warehouse_storage` — Warehouse storage

- **Status / authority:** Proposed brief for `building.def.industrial.warehouse_storage`; a bounded storage facility, not a logistics network or guaranteed distribution hub.
- **Purpose / player read:** communicate bulk storage and handling through a clear loading interface and a small number of legible storage zones.
- **Functional layout:** loading bay, main storage, secondary stockroom and office are distinct functional spaces. The service-passage node is a traversable support/circulation area; whether it has an independent function must be resolved during blockout, but it remains part of navigation and egress. Do not count the exterior loading interface as an interior room.
- **Graph mapping:** exterior → `loading`; loading branches to `main` and `service`; main connects to `secondary` and restricted `office`. Preserve these local keys and the restricted office edge.
- **Route/access:** loading route must support the authored handling method; vehicle access, turning radius and dock equipment are not implied by the loading-bay archetype. Keep a continuous pedestrian path independent of any vehicle maneuver area.
- **Threat / camera:** long aisles must be broken into readable sightline segments; stacked props cannot block navigation or create invisible threat approach routes. Provide a clear return path to loading/exterior.
- **Resources / persistence:** storage stock is finite, individually owned and capacity-checked. No specific commodity, vehicle, staff, operating logistics or guaranteed inventory is implied.
- **Damage / persistence:** structural damage may affect only explicitly authored racks/doors/fixtures; stock loss or transfer must follow owner-system rules and cannot be inferred from visual destruction.
- **QA / unresolved:** validate loading access, aisle widths, rack collision, office restriction, service-area traversal, egress and storage-capacity/persistence. Define handling clearance only after the intended manual/vehicle workflow is selected. No exact dimensions or capacity are asserted.

### 10.19 `level_brief.com.local_pharmacy` — Local pharmacy

- **Status / authority:** Proposed brief for `building.def.commercial.local_pharmacy`; a small retail pharmacy, not a clinic or guaranteed source of prescription/infection medicine.
- **Purpose / player read:** distinguish a public sales/counter zone from a restricted medical-storage area and optional back office.
- **Functional layout:** sales floor, service counter and medical storage are distinct functional areas. Entry is circulation. Optional back office is accessed through medical storage in the current graph; preserve that topology unless a reviewed revision changes it.
- **Graph mapping:** `entry` → `sales` → `counter` → restricted `med.store` → optional restricted `back`. Do not reinterpret the pharmacy as a treatment facility; no consultation/treatment room is present in this graph.
- **Route/access:** public access ends at the counter; storage and back office are restricted. Restriction may be physical, locked or otherwise authored, but must communicate a plausible access boundary and preserve valid navigation when open.
- **Threat / camera:** counter and display fixtures may shape cover and sightlines but must not trap the player at the entry. Keep the restricted threshold visible enough to communicate access state.
- **Resources / persistence:** medicines and supplies are finite Economy/medical-domain stock. No guaranteed special infection drug, prescription, pharmacist, powered refrigeration or active dispensing service. Special medicine placement follows Survival distribution fairness and all applicable medical rules.
- **Lighting / audio:** refrigeration or alarm cues only when corresponding powered fixtures exist. Do not imply cold storage from `room.medical.storage` alone.
- **QA / unresolved:** verify public/restricted route, storage access, optional back-office reachability, stock persistence, camera visibility and no accidental treatment interaction. This archetype provides scavenging context only, not medical care.

### 10.20 `level_brief.com.hardware_general_goods` — Hardware and general goods

- **Status / authority:** Proposed brief for `building.def.commercial.hardware_general_goods`; neighborhood hardware retail, not a guaranteed weapon, ammunition or specialist industrial supplier.
- **Purpose / player read:** readable sales floor and counter supported by a restricted stockroom; optional service passage is a bounded variant.
- **Functional layout:** sales floor, counter and stockroom are the mandatory functional areas. Entry is circulation. Optional service-passage node is not automatically a second sales or work room; its purpose must be defined in the authored variant before it is counted as functional space.
- **Graph mapping:** `entry` → `sales` → `counter` → restricted `stock` → optional `service`. Keep optional service passage connected to stock as authored; do not create an exterior service door by inference.
- **Route/access:** maintain a clear customer route and a distinct restricted stock boundary. Heavy goods must be staged outside primary player/AI paths; shelving must retain readable sightlines.
- **Threat / camera:** use low display fixtures and limited aisle occlusion; avoid weapon-like silhouettes or prop placement that promises a particular item category. No kill funnel at the counter.
- **Resources / persistence:** ordinary hardware/general-goods stock is finite and context-driven. No guaranteed weapons, ammunition, tools, fuel, rare parts or operating staff. Regulated items remain subject to separate content and distribution rules.
- **QA / unresolved:** validate aisle navigation, counter access, restricted stock state, optional service node function, camera occlusion and inventory ownership. Define service-node use before blockout acceptance; do not infer it from archetype name alone.

### 10.21 `level_brief.com.small_service_office` — Small service office

- **Status / authority:** Proposed brief for `building.def.commercial.small_service_office`; a small administrative/service workplace, not a government authority, staffed public service or guaranteed quest hub.
- **Purpose / player read:** a reception-facing entry sequence with one primary office, records storage and optional secondary office/corridor variant.
- **Functional layout:** reception, primary office and records storage are mandatory functional areas. Entry is threshold circulation. Optional second office is a distinct functional room; optional corridor is circulation and does not increase functional-room count. Records access is restricted from the primary office.
- **Graph mapping:** `entry` → `reception` → `office.a` → restricted `records`; optional `corridor` branches from `office.a` and optional restricted `office.b` branches from corridor. The optional corridor and office should be authored as a coherent pair; do not instantiate office.b without a valid route.
- **Route/access:** public approach terminates at reception; office and records are controlled zones. Keep the primary egress path direct and ensure optional corridor does not create an inaccessible pocket.
- **Threat / camera:** short sightlines and simple room relationships support orientation; furniture and filing storage must not block the main route. Avoid a maze of cubicles.
- **Resources / persistence:** records are environmental/narrative content with explicit persistence rules; no real-world identity data, guaranteed quest clue, active staff or operational public service is implied.
- **Audio / lighting:** quiet office ambience only when supported by authored sources; lighting state follows world power and fixture state.
- **QA / unresolved:** validate optional corridor/office pairing, records restriction, reception-to-exit legibility, navigation, camera occlusion and save ownership for any persistent evidence. No staff roster or service outcome is created.

### 10.22 `level_brief.ind.garage_vehicle_repair` — Garage and vehicle repair

- **Status / authority:** Proposed brief for `building.def.industrial.garage_vehicle_repair`; distinct from the main workshop and not a guaranteed operational repair service.
- **Purpose / player read:** communicate a vehicle-oriented work bay with tool/parts storage and direct relationship to an exterior yard.
- **Functional layout:** workshop bay, tools storage and parts stockroom are mandatory functional spaces. Entry is circulation. Optional office is a secondary support space. Yard is an exterior/site endpoint, not an interior room.
- **Graph mapping:** exterior → `entry` → `bay`; bay branches to `tools`, `parts` and exterior `yard`; optional `office` branches from entry. Preserve the yard endpoint as exterior/site scope and do not count it as a room.
- **Route/access:** the bay-to-yard connection is a distinct site access path. Vehicle entry, vehicle turning/parking, lift pits and repair clearance require authored geometry and compatible vehicle rules; the graph alone proves none of them. Keep a pedestrian egress path independent of vehicle placement.
- **Threat / camera:** vehicle shells and equipment may occlude the camera; preserve readable player silhouettes and safe retreat around the bay. Avoid clutter inside the bay's required working envelope.
- **Resources / persistence:** tools and parts are finite stock; a repair action requires compatible vehicle state, tools, parts, skill/time and a valid work order. The building does not imply staff, fuel, a lift, spare vehicles or an active service.
- **Damage / persistence:** persistent repair state belongs to vehicle/repair systems; building owns only its physical site and authored fixture state.
- **QA / unresolved:** verify yard endpoint classification, bay-to-yard access, pedestrian egress, vehicle clearance if vehicles are supported, tool/parts stock ownership, optional office route and camera/navigation. Exact yard size, vehicle count and repair capability remain unauthored.

### 10.23 Building-graph to level-brief coverage index

The following index establishes one primary candidate brief for each of the 18 building graph definitions. This is a documentation crosswalk only; it does not approve every candidate location or imply that all archetypes are included in MVP.

| Building graph definition | Primary level brief | Mapping status / note |
|---|---|---|
| `building.def.residential.starting_home` | `level_brief.res.starter.home` (§10.1) | Direct candidate mapping; MVP relevance remains as stated in §10.1 |
| `building.def.residential.community_shelter` | `level_brief.res.community_shelter` (§10.16) | Direct proposed mapping; optional treatment/service node gap remains |
| `building.def.medical.small_center` | `level_brief.med.clinic` (§10.5) | Direct candidate mapping; clinic is not a guaranteed operating service |
| `building.def.commercial.general_grocery` | `level_brief.com.general_grocery` (§10.17) | Direct proposed mapping; §10.3 is its concept reference, not another graph |
| `building.def.industrial.main_workshop` | `level_brief.ind.workshop` (§10.4) | Direct candidate mapping; distinct from vehicle-repair garage |
| `building.def.industrial.warehouse_storage` | `level_brief.ind.warehouse_storage` (§10.18) | Direct proposed mapping |
| `building.def.industrial.municipal_utility` | `level_brief.ind.municipal_utility` (§10.9) | Direct proposed mapping; utility node archetype mismatch remains |
| `building.def.outskirts.small_farmstead` | `level_brief.out.small_farmstead` (§10.8) | Direct proposed mapping; full-game only |
| `building.def.residential.detached_row_houses` | `level_brief.res.detached_row_unit` (§10.10) | Per-unit mapping; no assumed unit count |
| `building.def.residential.small_apartment_block` | `level_brief.res.small_apartment_block` (§10.11) | Shared-core plus per-authored-unit mapping |
| `building.def.commercial.local_pharmacy` | `level_brief.com.local_pharmacy` (§10.19) | Direct proposed mapping; no treatment room or guaranteed special medicine |
| `building.def.commercial.hardware_general_goods` | `level_brief.com.hardware_general_goods` (§10.20) | Direct proposed mapping |
| `building.def.commercial.small_service_office` | `level_brief.com.small_service_office` (§10.21) | Direct proposed mapping |
| `building.def.industrial.garage_vehicle_repair` | `level_brief.ind.garage_vehicle_repair` (§10.22) | Direct proposed mapping; distinct from main workshop |
| `building.def.outskirts.agricultural_shed` | `level_brief.out.agricultural_shed` (§10.12) | Direct proposed mapping; work-node role unresolved |
| `building.def.outskirts.roadside_service_stop` | `level_brief.out.roadside_service_stop` (§10.13) | Direct proposed mapping; service-node role unresolved |
| `building.def.security.small_watch_post` | `level_brief.sec.small_watch_post` (§10.14) | Direct proposed mapping; legacy brief ID §10.6 retained for traceability |
| `building.def.industrial.large_shell` | `level_brief.ind.large_shell` (§10.15) | Direct proposed mapping; shell/interior representation unresolved |

`level_brief.res.common.home` (§10.2) remains a generic residential variation brief and is not counted as a nineteenth graph definition. `level_brief.com.corner.shop` (§10.3) is retained as a high-level concept reference to the general-grocery archetype, not as a separate building graph. The older `level_brief.sec.checkpoint` ID (§10.6) remains a traceability alias for the small-watch-post concept, not a separate checkpoint archetype.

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

- Final relative placement of the four defined map areas and their few main streets/short secondary routes.
- Exact instance count and placement of the 18 building archetypes; 18 is a type count, not a building count.
- Which existing landmarks are unique authored assets.
- Modular room kits and which Tier B layouts receive limited floor variants.
- Which Tier A interiors need unique authored room graphs.
- Runtime/seed-specific instance occupancy, access, damage and quest/event bindings within the existing roster. Scenario-level starting rules are specified in `WORLD_DISTRICT_BIBLE.md` §13.2, with content fallbacks in `MAIN_QUEST_CATALOG.md` §5.1 and `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` §10.1.
- Validate the Economy §7.1.5 deterministic building-stock resolver against the 18-archetype roster and scenario access/fairness rules; exact building-instance counts and placement remain separate open level-design work.
- Target density and performance budget by area.
- Any authored destruction set-piece with a clear gameplay purpose.

These are not all immediate Product Owner questions. The team should develop representative prototypes and present only consequential alternatives that affect approved product identity or scope.

## 17. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain authoritative.
- `WORLD_DISTRICT_BIBLE.md` owns city/district principles; `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` owns building behavior; this catalog owns candidate content taxonomy and level briefs.
- No candidate ID or brief is Canon without approval.
- A content change must identify affected routes, quests, resources, AI, audio, save data, localization and QA.
- Never silently expand MVP or imply that a catalog entry is implemented.
- Exact city, building counts, content placement and balancing remain open until grounded by level prototypes and performance evidence.

---

## 18. Controlling crosswalk to the finite 18-archetype city roster

**Authority:** WORLD_DISTRICT_BIBLE.md Section 7.4 owns the finite roster and four-area placement rules. This section maps legacy candidate IDs and reusable briefs to that roster. Anything not mapped to one of the 18 entries is retired or reduced to a room/prop/visual variant; it cannot become an additional building type without a Product Owner scope decision.

**Proposed stable definition IDs:** the second column of Sections 18.1–18.3 assigns one version-1 candidate ID to each of the 18 roster archetypes using the shared namespace building.def.<family>.<archetype> from CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md. These are owner-controlled definition IDs, not placed instance IDs; each placed building still requires a world-scoped instance ID and authored placement key. The names and version-1 assignments remain Proposed and are not approved Save identities.

### 18.1 Eight Tier A authored interior anchors

| Roster archetype | Proposed definition ID (version 1) | Legacy candidate IDs / briefs retained | Consolidation rule |
|---|---|---|
| Starting home | building.def.residential.starting_home | residential.small.home; level_brief.res.starter.home | One authored starting-home definition. Common-home brief is a room-dressing variant, not another archetype. |
| Small shared community hall/shelter | building.def.residential.community_shelter | residential.communal | One compact common-room/shelter building; no separate communal residence and faction headquarters. |
| Small medical center | building.def.medical.small_center | medical.clinic; level_brief.med.clinic | The only signature medical interior; treatment, consultation and limited storage share one small clinic grammar. |
| General grocery | building.def.commercial.general_grocery | commercial.grocery | Compact local store; no separate market or supermarket archetype. |
| Main workshop | building.def.industrial.main_workshop | industrial.workshop; level_brief.ind.workshop | Main repair/production interior for The Works. |
| Warehouse/cargo storage | building.def.industrial.warehouse_storage | industrial.warehouse | Retail storage and transport-depot storage merge into context variants. |
| Small municipal utility facility | building.def.industrial.municipal_utility | industrial.utility | One limited service site; no city-scale utility campus. |
| Small farmstead/garden | building.def.outskirts.small_farmstead | outskirts.farm.home | Farm residence, garden and small service/storage combine into one compact site, not a compound; see proposed level brief §10.8. |

**Proposed husbandry host constraint:** `building.def.outskirts.small_farmstead` is the only currently named candidate host for a goat-compatible enclosure zone. If a placed farmstead is authored to host a goat group, its site brief must explicitly include a contained, sheltered and accessible enclosure zone with a stable building-local key and a declared capacity. The building archetype name alone does not imply that the zone exists. This is an optional site feature within the existing farmstead, not a new building archetype, barn or compound. If no compatible zone is authored, no goat group may be assigned there. Exact footprint, capacity and geometry remain open level-design data.

### 18.2 Eight Tier B modular archetypes

| Roster archetype | Legacy candidate IDs / briefs retained | Consolidation rule |
|---|---|---|
| Detached/row houses | building.def.residential.detached_row_houses | residential.small.home; residential.row.home | Detached and row forms are exterior/room-graph variants in one modular family. |
| Small apartment block | building.def.residential.small_apartment_block | residential.apartment.low | Low-rise only; mid-rise candidate retired. |
| Local pharmacy | building.def.commercial.local_pharmacy | commercial.pharmacy | Small pharmacy only; may share frontage or be combined with a shop. |
| Hardware/general-goods shop | building.def.commercial.hardware_general_goods | commercial.corner.shop; level_brief.com.corner.shop | Hardware/general goods are stock/theme variants, not separate buildings. |
| Small civic/service office | building.def.commercial.small_service_office | commercial.office.small | One small office; no administrative complex. |
| Garage/vehicle repair | building.def.industrial.garage_vehicle_repair | industrial.depot (service-bay subset) | Reuse service-bay grammar and workshop kit; no separate transport depot. |
| Agricultural shed/tool store | building.def.outskirts.agricultural_shed | outskirts.barn | Small shed/tool-store variant, not a large barn complex. |
| Small roadside service stop | building.def.outskirts.roadside_service_stop | outskirts.roadside.service; level_brief.out.roadside.service | Compact roadside building; no fuel or vehicle service guaranteed. |

### 18.3 Two Tier C exterior/limited-access archetypes

| Roster archetype | Legacy candidate IDs / briefs retained | Consolidation rule |
|---|---|---|
| Optional small watch post | building.def.security.small_watch_post | security.checkpoint; level_brief.sec.checkpoint | Retained legacy checkpoint brief maps only to this one optional Tier C watch post; not a security district, base or guaranteed location. |
| Large industrial shell | building.def.industrial.large_shell | industrial.factory.small (exterior shell only) | Downgrade factory to exterior/limited-access shell; no full factory interior or industrial campus. |

### 18.4 Retired candidates — not separate building archetypes

The following candidates are removed from the active city archetype roster. Useful functions may appear only as rooms, props or contextual variants inside one of the 18 retained archetypes:

- residential.apartment.mid — retired; no mid-rise/high-rise block.
- commercial.warehouse.retail — merged into warehouse/cargo storage.
- industrial.depot — no separate transport depot; only service-bay grammar reused by garage/workshop.
- medical.care.home — no separate care facility; a care room may fit the medical center or community hall if justified.
- medical.hospital.wing — retired; no hospital wing/campus.
- medical.lab.small — retired; no standalone research/diagnostic lab.
- security.station — retired; a small desk/room may fit the optional watch post or civic office.
- security.depot — retired; storage may be a locked room in an existing building, not a weapons depot.
- security.compound — retired; no compound or military/security perimeter site.
- outskirts.small.compound — retired; no multi-building defensive compound.
- commercial.corner.shop is not a second entry when used as a hardware/general-goods shop; it is the same small-shop archetype.
- residential.small.home is not an extra entry when used for common residential variants; the Tier A starting home remains its single authored instance and common houses use the Tier B modular family.

### 18.5 Room grammar and level briefs do not expand the roster

Room functions in Sections 7.1–7.4 are reusable rooms, not building archetypes. Reception, treatment, storage, office, loading bay, security desk or care room may exist only where they fit an approved building above.

The seven level-design briefs in Section 10 map as follows:
- Starter home — Tier A starting home.
- Common residential interior — Tier B detached/row-house room variant.
- Corner shop — Tier B hardware/general-goods shop.
- Repair workshop — Tier A main workshop.
- Local clinic — Tier A small medical center.
- Security checkpoint — Tier C optional small watch post.
- Roadside service — Tier B small roadside service stop.

### 18.6 Landmark and POI boundary

Landmarks and POIs are navigation/content anchors, not additional buildings or map districts. Use only a few recognizable landmarks, normally one principal landmark per map area. A landmark may be a silhouette, street feature or one of the 18 buildings; it does not require a new building archetype. Do not add a second layer of district/neighborhood landmarks that overbuilds the map.

### 18.7 Authority and change control

1. WORLD_DISTRICT_BIBLE.md Section 7.4 controls the 18 archetypes and their four-area placement.
2. This Section 18 controls legacy candidate disposition and level-brief mapping.
3. BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md controls door, wall, window, room, destruction and access behavior.
4. GDD.md controls product-level world/building constraints.
5. Any 19th archetype, separate medical/security district, hospital campus, military compound, high-rise block or large logistics hub is out of scope unless the Product Owner explicitly approves a scope change.
6. This crosswalk does not authorize MVP expansion or claim that any building is implemented.


### 18.8 Legacy building.def candidate ID disposition — PROPOSED

The earlier candidate tables in Section 6 used 27 building.def identifiers. They are not a second active roster. The following disposition is the only permitted interpretation of those historical candidate IDs relative to the finite 18-definition roster.

| Legacy candidate definition ID | Disposition | Current roster target / handling |
|---|---|---|
| building.def.residential.small.home | Retire as ambiguous candidate | It previously covered both the authored starting home and generic residential variants. Use building.def.residential.starting_home for the unique start anchor and building.def.residential.detached_row_houses for modular Tier B houses. No one-to-many alias. |
| building.def.residential.row.home | Merge alias | building.def.residential.detached_row_houses |
| building.def.residential.apartment.low | Merge alias | building.def.residential.small_apartment_block |
| building.def.residential.apartment.mid | Retired | No mid-rise/high-rise archetype. |
| building.def.residential.communal | Merge alias | building.def.residential.community_shelter |
| building.def.commercial.corner.shop | Merge alias | building.def.commercial.hardware_general_goods |
| building.def.commercial.grocery | Merge alias | building.def.commercial.general_grocery |
| building.def.commercial.pharmacy | Merge alias | building.def.commercial.local_pharmacy |
| building.def.commercial.office.small | Merge alias | building.def.commercial.small_service_office |
| building.def.commercial.warehouse.retail | Merge alias / context variant | building.def.industrial.warehouse_storage; retail-storage context only, not a second archetype. |
| building.def.industrial.workshop | Merge alias | building.def.industrial.main_workshop |
| building.def.industrial.warehouse | Merge alias | building.def.industrial.warehouse_storage |
| building.def.industrial.depot | Retired as standalone archetype | A bounded service-bay function may appear within building.def.industrial.garage_vehicle_repair; no transport depot or separate dispatch complex. |
| building.def.industrial.utility | Merge alias | building.def.industrial.municipal_utility |
| building.def.industrial.factory.small | Retired as full production facility | The exterior-only building.def.industrial.large_shell is a bounded new roster definition, not an automatic alias or restored factory interior. |
| building.def.medical.clinic | Merge alias | building.def.medical.small_center |
| building.def.medical.care.home | Retired | A care room may fit an approved existing building where justified. |
| building.def.medical.hospital.wing | Retired | No hospital wing/campus. |
| building.def.medical.lab.small | Retired | No standalone laboratory. |
| building.def.security.checkpoint | Merge alias | building.def.security.small_watch_post |
| building.def.security.station | Retired | A desk/room may fit an approved civic or watch-post building. |
| building.def.security.depot | Retired | No weapons/equipment depot archetype. |
| building.def.security.compound | Retired | No compound or military/security perimeter site. |
| building.def.outskirts.farm.home | Merge alias | building.def.outskirts.small_farmstead |
| building.def.outskirts.barn | Merge alias | building.def.outskirts.agricultural_shed |
| building.def.outskirts.roadside.service | Merge alias | building.def.outskirts.roadside_service_stop |
| building.def.outskirts.small.compound | Retired | No multi-building defensive compound. |

**Compatibility rule:** these are authoring-time dispositions only. No legacy candidate ID is assumed to exist in a shipped save. If a future supported save contains one, the persistence owner must retain the exact source identity or define a separately approved deterministic mapping with provenance, loss analysis and recovery. The ambiguous residential.small.home candidate and the semantically downgraded industrial.factory.small candidate must fail closed rather than auto-map.


### 18.7 Authority and change control

1. WORLD_DISTRICT_BIBLE.md Section 7.4 controls the 18 archetypes and their four-area placement.
2. This Section 18 controls legacy candidate disposition and level-brief mapping.
3. BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md controls door, wall, window, room, destruction and access behavior.
4. GDD.md controls product-level world/building constraints.
5. Any 19th archetype, separate medical/security district, hospital campus, military compound, high-rise block or large logistics hub is out of scope unless the Product Owner explicitly approves a scope change.
6. This crosswalk does not authorize MVP expansion or claim that any building is implemented.

### 18.9 Construction-module host and local-anchor registry — PROPOSED

This registry assigns candidate host archetypes and stable semantic local anchor keys to the existing twelve module definitions. It does not assert that a placed building contains the anchor; the level brief and actual blockout must author and validate it. Keys are building-local and qualified by the exact building definition/version and placed building instance. They are not global IDs, room archetypes or automatic placement permission.

| Module | Candidate host archetype(s) | Required host room/site | Proposed stable local anchor key | Placement constraint |
|---|---|---|---|---|
| shelter.sleeping_area | building.def.residential.community_shelter; conditional building.def.residential.small_apartment_block | room.bedroom or a purpose-authored shared sleeping room | fixture.module_anchor.sleeping_area.primary | Anchor must expose exactly two authored sleeping-slot IDs; each slot must fit the room graph and preserve primary circulation/egress. |
| storage.shelving | building.def.industrial.warehouse_storage; building.def.industrial.main_workshop; building.def.outskirts.small_farmstead | room.storage or room.stockroom | fixture.module_anchor.storage.shelving.primary | Storage owner defines capacity/category profile; shelving cannot obstruct a portal, aisle or required access path. |
| utility.water_storage | building.def.industrial.municipal_utility; building.def.outskirts.small_farmstead; building.def.residential.community_shelter | Authored utility/service area or contained exterior yard | fixture.module_anchor.utility.water_storage.primary | Host must validate structural support, containment, access and an actual source/delivery path; empty capacity is not water stock. |
| utility.water_treatment | building.def.industrial.municipal_utility; conditional building.def.outskirts.small_farmstead | Authored water-processing worksite with a valid untreated-water source | fixture.module_anchor.utility.water_treatment.primary | Must be distinct from water storage; recipe station and safety capability are both required; no potable source is implied. |
| medical.treatment_station | building.def.medical.small_center | room.treatment | fixture.module_anchor.medical.treatment_station.primary | One concurrent treatment-job position; access, staff and supplies remain independently validated. |
| workshop.workbench | building.def.industrial.main_workshop; building.def.industrial.garage_vehicle_repair | room.workshop.bay or a dedicated service-bay anchor | fixture.module_anchor.workshop.workbench.primary | Tool/work-order access and output clearance must validate; one concurrent work-order position only. |
| food.processing_station | building.def.outskirts.small_farmstead; conditional building.def.residential.community_shelter | room.kitchen or an authored communal food-processing surface | fixture.module_anchor.food.processing.primary | Supported recipe and safe-water prerequisites must resolve; no extra food/water stock is created. |
| agriculture.garden_plot | building.def.outskirts.small_farmstead | Authored exterior yard/soil plot | fixture.garden_plot.primary; optional fixture.garden_plot.secondary | Existing §10.8 keys control; no more than two plot-equivalents in the compact farmstead. |
| husbandry.poultry_pen | building.def.outskirts.small_farmstead | Contained, sheltered exterior yard | fixture.husbandry.poultry_pen_anchor | Existing §10.8 candidate key controls; one poultry group only; not compatible with goats. |
| defense.barrier_segment | Any existing archetype/site with a specifically authored perimeter edge | Exterior perimeter segment | fixture.module_anchor.defense.barrier_segment.<stable_local_key> | Each segment key is authored, unique and non-index-derived; preserve at least one required access/egress path. |
| defense.reinforced_gate | Any existing archetype/site with a compatible authored portal | Existing portal only | Reuse the exact existing portal local key; no new module-owned portal key | Gate modifies that portal's access state; it cannot create/duplicate an entrance or override access authority. |
| defense.observation_point | building.def.security.small_watch_post | Authored elevated/safe observation position | fixture.observation.primary | Existing §10.6 key controls; sightline and safe access/egress must be validated; no guard/patrol is created. |

**Key lifecycle and compatibility**
- Every key is unique within its exact building definition/version and resolves through the placed building instance. The same textual local key in a different building definition is a different reference.
- A key cannot be inferred from room display name, scene-node name, coordinate, transform, array position or placement order.
- Removing or relocating a module preserves its module_instance_id; moving to a different host requires a new validated host reference and an explicit relocation transaction.
- A changed anchor meaning or incompatible geometry requires a building definition version change or a new local key; never silently repurpose a key used by a supported save.
- Candidate hosts remain unavailable until their level brief includes the key, footprint, collision, navigation, structural support, access/egress and owner capability validation. A missing anchor fails placement before material reservation.
- The farmstead garden, goat and poultry keys in §10.8 remain authoritative for those features; this section does not rename or duplicate them.

All mappings remain Proposed. The register closes the semantic host/key crosswalk, not actual blockout geometry, placement testing or Product Owner approval.

### 18.10 Proposed per-archetype blockout and capacity profiles — PROPOSED

This table supplies a first bounded data profile for all 18 roster definitions. Dimensions are nominal exterior blockout envelopes in metres, not final collision meshes or exact room geometry. Room counts are semantic room instances/areas within the existing 23-room grammar; repeated room modules do not create new room archetypes. A profile may be reduced during blockout, but it may not be expanded beyond its stated cap without a documented review. All profiles remain Proposed.

**Room-count and portal-count interpretation gate (Proposed):** The ranges below are planning envelopes, not a claim that raw graph-node or total-edge counts are directly comparable. Before a profile is used as a blockout acceptance limit, its level brief must provide a per-archetype count crosswalk that marks each graph node as (a) counted functional room/area, (b) access/circulation space, or (c) exterior/site endpoint; records optional-node inclusion scenarios; and states whether repeated-unit counts are per unit or building-total. Exterior/site endpoints are not interior rooms. Likewise, the portal envelope is the permitted count of distinct exterior-to-interior access openings, not the total number of internal room-to-room graph edges. The v1 graphs currently establish semantic connections, not a complete authored set of exterior doors; one exterior edge in a template is not proof that the profile's upper portal allowance is present. Do not silently change a room/portal range or graph node to force numerical parity; record and resolve any mapping conflict at level-brief review.

| Definition ID | Tier / area | Nominal footprint | Maximum floors | Interior grammar / room-count envelope | Portal envelope | Capacity and service boundary | Production tier |
|---|---|---:|---:|---|---:|---|---|
| building.def.residential.starting_home | A / Residential | 10 × 8 m | 1 | 4–5 rooms: entry, living, kitchen, bedroom, optional storage/service | 1–2 | No guaranteed resident, stock or extra sleeping slot; MVP start anchor only where separately approved | Hero interior, compact |
| building.def.residential.community_shelter | A / Residential or Central/Commercial | 16 × 12 m | 1 | 5–7 rooms: entry, shared living, kitchen, 2 sleeping rooms, storage, optional treatment/service room | 2–3 | No automatic community membership, staff or supplies; sleeping slots only from authored room/slot records or approved module | Hero interior, compact |
| building.def.medical.small_center | A / Central/Commercial | 18 × 12 m | 1 | 5–7 rooms: reception, consultation, 1–2 treatment rooms, medical storage, staff/service room | 2 | Treatment capacity only from authored valid treatment position/module; no guaranteed doctor, medicine or special infection treatment | Hero interior, high readability |
| building.def.commercial.general_grocery | A / Central/Commercial | 14 × 10 m | 1 | 3–5 rooms/areas: sales floor, counter/service, stockroom, optional office/cold-storage area | 2 | Stock quantity and quality are Economy-owned and finite; no guaranteed food or water | Hero interior, compact |
| building.def.industrial.main_workshop | A / Industrial/Services | 20 × 14 m | 1 | 4–6 rooms/areas: workshop bay, tool storage, material storage, office, service access, optional utility room | 2–3 | Work capacity only from authored station/tool/labor availability; no guaranteed tools, parts or workers | Hero interior, high readability |
| building.def.industrial.warehouse_storage | A / Industrial/Services | 24 × 16 m | 1 | 3–5 zones: loading bay, main storage, secondary storage, office/control, service access | 2–3 | Capacity and stock are explicit Economy/Storage records; no guaranteed cargo or duplicate shipment stock | Hero interior, large but bounded |
| building.def.industrial.municipal_utility | A / Industrial/Services | 14 × 10 m | 1 | 3–4 rooms: control room, utility/service room, storage, optional staff/entry room | 2 | One limited utility function only; no city-scale power/water network or guaranteed operating service | Hero interior, restricted |
| building.def.outskirts.small_farmstead | A / Outskirts | 14 × 10 m building + 12 × 10 m bounded yard | 1 | 4–6 rooms: entry, living, kitchen, bedroom, storage, optional laundry/utility; yard anchors in §10.8 | 2 | Up to two garden plots, one poultry group and one optional goat group only when their exact anchors/inputs exist; no self-sufficient settlement | Hero interior + compact exterior |
| building.def.residential.detached_row_houses | B / Residential | 10 × 8 m per detached unit; 8 × 8 m per row unit | 1–2 | 3–5 rooms per unit using residential grammar; row variants share walls and access rules | 1–2 per unit | No guaranteed occupant, loot or sleeping assignment; modular room/prop variants only | Modular interior |
| building.def.residential.small_apartment_block | B / Residential | 18 × 12 m | 2 | Shared entry/stair plus 4–8 compact units; 2–4 rooms per unit; no high-rise extension | 2–3 | No assumed occupancy count, bed capacity or communal service; each unit/slot is authored and separately assigned | Modular repeated interior |
| building.def.commercial.local_pharmacy | B / Central/Commercial | 10 × 8 m | 1 | 3–4 rooms/areas: sales/counter, restricted medical storage, back room, optional office | 2 | Medicine stock is finite and Economy-owned; no guaranteed general or special medicine | Modular interior |
| building.def.commercial.hardware_general_goods | B / Central/Commercial | 12 × 8 m | 1 | 3–4 rooms/areas: sales floor, counter, stockroom, optional service access | 2 | Tools/materials only where stock and provenance records exist; no guaranteed rare components | Modular interior |
| building.def.commercial.small_service_office | B / Central/Commercial | 12 × 10 m | 1–2 | 3–5 rooms: reception, 1–3 work/records rooms, storage/service | 1–2 | No assumed public authority, records truth or staffed service; information has provenance | Modular interior |
| building.def.industrial.garage_vehicle_repair | B / Industrial/Services | 16 × 10 m | 1 | 3–4 areas: service bay, tool/parts storage, small office, optional yard | 2–3 | Vehicle repair only with compatible tools, parts, labor and valid work order; no guaranteed working vehicle | Modular interior |
| building.def.outskirts.agricultural_shed | B / Outskirts | 10 × 8 m | 1 | 2–3 areas: tool/storage bay, covered work area, optional small office | 1–2 | Seed/feed/tools are finite site stock; no barn complex, animal group or production capacity implied | Modular/small interior |
| building.def.outskirts.roadside_service_stop | B / Outskirts | 12 × 8 m | 1 | 2–3 areas: public room, service/storage room, optional small bay | 2 | No guaranteed fuel, vehicle repair, food, staff or functioning service | Modular/small interior |
| building.def.security.small_watch_post | C / Any of four areas, optional | 6 × 6 m | 1 | 1–2 compact rooms/areas: sheltered post and optional service/store | 1–2 | No security faction, guard roster, patrol or guaranteed equipment; observation only at authored safe sightline | Exterior/limited access |
| building.def.industrial.large_shell | C / Industrial/Services | 24 × 18 m | 1 | Exterior shell and at most one explicitly authored limited-access area; no full factory floor plan | 1–2, may be blocked | No production line, stock, factory service or interior content implied | Exterior shell only |

**Candidate node-count crosswalk for the seven flagged profiles (Proposed; requires level-brief confirmation)**

The classifications below are a consistent counting proposal, not a change to the graph or a declaration that the spaces have been laid out. “Counted” means a functional room/area included in the §18.10 room envelope; “circulation” means access/vertical movement excluded from that envelope; “conditional” means counted only when the optional node is instantiated and authored as usable.

| Building | Counted functional nodes | Excluded circulation / shell nodes | Optional count effect | Candidate count vs. profile |
|---|---|---|---|---|
| Municipal utility | control, utility/service, storage | entry | staff adds 1 | 3–4; matches 3–4 if entry is circulation |
| Detached/row unit | living, kitchen, bedroom, storage | entry, stair | storage adds 1; stair does not add a room | 3–4 in current graph; within 3–5, with one profile slot not represented |
| Apartment block (per unit) | living, kitchen, bedroom, storage | per-unit entry; shared lobby, corridor and stair are building-core circulation | storage adds 1; shared core counted separately from per-unit envelope | 3–4 per authored unit; within 2–4 upper range, but current graph does not realize the 2-room lower variant |
| Agricultural shed | bay and storage are candidates; the `work` node's service-passage archetype/functional role is unresolved | entry is circulation; `work` is not excluded until its role is resolved | office adds 1 | UNRESOLVED: profile names a covered work area; do not assert 2–3 until node semantics are reconciled |
| Roadside service stop | public room; service/storage mapping unresolved between `service` and `stock` | entry is circulation; `service` is not excluded until its functional role is resolved | loading bay adds 1 | UNRESOLVED: profile describes one service/storage area but graph separates service and stock |
| Small watch post | post/control; shelter may be combined with it or a separate functional area | entry threshold only if the authored variant uses it as circulation | store adds 1 | 1–2 by authored combined/separate variant; confirm in blockout brief |
| Large shell | none by default | shell envelope is non-traversable exterior/shell scope until a level brief explicitly authors a traversable interior; service passage is conditional | service area adds at most 1 when explicitly authored and accessible | 0–1 interior rooms; consistent with “shell + at most one limited-access area” only if shell is not counted as an interior room |

**Two additional content-coverage gaps (not room-count conflicts)**
- Community shelter: the profile includes an optional treatment/service room, but the current graph has no optional treatment or service node. Add one only through a separately reviewed graph/source revision; do not reinterpret the mandatory shared living/lobby nodes as treatment space.
- General grocery: the profile names optional office/cold-storage, while the graph only contains an optional back-office node. The office node does not prove cold-storage capability. A cold-storage function requires an explicit room/module/anchor and Economy-owned storage/temperature rules before it can be claimed.

**Crosswalk safeguards**
- A circulation node remains a real traversable space; exclusion applies only to the §18.10 functional room-count metric, not to geometry, collision, navigation, egress or production workload.
- For repeated units, report both per-unit functional count and building-total instantiated count; do not multiply by an assumed unit count.
- A shell/yard/exterior endpoint is not an interior room merely because the export currently serializes a node. Its placement scope and traversability must be explicit in the level brief.
- These classifications are proposed defaults. If a later authored brief gives a space a distinct functional role (for example, a staffed reception or a separately usable shelter room), the count crosswalk must be updated with that evidence.

**Shared definition fields for every row**
- stable building definition ID/version and exact four-area placement family;
- nominal footprint, floor cap, room/portal graph revision and local-key namespace;
- authored access/entry/egress and collision/navigation acceptance;
- capacity profile with explicit zero/none where the archetype provides no service;
- resource/service anchors and their owner domains, with no guaranteed stock/actors;
- structural/damage/destruction policy and save-state owner;
- exterior/interior visual kit, material/lighting/audio profile and LOD/performance tier;
- camera occlusion/readability, accessibility and interaction anchor requirements;
- level-brief status, required dependencies, QA cases and known limitations.

**Capacity rule:** this table does not grant population, sleeping slots, treatment jobs, workshop jobs, vehicle bays, food/water, inventory stock or community ownership. Each such capability must be authored as an explicit slot/anchor/module/service record and committed by its owning domain. Missing capacity means zero available capacity, not an inferred default.

**Blockout gate:** before a building archetype can be called content-complete, its brief must replace nominal envelopes with exact exterior dimensions, room/portal graph and stable local keys; validate collision, navigation, sightlines, camera occlusion, access/egress, actor traversal, module-host compatibility, resource/service anchors and target-hardware performance. These proposed profiles are a bounded data baseline, not proof of completed geometry or a production asset.

### 18.11 Proposed semantic room/portal graph templates for all 18 archetypes — PROPOSED

This section defines a stable semantic topology baseline for each of the eighteen building definitions. It uses only the existing 23 room archetypes in §7 and does not add a room type, building type, floor, service or capacity. It is a graph contract for level-design blockout, not final geometry: dimensions, exact transforms, wall openings, collision meshes, navigation and placed instances remain to be authored and tested.

**Graph notation and identity**
- Each row declares one graph definition ID at version 1. Each room token is a stable local room key qualified by the exact building definition/version and placed building instance; the room archetype after the colon must resolve to one of the existing §7 room definitions.
- Each portal token is a stable local portal key connecting the two named room keys. An edge is traversable only if the placed portal exists, its access state allows passage, and collision/navigation/egress validation succeeds.
- The exterior entry/exit is represented as an explicit exterior endpoint, not an extra room archetype. A blocked/locked portal remains in the graph with its access state; it is not deleted or silently rerouted.
- Optional rooms and repeated units are instantiated only when the level brief authors their local keys. An optional node does not imply stock, occupants, loot, service or capacity.
- A graph revision change that changes node/edge meaning requires a definition-version change or a new graph revision. Runtime node names, scene paths, array indices and generated coordinates are not persistent identities.

| Building definition ID | Proposed graph ID / v1 | Required room nodes (stable local key : existing room archetype) | Required portal edges (stable local portal key : endpoint → endpoint) | Graph-specific constraint |
|---|---|---|---|---|
| building.def.residential.starting_home | building.graph.residential.starting_home.v1 | entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage (optional) | entry.main: exterior → entry; entry.living: entry → living; living.kitchen: living → kitchen; living.bedroom: living → bedroom; bedroom.storage: bedroom → storage (optional node/edge) | Single-floor compact graph; storage is optional; no additional sleeping slot without an authored slot record. |
| building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 | entry: room.entry.vestibule; shared: room.lobby.shared; living: room.living; kitchen: room.kitchen; sleep.a: room.bedroom; sleep.b: room.bedroom; storage: room.storage | entry.main: exterior → entry; entry.shared: entry → shared; shared.living: shared → living; shared.kitchen: shared → kitchen; shared.sleep.a: shared → sleep.a; shared.sleep.b: shared → sleep.b; shared.storage: shared → storage | Two bedroom nodes are not automatically two assigned residents or module sleeping slots; preserve a clear shared egress route. |
| building.def.medical.small_center | building.graph.medical.small_center.v1 | entry: room.entry.vestibule; reception: room.reception; consult: room.consultation; treatment.a: room.treatment; treatment.b: room.treatment (optional); med.store: room.medical.storage; service: room.service.passage | entry.main: exterior → entry; entry.reception: entry → reception; reception.consult: reception → consult; reception.treatment.a: reception → treatment.a; treatment.a.treatment.b: treatment.a → treatment.b (optional); reception.med.store: reception → med.store (restricted); reception.service: reception → service | Medical storage access is restricted; treatment nodes grant no staff, medicine or treatment eligibility. |
| building.def.commercial.general_grocery | building.graph.commercial.general_grocery.v1 | entry: room.entry.vestibule; sales: room.sales.floor; counter: room.counter.service; stock: room.stockroom; office: room.back.office (optional) | entry.main: exterior → entry; entry.sales: entry → sales; sales.counter: sales → counter; counter.stock: counter → stock (staff/restricted); stock.office: stock → office (optional/restricted) | Stockroom and office are not public circulation; stock quantity is finite and Economy-owned. |
| building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 | entry: room.entry.vestibule; bay: room.workshop.bay; tools: room.storage; materials: room.stockroom; office: room.back.office; service: room.service.passage | entry.main: exterior → entry; entry.bay: entry → bay; bay.tools: bay → tools; bay.materials: bay → materials; entry.office: entry → office; bay.service: bay → service | Output clearance and tool/material access must be validated; no tools, workers or production capacity are guaranteed. |
| building.def.industrial.warehouse_storage | building.graph.industrial.warehouse_storage.v1 | loading: room.loading.bay; main: room.storage; secondary: room.stockroom; office: room.back.office; service: room.service.passage | loading.main: exterior → loading; loading.storage: loading → main; main.secondary: main → secondary; main.office: main → office (restricted); loading.service: loading → service | Main/secondary storage zones share no implied inventory; each storage ledger/capacity is authored by Economy/Storage. |
| building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 | entry: room.entry.vestibule; control: room.control.room; utility: room.service.passage; storage: room.storage; staff: room.back.office (optional) | entry.main: exterior → entry; entry.control: entry → control; control.utility: control → utility (restricted); utility.storage: utility → storage; control.staff: control → staff (optional/restricted) | One limited utility function only; graph does not imply city-scale network or active service. |
| building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 | entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage; utility: room.laundry.utility (optional); yard: exterior yard endpoint | entry.main: exterior → entry; entry.living: entry → living; living.kitchen: living → kitchen; living.bedroom: living → bedroom; entry.storage: entry → storage; kitchen.yard: kitchen → yard; storage.yard: storage → yard | Yard is an authored exterior site endpoint governed by §10.8; plots, goat and poultry anchors remain separately keyed and capped. |
| building.def.residential.detached_row_houses | building.graph.residential.detached_row_houses.v1 | Per unit: entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage (optional); stair: room.stair.core (optional; upper-floor variant only) | Per unit: entry.main: exterior → entry; entry.living: entry → living; living.kitchen: living → kitchen; living.bedroom: living → bedroom; living.storage: living → storage (optional); entry.stair: entry → stair (optional; upper-floor variant) | Instantiate each unit graph in a unique unit-local namespace; shared party walls do not create cross-unit portals. |
| building.def.residential.small_apartment_block | building.graph.residential.small_apartment_block.v1 | Shared: lobby: room.lobby.shared; corridor: room.corridor.short; stair: room.stair.core; per authored unit: entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage (optional) | exterior.main: exterior → lobby; lobby.corridor: lobby → corridor; corridor.stair: corridor → stair; per unit: corridor.unit.entry: corridor → unit.entry; unit.entry.living: unit.entry → unit.living; unit.living.kitchen: unit.living → unit.kitchen; unit.living.bedroom: unit.living → unit.bedroom; unit.entry.storage: unit.entry → unit.storage (optional) | Unit count is authored and bounded by §18.10; no implied occupancy or cross-unit access; two floors maximum. |
| building.def.commercial.local_pharmacy | building.graph.commercial.local_pharmacy.v1 | entry: room.entry.vestibule; sales: room.sales.floor; counter: room.counter.service; med.store: room.medical.storage; back: room.back.office (optional) | entry.main: exterior → entry; entry.sales: entry → sales; sales.counter: sales → counter; counter.med.store: counter → med.store (restricted); med.store.back: med.store → back (optional/restricted) | Medical storage is restricted and stock remains finite; no guaranteed special medicine. |
| building.def.commercial.hardware_general_goods | building.graph.commercial.hardware_general_goods.v1 | entry: room.entry.vestibule; sales: room.sales.floor; counter: room.counter.service; stock: room.stockroom; service: room.service.passage (optional) | entry.main: exterior → entry; entry.sales: entry → sales; sales.counter: sales → counter; counter.stock: counter → stock (restricted); stock.service: stock → service (optional) | No guaranteed rare component; back-of-house access is controlled by Building/Access. |
| building.def.commercial.small_service_office | building.graph.commercial.small_service_office.v1 | entry: room.entry.vestibule; reception: room.reception; office.a: room.back.office; records: room.storage; office.b: room.back.office (optional); corridor: room.corridor.short (optional) | entry.main: exterior → entry; entry.reception: entry → reception; reception.office.a: reception → office.a; office.a.records: office.a → records (restricted); office.a.corridor: office.a → corridor (optional); corridor.office.b: corridor → office.b (optional/restricted) | Records have provenance and access controls; office count remains within §18.10. |
| building.def.industrial.garage_vehicle_repair | building.graph.industrial.garage_vehicle_repair.v1 | entry: room.entry.vestibule; bay: room.workshop.bay; tools: room.storage; parts: room.stockroom; office: room.back.office (optional); yard: exterior service endpoint | entry.main: exterior → entry; entry.bay: entry → bay; bay.tools: bay → tools; bay.parts: bay → parts; entry.office: entry → office (optional); bay.yard: bay → yard | Vehicle approach and bay clearance must be validated; no guaranteed vehicle, tools, parts or repair service. |
| building.def.outskirts.agricultural_shed | building.graph.outskirts.agricultural_shed.v1 | entry: room.entry.vestibule; bay: room.loading.bay; storage: room.storage; work: room.service.passage; office: room.back.office (optional) | entry.main: exterior → entry; entry.bay: entry → bay; bay.storage: bay → storage; bay.work: bay → work; work.office: work → office (optional/restricted) | Small agricultural shed only; no barn complex or animal group implied. |
| building.def.outskirts.roadside_service_stop | building.graph.outskirts.roadside_service_stop.v1 | entry: room.entry.vestibule; public: room.living; service: room.service.passage; stock: room.storage; bay: room.loading.bay (optional) | entry.main: exterior → entry; entry.public: entry → public; public.service: public → service; service.stock: service → stock (restricted); service.bay: service → bay (optional) | No guaranteed fuel, food, repair capability, staff or operating service. |
| building.def.security.small_watch_post | building.graph.security.small_watch_post.v1 | shelter: room.entry.vestibule; post: room.control.room; store: room.storage (optional) | exterior.access: exterior → shelter; shelter.post: shelter → post; post.store: post → store (optional/restricted) | One-floor compact graph; observation anchor in §10.6 requires safe sightline and access/egress; no guard/patrol implied. |
| building.def.industrial.large_shell | building.graph.industrial.large_shell.v1 | shell: room.loading.bay or exterior-only shell; service: room.service.passage (optional limited-access) | exterior.main: exterior → shell; shell.service: shell → service (optional/blocked) | Exterior shell may have no traversable interior; at most one explicitly authored limited-access area, with no implied factory production line. |

**Portal and room graph validation**
- Every declared node and edge must be instantiated in the exact building definition/version before it can be referenced by a module, quest, actor spawn, resource placement or save record.
- Each graph must pass connected-component review for intended public circulation and explicit restricted dead ends; every occupied/treatment/work room must have a valid egress path under the authored access state.
- A portal is an opening/connection identity, not a promise that a door is installed. Door/lock/barricade state is owned by Building/Access; a reinforced gate may only modify an existing portal.
- Repeated room nodes (bedrooms, treatment rooms, apartment units) require distinct stable local keys and explicit instance counts. A repeated archetype label is not an identity.
- **Floor assignment is a placement-time requirement, not implied by the graph template or the §18.10 floor cap.** For every authored multi-floor building instance, its level brief must define stable floor IDs and the §6.2 floor data, assign every instantiated room node to its floor, and record each vertical transition with the exact lower/upper floor IDs, stair/ramp/lift identity, landing/portal keys, walkable elevations and navigation connection. A stair room node by itself is not proof of an inter-floor traversal route. Shared apartment circulation and per-unit room namespaces must be mapped without inferring unit count or floor assignment.
- The v1 semantic JSON currently carries no floor-membership or vertical-transition records. Therefore detached/row-house and apartment templates remain floor-agnostic; a 1–2 or 2-floor profile is only a cap. No multi-floor layout may pass blockout acceptance until the placement/level-brief evidence supplies the mapping above. Single-floor variants remain valid without inventing an upper floor.
- Module anchors in §18.9 must resolve to a declared room/site node or existing portal endpoint in the same building graph. If no compatible node exists, the module is not placeable; do not add an unregistered room to make the module fit.
- The graph templates are Proposed. The level brief/blockout must replace every abstract node/edge with exact local geometry, portal dimensions, collision/navigation data, sightlines, camera occlusion and access/egress tests. No room/portal graph is considered production-complete until those artifacts exist.

### 18.12 Construction-module anchor-to-room-graph binding — PROPOSED

This binding makes the §18.9 candidate host registry resolvable against the §18.11 graph templates. It does not claim that any anchor has been placed in a production blockout. A module is eligible only when its exact building definition/version, placed instance, graph revision, room/portal local key, fixture anchor and clearance have all been authored and validated.

| Module | Exact candidate host definition | Required graph ID / room or portal local key | Fixture/anchor binding | Eligibility note |
|---|---|---|---|---|
| construction.module.def.shelter.sleeping_area | building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 / sleep.a OR sleep.b | fixture.module_anchor.sleeping_area.primary | One module binds to one selected bedroom node and authors exactly two distinct sleeping-slot IDs; never bind the same module to both rooms. |
| construction.module.def.shelter.sleeping_area | building.def.residential.small_apartment_block | building.graph.residential.small_apartment_block.v1 / unit.<stable_unit_key>.bedroom | fixture.module_anchor.sleeping_area.primary qualified by the unit local namespace | Conditional candidate only; the exact unit and bedroom node must exist in the placed graph; apartment-unit capacity and module slots are separately authored. |
| construction.module.def.storage.shelving | building.def.industrial.warehouse_storage | building.graph.industrial.warehouse_storage.v1 / main OR secondary | fixture.module_anchor.storage.shelving.primary | One shelving instance per unique anchor; Economy authors capacity/category limits and access. |
| construction.module.def.storage.shelving | building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 / tools OR materials | fixture.module_anchor.storage.shelving.primary | Storage capability is limited to the selected authored room; do not duplicate the stock ledger. |
| construction.module.def.storage.shelving | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / storage | fixture.module_anchor.storage.shelving.primary | Compact farmstead storage only; no extra warehouse capacity implied. |
| construction.module.def.utility.water_storage | building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 / utility | fixture.module_anchor.utility.water_storage.primary | Requires source/delivery route, containment and structural support; module adds empty capacity only. |
| construction.module.def.utility.water_storage | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / yard OR storage | fixture.module_anchor.utility.water_storage.primary | Yard placement requires a contained exterior footprint; indoor storage requires authored load-bearing clearance. |
| construction.module.def.utility.water_storage | building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 / storage | fixture.module_anchor.utility.water_storage.primary | Conditional only; storage room must be separately approved for water containment/load and access. |
| construction.module.def.utility.water_treatment | building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 / utility | fixture.module_anchor.utility.water_treatment.primary | Requires untreated-water source and separate food/water processing work surface; utility room alone is not the processing surface. |
| construction.module.def.utility.water_treatment | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / kitchen | fixture.module_anchor.utility.water_treatment.primary | Conditional only; kitchen requires explicit processing surface, untreated-water source, safe heat and output clearance. |
| construction.module.def.medical.treatment_station | building.def.medical.small_center | building.graph.medical.small_center.v1 / treatment.a OR treatment.b | fixture.module_anchor.medical.treatment_station.primary | One module instance occupies one treatment node and creates one concurrent job position only. |
| construction.module.def.workshop.workbench | building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 / bay | fixture.module_anchor.workshop.workbench.primary | Requires tool access and output clearance inside the bay. |
| construction.module.def.workshop.workbench | building.def.industrial.garage_vehicle_repair | building.graph.industrial.garage_vehicle_repair.v1 / bay | fixture.module_anchor.workshop.workbench.primary | Conditional until the garage brief/blockout exists; preserve vehicle approach and service-bay clearance. |
| construction.module.def.food.processing_station | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / kitchen | fixture.module_anchor.food.processing.primary | Requires safe-water, fuel, supported recipe and destination capacity; does not imply stock. |
| construction.module.def.food.processing_station | building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 / kitchen | fixture.module_anchor.food.processing.primary | Conditional communal surface; must not obstruct the shared circulation/egress graph. |
| construction.module.def.agriculture.garden_plot | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / exterior yard endpoint | fixture.garden_plot.primary OR fixture.garden_plot.secondary | Existing §10.8 keys remain authoritative; maximum two plot-equivalents for this host. |
| construction.module.def.husbandry.poultry_pen | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / exterior yard endpoint | fixture.husbandry.poultry_pen_anchor | Existing §10.8 key remains authoritative; one poultry group; containment and safe separation from goat enclosure required. |
| construction.module.def.defense.barrier_segment | Any of the 18 active archetypes only where a level brief authors a perimeter boundary | Exact authored exterior perimeter segment key; no interior room key is inferred | fixture.module_anchor.defense.barrier_segment.<stable_local_key> | No default host or free perimeter placement. Structural support and required access/egress must pass. |
| construction.module.def.defense.reinforced_gate | Any active archetype/site with a compatible authored portal | Reuse the exact existing portal local key in that building's §18.11 graph instance | No module-owned portal anchor; module references the existing portal identity | Gate cannot create, duplicate, rename or move the portal. |
| construction.module.def.defense.observation_point | building.def.security.small_watch_post | building.graph.security.small_watch_post.v1 / post | fixture.observation.primary | Requires authored sightline, stable access and safe egress; no observer, guard or patrol is created. |

**Resolver binding requirements**
- The host tuple consists of building_definition_id, building_definition_version, building_instance_id, graph_id, graph_version, room_or_portal_local_key, fixture_anchor_key, module_definition_id and module_definition_version. Exterior-site modules use the authored site/perimeter endpoint identity instead of a room node.
- For conditional candidates, the module definition's compatible-host set is not enough: the level brief must mark the specific graph node/portal as module-compatible and provide the exact anchor footprint, collision, structural support, clearance and capacity.
- A room graph edge is not a fixture anchor. A portal-bound gate references an existing portal; a room-bound module references a fixture anchor within one room node; an exterior module references an authored site/perimeter endpoint.
- If a graph node or portal is optional and absent from the placed instance, its dependent module is unavailable. The resolver must fail closed before material reservation.
- All bindings remain Proposed. The table resolves semantic IDs and owner boundaries only; no placed anchor, exact transform, footprint mesh, collision/navigation result or runtime placement permission is claimed.



### 18.13 Placed-anchor geometry and instance evidence contract — PROPOSED

Sections 18.9–18.12 establish semantic host, local-key, graph and module-binding identity. This section defines the minimum authored data required before those semantic bindings can become placed, implementation-ready anchors. It deliberately does **not** invent coordinates, transforms, collision dimensions, capacity counts or geometry that are not present in an approved level blockout.

**Identity and coordinate-frame rules**
- A semantic `fixture_anchor_key` is a definition-level local key. A placed anchor is a distinct world-scoped instance bound to the exact `building_definition_id`, `building_definition_version`, `building_instance_id`, `graph_id`, `graph_version`, `room_or_portal_local_key`, and anchor key. The same text key in another building instance is not the same placed anchor.
- Every level brief must declare a stable `coordinate_frame_id`, its origin semantics, axis mapping, handedness, unit, rotation representation/order and parent-frame reference. The frame convention must be explicit and consistent within the building instance; it must not be inferred from the engine, scene hierarchy, asset pivot or world orientation.
- Geometry dimensions use metres, consistent with §18.10. Exact local position, rotation, footprint vertices/dimensions, vertical envelope and clearance envelope are authored from the approved blockout. Nominal §18.10 envelopes are upper-bound planning references, not substitutes for these values.
- Stable identity must never be derived from coordinates, transforms, array order, scene-node names, generated indices or placement order. A geometry-only move may retain identity only when semantic meaning and compatibility are unchanged; changing anchor meaning, room/portal association or compatibility requires a new local key or definition revision and an explicit compatibility disposition.
- A reinforced gate references an existing portal identity and access-state owner; it has no independent portal transform or module-owned portal key. Exterior modules reference an authored site/perimeter endpoint. Neither may synthesize a new graph edge.

**Minimum placed-anchor record**
Each placed fixture/site anchor record must contain the following fields, with unresolved values represented explicitly rather than guessed:

| Field | Required content | Owner / authority |
|---|---|---|
| `anchor_instance_id` | Stable world-scoped placed-anchor identity; never coordinate-derived | World/Building |
| `building_definition_id`, `building_definition_version`, `building_instance_id` | Exact host definition and placed instance | World/Building |
| `graph_id`, `graph_version`, `room_or_portal_local_key` | Exact §18.11 graph revision and existing local node/portal/site endpoint | World/Building |
| `fixture_anchor_key`, `anchor_kind` | Exact §18.9/§18.12 semantic key and room-fixture, portal-reference, exterior-site or perimeter kind | World/Building |
| `coordinate_frame_id`, `origin_semantics`, `axis_mapping`, `handedness`, `unit` | Declared building-local frame; unit is metres | Level Design / World |
| `local_transform.position_m`, `local_transform.rotation` | Authored local position and orientation; scale is explicit when not identity | Level Design |
| `footprint.shape`, `footprint.geometry`, `vertical_envelope_m` | Authored footprint shape/vertices or dimensions and occupied vertical envelope | Level Design / Technical Art |
| `clearance_envelope` | Required service, interaction, maintenance and actor clearance around the full footprint | Level Design |
| `support_surface_ref`, `structural_load_limit` | Exact supporting surface and verified load limit where relevant; otherwise reasoned N/A | World/Building / Level Design |
| `collision_profile_ref`, `navigation_profile_ref` | Resolved collision and traversability profiles, including no-blocking/clearance behavior | Physics / Navigation |
| `access_egress_test_ref`, `sightline_camera_review_ref` | Evidence for access, safe egress, actor traversal, sightline and camera readability | Level Design / QA |
| `compatible_module_definition_ids` | Explicit allowlist; empty means no module can be installed | Construction / Building |
| `capacity_instance_refs` | References to separately authored capacity/slot records; never a bare inferred number | Owning service domain |
| `evidence_refs`, `status`, `unknown_owner`, `acceptance_case_ids` | Source blockout/asset revision, validation state, owner for every UNKNOWN and required QA cases | Level Design / QA |

**State vocabulary**
- `EVIDENCE_NOT_LINKED`: the GDD registry has no inspectable blockout/placed-instance artifact reference. This does not assert that no external work exists.
- `AUTHORED_UNVALIDATED`: a versioned artifact and exact values exist, but one or more required geometry or traversal checks have not passed.
- `VALIDATED_BLOCKOUT`: all required geometry, collision, navigation, support, access/egress and camera checks pass for the cited artifact revision.
- `BLOCKED`: a named acceptance check fails; the stable rejection reason and responsible owner are recorded.
- `NOT_APPLICABLE`: a field is genuinely inapplicable and includes a reason; it must not be used to conceal missing evidence.

`UNKNOWN` is a field value, not a passing state. Every UNKNOWN must name its owner, the evidence required to resolve it and the acceptance case that will verify it. Zero, empty string, identity transform and nominal §18.10 dimensions must not be used as silent stand-ins for unknown geometry.

**Per-archetype evidence ledger**

The following ledger binds every active building definition to its graph template and records the current GDD evidence state. `EVIDENCE_NOT_LINKED` means no verifiable placed-geometry/anchor evidence reference is registered in this catalog as of this revision; semantic graph and module-key definitions in §§18.9–18.12 remain Proposed.

| Building definition ID | Graph ID / version | Placed graph instance | Exact transforms / anchor footprints | Capacity instances | Geometry and traversal evidence |
|---|---|---|---|---|---|
| building.def.residential.starting_home | building.graph.residential.starting_home.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.medical.small_center | building.graph.medical.small_center.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.general_grocery | building.graph.commercial.general_grocery.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.warehouse_storage | building.graph.industrial.warehouse_storage.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.residential.detached_row_houses | building.graph.residential.detached_row_houses.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.residential.small_apartment_block | building.graph.residential.small_apartment_block.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.local_pharmacy | building.graph.commercial.local_pharmacy.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.hardware_general_goods | building.graph.commercial.hardware_general_goods.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.small_service_office | building.graph.commercial.small_service_office.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.garage_vehicle_repair | building.graph.industrial.garage_vehicle_repair.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.outskirts.agricultural_shed | building.graph.outskirts.agricultural_shed.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.outskirts.roadside_service_stop | building.graph.outskirts.roadside_service_stop.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.security.small_watch_post | building.graph.security.small_watch_post.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.large_shell | building.graph.industrial.large_shell.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |

**Capacity and module-instance separation**
- A module anchor grants eligibility only. A placed module requires a separate stable `module_instance_id`, exact definition/version, validated anchor reference, accepted construction transaction and owner-domain operational state.
- Sleeping slots, treatment positions, work-order positions, storage limits, vehicle bays, crop plots, animal enclosures and utility throughput are separate capacity instances with stable IDs, units, limits, access rules and owner references. The number of rooms, anchors or modules does not itself create capacity.
- A capacity record must identify its owning domain and the exact physical anchor/module instance that hosts it. Duplicate capacity references, duplicate stock ledgers and inferred slots are rejected. Absence of a valid capacity record means zero available capacity.
- Building/World owns building identity, graph placement, authored anchors and structural support; Construction owns placed-module lifecycle and installation state; each service domain owns its operational capacity and output; QA owns acceptance evidence. The ownership matrix remains controlling if a conflict is found.

**Acceptance gate for each archetype**
1. The placed building instance resolves to one active definition/version and one graph revision.
2. Every required room and portal key is instantiated exactly once; optional/repeated nodes have explicit instance keys and counts.
3. Every module-compatible anchor resolves to a unique local key, exact transform, footprint and clearance in the declared coordinate frame.
4. Collision, navigation, structural support, actor traversal, portal access, camera/sightline and safe egress checks pass; no anchor blocks a required route.
5. Every non-zero capacity is backed by an owner-scoped capacity instance; all absent/unsupported capacities resolve to zero.
6. The artifact revision, evidence links, test IDs, unresolved UNKNOWNs and owner dispositions are recorded. A changed blockout revision invalidates prior evidence until rechecked.

**Current disposition:** this section closes the missing *authoring and evidence contract* for placed anchors; it does not close the production geometry/evidence gap. All eighteen rows remain `EVIDENCE_NOT_LINKED` until actual artifact references and acceptance results are added. No coordinates, module placements, capacity quantities, new building types, new modules or MVP features are introduced. All proposed fields remain subject to domain-owner and Product Owner review.

**End of document.**


### 18.14 Proposed machine-readable graph and module-binding export

The companion `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json` exports the semantic topology and candidate bindings already defined in §§18.9, 18.11 and 18.12. It contains:
- exactly 18 building graph records, each keyed by the existing building definition ID and versioned graph ID;
- typed room/site endpoint nodes with stable local keys, existing room-archetype references, optionality and multiplicity scope;
- typed portal edges with stable local portal keys, endpoint expressions, optional/restricted status and repeated-unit qualification;
- exactly 20 candidate module-to-host/graph/local-key/fixture-anchor binding records, including conditional and authored-site/perimeter/portal cases;
- the source table expressions for traceability.

**Repeated-unit identity:** nodes/portals marked PER_UNIT or PER_AUTHORED_UNIT use the explicit placeholder expression `unit.<stable_unit_key>.<local_key>`. This is a namespace rule, not a generated unit ID. A level brief must author the actual stable unit key. Shared nodes such as an apartment-block lobby/corridor remain unqualified; per-unit endpoints resolve only within the corresponding unit namespace.

**Validation:** the focused checker compares the 18 exported graph/building IDs and source node/edge expressions to §18.11, checks all room-archetype references against the 23-room grammar, validates portal endpoints against declared local keys, and compares all 20 exported binding records with §18.12 source rows. It checks module/host/graph references and local-key resolution. Read-only structural validation of the current export found 18 graphs, 20 bindings and no unresolved room, endpoint, host, graph or binding-key reference.

**Evidence boundary:** this is semantic graph/anchor identity only. It does not provide placed building instances, exact transforms, coordinates, room dimensions, portal dimensions, collision/navigation meshes, access/egress test evidence, sightlines, camera reviews, capacity instances or runtime placement permission. All bindings remain Proposed and fail closed until exact placed-anchor evidence under §18.13 exists. No new room archetype, building archetype, module, anchor permission or MVP feature is introduced.

### 10.24 Cross-archetype blockout acceptance protocol — Proposed

This protocol is the minimum evidence gate for a greybox/blockout review of any of the 18 building definitions. It does not approve geometry or expand MVP. A reviewer records PASS / FAIL / NOT APPLICABLE plus a screenshot, graph/scene reference or reproducible test note for every applicable check.

#### A. Graph and traversal integrity
1. Instantiate the exact definition/version and stable local keys; resolve every repeated-unit placeholder to a unique authored unit key before evaluating endpoints.
2. Confirm every mandatory traversable room has an intentional portal path from an exterior entry or a documented one-way transition. Optional rooms must either have a valid portal when instantiated or be explicitly designated non-traversable data/anchor nodes; an isolated ROOM_NODE is not silently accepted as a room.
3. For every permitted optional-node combination, verify endpoint resolution, no dangling portal, no duplicate local key and no unintended cross-unit link.
4. Walk every authored room and portal in both directions where the transition is intended to be bidirectional. Confirm a valid return route to exterior; any intentional one-way transition must be signposted and separately approved.
5. Verify all exterior-to-interior access points against the building's portal envelope. Internal room links, windows and yard/site endpoints are not counted as exterior portals.
6. Confirm door states (open, closed-unlocked, closed-locked, blocked, damaged/destroyed where supported) keep visual state, authoritative access state, collision and navigation consistent.
7. Validate player, zombie and survivor navigation profiles separately. No actor may pass through a closed/blocked portal unless its movement rules explicitly permit it.

#### B. Player and threat route quality
1. Test at least one direct entry-to-objective route, one retreat-to-exterior route and every authored branch/optional route.
2. Test a hostile approach from each legal zombie entry portal and from each connected exterior approach. Zombies may use only authored door/portal routes; **zombies never enter through windows**, including open, broken or ground-level windows.
3. Record dead ends, choke points, narrow doorways, door-swing conflicts, actor bottlenecks, blind corners and places where furniture/fixtures can trap the player. A dead end is not automatically a failure, but must have a deliberate risk/reward and a viable escape or clearly authored one-way condition.
4. Test player and zombie traversal with doors open, closed, locked and blocked. Validate that a door does not create a navigation bypass or leave a stale path.
5. For stairs/floors, validate landing-to-landing connectivity, floor identity, vertical clearance and return path. A stair node alone does not prove an upper floor exists or is traversable.
6. Test egress under the most restrictive authored state (for example, a locked restricted room, a closed main door or a blocked optional branch). Required player access must not depend on an unapproved destructible wall.

#### C. Camera, visibility and spatial readability
1. Validate the complete approved camera rotation range and supported zoom distances, not one showcase angle.
2. At every entry, threshold, stair landing and major interaction anchor, verify player silhouette, immediate threat, portal destination and interaction target remain legible.
3. Check roof/wall/partition/prop occlusion using the smallest useful semantic occluder group. Fading must not change collision, navigation, line of sight or sound propagation, and must not reveal unrelated undiscovered rooms.
4. Check doorway transitions for opacity flicker, sudden exposure, hidden actors and interaction prompts that jump between adjacent fixtures.
5. Verify furniture, shelves, racks, vehicles and equipment preserve the required navigation width and do not create camera traps or hide a threat that is otherwise within legitimate player awareness.

#### D. Content, state and persistence
1. Confirm every searchable fixture has an owning container/loot record, stable identity, valid approach anchor and persistence policy. Repeated searches must not duplicate contents.
2. Confirm restricted spaces have an explicit access rule and readable feedback; do not add arbitrary locks solely to create difficulty.
3. Confirm stock, occupants, services, beds, vehicle repair, utility output and medical treatment are not implied by room presence alone. Each requires its owning system's explicit state/record.
4. Verify destruction only changes explicitly destructible components and updates visual, collision, navigation, sound and persistence together. No global collapse or unbounded debris is implied.
5. Verify save/restore preserves building definition/version, room and portal identities, door/access states and persistent fixture/container state without changing the authored graph.

#### E. Blockout evidence package
For each accepted building variant, attach: (i) top-down room/portal diagram with stable keys; (ii) floor/height map where multi-floor; (iii) exterior portal schedule; (iv) player and zombie route traces; (v) camera screenshots at representative obstruction cases; (vi) collision/navigation validation notes; (vii) optional-node variant list; and (viii) unresolved issue list. No exact dimensions or performance claim is accepted without measured blockout/runtime evidence.

### 10.25 Per-archetype risk and acceptance focus — Proposed

| Building | Primary route / egress risk to test | Zombie / encounter route focus | Camera / occlusion focus | Blockout acceptance blocker |
|---|---|---|---|---|
| Starting home | Entry-to-living retreat; bedroom/storage branches must not trap player | One legal exterior door approach; no window ingress | Living/bedroom partitions and roof fade at entry | Safehouse route and required exit remain traversable |
| Community shelter | Shared hub must retain readable routes to every branch and exterior | Multiple branches from hub must not become unavoidable blind ambush pockets | Shared-hub visibility without exposing unrelated sleeping rooms | Missing optional treatment/service node remains unimplemented; existing six branches validated |
| Medical small center | Reception branching must preserve access/egress to consult, treatment and storage | Restricted treatment/storage thresholds and approach visibility | Reception occlusion, treatment-room privacy and counter/fixture overlap | Validate all treatment branches and explicit access states; no service assumed |
| General grocery | Entry-sales-counter-stock route; delivery access only if separately authored | Shelf aisles must not create AI traps or invisible approach lanes | Shelf-height occlusion and player silhouette between aisles | Continuous public route plus valid restricted stock access |
| Main workshop | Bay must connect to tools/materials/service/office without blocking exit | Large bay sightlines and restricted service approach | Vehicle/tool prop occlusion around work anchors | Work envelope and pedestrian egress both remain clear |
| Warehouse storage | Loading-to-storage return route; separate pedestrian path from handling area | Long aisle segmentation and side-branch threat visibility | Rack/stack occlusion and distant threat readability | Aisle navigation, office restriction and handling clearance verified |
| Municipal utility | Entry-control-utility-storage return path; apparatus cannot block egress | Restricted utility approach and one-way dead-end risk | Control interaction visible without revealing all restricted contents | Resolve utility node's service-passage semantic mismatch before acceptance |
| Small farmstead | House-to-yard links; utility-room candidate is excluded from the v1 placed instance | Yard approach and outbuilding exposure; no implied safe zone | Roof/yard transition and interior-to-exterior camera continuity | Keep the isolated optional utility candidate uninstantiated; reconsider only through a versioned graph revision with authored portal and stable key |
| Detached/row unit | Entry retreat; upper-floor stair and optional storage branches | Party walls prevent cross-unit navigation; threats use only authored exterior access | Tight domestic partitions and stair/landing camera | Test detached and row variants, unit identity and floor mapping |
| Small apartment block | Shared lobby/corridor/stair and every unit entry; floor return route | Shared-core chokepoints and unit-door approaches | Stairwell/floor visibility and unit doorway readability | Resolve symbolic per-unit endpoints for each stable unit key; validate all instantiated units |
| Local pharmacy | Public route terminates at counter; restricted medical storage remains reachable only by authored access | Counter approach and restricted threshold, without guaranteed special loot | Counter/display occlusion and storage doorway visibility | No accidental treatment interaction; stock access and persistence valid |
| Hardware/general goods | Customer aisle route and restricted stock egress | Heavy goods/shelves cannot create impassable AI lanes | Low fixture occlusion and readable counter approach | Optional service node's functional role defined before instantiation |
| Small service office | Reception-to-exterior egress; optional corridor/office pair must not create pocket | Short sightlines; records room access and exit legibility | Filing cabinets/partitions cannot hide player or interaction target | Optional corridor and office must be instantiated as a coherent connected pair |
| Garage/vehicle repair | Pedestrian egress independent of vehicle bay-to-yard route | Yard approach and vehicle-shell concealment | Vehicle/equipment occlusion around bay and yard threshold | Yard remains exterior endpoint; vehicle clearance only after actual vehicle workflow is authored |
| Agricultural shed | Entry-to-bay/storage/work route and safe exterior retreat | Exposed work apron; storage aisles and bay approach | Roof/large opening transition and deep storage occlusion | Work node role/archetype and loading-vs-storage functional split resolved |
| Roadside service stop | Public-to-service-to-stock route; secondary exterior portal only if explicitly added | Exposed approach, optional bay and retreat alternatives | Long exterior sightlines balanced with interior cover | Service/stock role and optional bay clearance resolved |
| Small watch post | Shelter-to-post-to-exterior retreat; optional store reachable | Observation approach must not create a fortified kill-box | Validated observation cone with player/threat silhouette readability | Decide combined vs separate shelter/post area and test egress |
| Large industrial shell | Exterior-only variant has no interior route; limited variant has one explicit access/return route | Perimeter approach and limited-access threshold | Large mass occlusion around approach and retreat | Settle shell-envelope vs traversable loading-bay representation before any interior navigation |

This table is a risk-based test focus, not a statement that any route, camera result, collision mesh or blockout has already passed. Each row becomes testable only after the relevant variant is actually authored.

### 10.26 Dimensional authoring and clearance contract — Proposed

**Numeric proposal boundary:** the initial values in §11 of the actor-profile contract are prototype hypotheses only. They do not authorize final door, corridor, room, stair, ceiling or exterior dimensions. Apply the §10.26 derivation only after the actor profile and traversal tests pass.
**Actor-profile authority:** derive actor dimensions and movement limits from `ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md` and the versioned profiles owned by Player/Movement, Zombie AI, NPC/Movement and Camera/Presentation. That contract now contains an initial numeric tuning hypothesis in §11, but every such value is explicitly **PROPOSED / NOT CANON**; no approved actor or camera profile exists yet.

This section defines how building dimensions are to be derived and measured. It deliberately does not assign unsupported metre values: the authoritative player, zombie and survivor collision envelopes, movement capabilities and approved camera limits must be available before numeric dimensions can be frozen. All formulas below are design constraints for blockout, not measured or runtime-validated values.

#### A. Measurement basis

Before a building blockout receives numeric dimensions, its authoring package must reference:
- player standing and crouched collision envelopes, including effective horizontal diameter and vertical height;
- every zombie movement profile used by the encounter, including any damage-impaired profile that changes traversal;
- survivor collision envelope where survivors can enter the building;
- maximum supported step-up, slope/grade, turning/avoidance envelope, movement speed, acceleration and braking capability for each applicable actor;
- the approved camera rotation and zoom/distance range;
- the unit and coordinate-frame contract from §18.13.

Use the largest applicable actor envelope for shared traversal unless a narrower profile is explicitly supported and tested. Visual mesh bounds are not a substitute for collision dimensions.

#### B. Required clearances and derived dimensions

Let Dmax be the largest horizontal collision diameter of actors expected to use a route; Hmax their largest required vertical clearance; M the authored per-side safety margin for collision tolerance, animation and local avoidance. These are measured from the owning actor/navigation specifications, not guessed from character artwork.

| Dimension | Derivation / acceptance rule | Measurement method |
|---|---|---|
| Single-actor doorway clear width | At least Dmax + 2M; increase if the door leaf, frame, handle, access state or approach angle reduces the effective opening | Narrowest unobstructed width between collision boundaries with door fully open |
| Door clear height | At least Hmax plus the approved vertical safety margin | Finished floor to lowest frame/beam/fixture obstruction |
| Single-file corridor width | At least Dmax + 2M at every pinch point; local avoidance must not push actors through walls | Narrowest continuous walkable width, including corners and prop projections |
| Two-actor passing zone | At least the sum of both actors' effective diameters, side margins and the required separation distance | Validate opposing traversal with the actual player and zombie/survivor profiles |
| Turning / junction envelope | Must contain the actor's swept collision envelope plus turning and avoidance margin; do not infer feasibility from corridor width alone | Sweep the largest applicable actor through the tightest authored turn at supported movement states |
| Interaction approach | Preserve the interaction anchor's required approach envelope without overlapping the mandatory egress route | Measure from final collision boundaries, not decorative mesh bounds |
| Room usable area | Must fit the functional fixture footprints, their access/interaction envelopes and at least one continuous required circulation route | Overlay fixture, interaction and navigation envelopes in the same coordinate frame |
| Door-to-corner / door-to-door spacing | Must permit approach, stopping, turning and door interaction without collision or overlapping access states | Derive from actor speed, braking/turning capability and door interaction envelope; test the tightest case |
| Ceiling / vertical clearance | At least Hmax plus vertical safety margin over every walkable route and interaction position | Check beams, lamps, signs, pipes, stairs and roof structure against actor envelope |
| Floor-to-floor transition | Elevation, stair/ramp geometry and landing dimensions must be within the owning actor traversal limits; every transition has explicit navigation connectivity | Measure rise, run, clear width, landing envelope and elevation continuity; test ascent and descent |
| Threshold / step | Must not exceed the applicable actor's approved step-up capability; otherwise author a valid ramp or explicit traversal transition | Measure the finished collision step, not visual trim |
| Exterior approach / retreat | Must preserve the route width and turning envelope through the entry and into the exterior approach; do not let yard props consume the only egress | Sweep actor envelopes from interior to the authored exterior route |

The formulae define minimum design logic, not a universal door standard. M, passing separation, interaction reach and turning envelope remain owner-controlled parameters and must be versioned with the relevant movement/collision profile.

#### C. Door spacing, room proportions and circulation

- Place doors from the actual room graph and functional adjacency, not from a symmetric façade grid. The graph determines which spaces connect; the blockout determines whether the connection is physically usable.
- Avoid placing two door leaves so their open collision envelopes overlap in a way that blocks either route or interaction.
- A doorway opening directly onto a corner must provide enough approach distance for the largest intended actor to align, stop and turn without scraping or becoming stuck.
- Main circulation must remain continuous with required doors in their most restrictive authored state. Optional rooms may be omitted; they must not be required for egress unless the graph explicitly says so.
- Storage, shelves, workbenches, beds, counters, vehicles and animal enclosures must be placed outside required actor and interaction envelopes. A nominal room footprint is not accepted if fixtures consume its only traversable width.
- A room may be compact, but its functional fixtures must remain usable without collision overlap, forced clipping or an accidental one-way trap.

#### D. Floor, stair and roof rules

- Floor elevation is explicit per stable floor ID. Do not infer floor count or height from a stair-room archetype alone.
- Each stair must connect two authored floor/landing endpoints. A stair node without a destination floor is not a valid traversable stair.
- Landing clear width and depth must contain the actor's swept turning envelope and keep the stair portal unobstructed.
- Headroom must be checked along the full stair slope and at both landings, including beams and ceiling transitions.
- A roof/upper-floor camera fade does not remove the floor or alter collision/navigation. Multi-floor geometry remains physically and navigationally explicit.
- No numerical stair rise/run, floor-to-floor height, ceiling height or ramp slope is canonized here; these depend on the approved actor movement envelope and must be validated together.

#### E. Blockout dimensional evidence

Every building variant submitted for acceptance must include:
1. A dimensioned plan with room clear dimensions, portal clear widths/heights and the narrowest circulation pinch points.
2. A section/elevation showing floor elevations, ceiling/headroom, stairs/ramps and vertical obstructions.
3. A collision-envelope overlay for the largest applicable player, zombie and survivor profiles.
4. Door leaf/open-state sweeps and door-to-corner/door-to-door approach checks.
5. Fixture and interaction-envelope overlays proving that props do not consume required egress.
6. Route traces for direct traversal, retreat and the tightest turn/threshold, including relevant door states.
7. A version reference to the actor movement/collision profiles and camera limits used to derive the dimensions.

**Numeric-value status:** no metre values, capsule dimensions, door standards, stair rise/run, corridor widths or floor heights are approved by this section. The first dimensional baseline must be authored only after the owning character/movement specifications provide the missing envelopes and capabilities. Record all chosen values as Proposed until tested in a versioned blockout. Do not claim 40–50 FPS, collision validity, navigation success or camera readability from a dimension table alone.



### 10.27 Provisional dimensional envelope schedule — PROPOSED / NOT CANON

**Purpose and boundary:** translate the actor contract's initial §11 collision-radius hypotheses into a reproducible first blockout sensitivity schedule. This is a calculation aid, not a building standard, approved actor profile, final door/corridor dimension, or runtime result. It does not supersede §10.26's profile ownership, evidence package or numeric-freeze gate.

#### A. Inputs and calculation rules

The schedule uses only the §11.1 candidate standing horizontal radii:
- Player: 0.34 m radius, therefore 0.68 m candidate diameter.
- Functional zombie: 0.36 m radius, therefore 0.72 m candidate diameter.
- Survivor NPC: 0.34 m radius, therefore 0.68 m candidate diameter.

For sensitivity planning only, evaluate a per-side clearance margin **M** at 0.05 m, 0.075 m and 0.10 m. For two-actor side-by-side passing, use a provisional separation variable **S = 0.10 m** as one test point; it is not an approved avoidance distance. The formulas are:
- Single actor: **W = D + 2M**.
- Two actors passing: **W = D1 + D2 + S + 2M**.

The margins and S are deliberately introduced as test variables because neither is approved by the actor contract. Re-run the schedule if the profile owner changes any radius, posture, tolerance or separation assumption. These calculations assume horizontal circular envelopes in a straight, level passage; they do not prove turning, diagonal entry, door-leaf clearance, avoidance, slope, stair or interaction feasibility.

#### B. Calculated straight-passage sensitivity schedule

| Test envelope | M = 0.05 m | M = 0.075 m | M = 0.10 m | Interpretation |
|---|---:|---:|---:|---|
| Player alone (D = 0.68 m) | 0.78 m | 0.83 m | 0.88 m | Candidate straight clear width only |
| Functional zombie alone (D = 0.72 m) | 0.82 m | 0.87 m | 0.92 m | Largest current candidate single-actor envelope |
| Survivor alone (D = 0.68 m) | 0.78 m | 0.83 m | 0.88 m | Candidate straight clear width only |
| Player + zombie passing (D1 + D2 = 1.40 m; S = 0.10 m) | 1.60 m | 1.65 m | 1.70 m | Opposing traffic test fixture |
| Player + survivor passing (D1 + D2 = 1.36 m; S = 0.10 m) | 1.56 m | 1.61 m | 1.66 m | Shared-route test fixture |
| Zombie + survivor passing (D1 + D2 = 1.40 m; S = 0.10 m) | 1.60 m | 1.65 m | 1.70 m | Shared-route test fixture |

Values are rounded to the nearest 0.01 m and are direct arithmetic from the stated candidate inputs. They are not recommended final widths. A nominal opening must be wider whenever the door frame/leaf, handle, wall returns, approach angle, collision implementation, local avoidance or required interaction envelope reduces usable clearance. A passing-width calculation must not be used to imply that the MVP requires simultaneous NPC traffic.

#### C. Blockout test classes and required evidence

| Test ID | Route / spatial class | Minimum setup | Acceptance evidence (not presumed passed) |
|---|---|---|---|
| BLD-CLR-001 | Single-actor doorway and corridor | Largest applicable profile; narrowest portal and pinch point | Measured effective clear width/height, collision overlay, traversal both directions |
| BLD-CLR-002 | Player–zombie opposing passage | Both candidate profiles; straight and offset approach | Repeated opposing trials, contact/deadlock count, minimum separation and route trace |
| BLD-CLR-003 | Player–survivor shared passage | Only where survivor traffic is authored | Same evidence fields as the preceding opposing-passage test; record whether passing is actually required by the design |
| BLD-CLR-004 | Tight turn / door-to-corner | Largest applicable profile; 90-degree turn and door approach | Swept-envelope overlay, approach/stop/turn trace, no trapping or wall penetration |
| BLD-CLR-005 | Door leaf and adjacent portal interaction | Two nearby doors in restrictive/open states | Door-leaf collision sweeps, interaction reach, no overlapping access states |
| BLD-CLR-006 | Fixture interaction and mandatory egress | Room's functional fixtures and interaction anchors | Fixture/access overlay plus continuous egress trace; no fixture blocks required exit |
| BLD-CLR-007 | Threshold / ramp / stair landing | Profile-specific step and slope limits | Measured rise/run/grade, landing and headroom sections, ascent/descent/turn evidence |
| BLD-CLR-008 | Exterior approach and retreat | Interior threshold, exterior approach, yard props and relevant door states | Continuous route trace with no prop-created pinch point or one-way trap |
| BLD-CLR-009 | Camera readability in constrained interior | Supported camera rotation/distance range once owned | Recorded view sweep showing player, threat, portal and interaction remain locatable; no collision inference |

For every applicable test, record: building graph ID and placed-variant ID; stable room/portal IDs; actor profile ID/version and posture; door state; blockout revision; measured clear dimensions; margin and separation inputs; route direction; camera configuration where relevant; engine/build hash; test date; pass/fail/not-run; evidence link; defect ID and owner. Mark a test **NOT APPLICABLE** only with a reason tied to the actual authored route/traffic model.

#### D. Interpretation and freeze gates

1. Use the table to select a small, representative blockout test set; do not multiply every actor, margin and geometry endpoint into an unbounded test matrix.
2. Test the largest applicable actor first for single-file routes, then test only the opposing traffic pairs that the building's authored use actually requires.
3. A straight-passage pass does not establish a turn, door approach, interaction, stair, camera or retreat pass. Those remain separate tests.
4. If a route fails, first identify which assumption failed (actor radius, margin, separation, door leaf, turning envelope, approach length, fixture access or navigation). Do not silently shrink collision profiles or enlarge every room to mask the cause.
5. Keep each candidate dimension Proposed until the owner approves the profile and the versioned blockout passes the applicable §10.26 and §10.27 evidence gates. Product Owner approval remains necessary for any change to product scope or established Canon.

**Status:** all figures in this section are calculated prototype test envelopes only. No building dimensions, actor profiles, route requirements, simultaneous traffic requirement, graph topology, MVP inclusion, collision validity, navigation result, camera result or performance result is approved or claimed.


### 10.28 Eighteen-archetype graph and blockout readiness audit — Proposed

The detailed per-archetype review is maintained in `BUILDING_ARCHETYPE_BLOCKOUT_READINESS_AUDIT.md`. It audits all 18 proposed version-1 graph definitions against their level briefs, graph topology, optional-node pairing, site endpoints, route/egress, camera risks and cross-system ownership.

Key authoring controls:
- The proposed catalog has 18 unique graph IDs and one explicit world-exterior ingress edge per graph. Farmstead and garage additionally expose a yard/site endpoint; those endpoints are not interior rooms.
- Static topology review confirms all 18/18 mandatory graph topologies are connected after symbolic per-unit resolution. At the full candidate-node level, 17/18 templates have every declared node connected; the farmstead's isolated optional `utility` room is the sole exception and remains excluded from the v1 placed instance. This distinguishes mandatory connectivity from optional-candidate completeness and agrees with the Portal Access/Egress audit.
- Municipal utility, agricultural shed and roadside service stop retain unresolved room-role semantics; hardware's optional service node needs a defined role; large industrial shell needs an exterior-envelope versus traversable-room representation decision.
- Apartment unit multiplicity must be expanded through stable unit keys; its profile's two-functional-room lower variant is not represented by the current 3–4-room unit graph. Watch-post shelter/post composition remains a placed-variant decision.
- These are pre-blockout decisions and traceability notes, not permission to edit graph JSON, create room archetypes, approve geometry or expand MVP.

QA registers one proposed archetype-specific test per graph as `BLD-GRAPH-001` through `BLD-GRAPH-018` in QA plan §13.2. A static graph review cannot pass collision, navigation, camera, interaction, persistence or performance acceptance. All actor/camera numeric hypotheses remain Proposed / Not Canon.


### 10.29 Portal access-state, egress and persistence audit — Proposed

See `BUILDING_PORTAL_ACCESS_EGRESS_PERSISTENCE_AUDIT.md` for the static audit of all 18 graph templates and 98 portal edges.

Controls established by the audit:
- After resolving one representative stable unit key and omitting optional branches, all 18 mandatory graph templates are topologically connected to the abstract exterior endpoint.
- Every graph has exactly one exterior ingress edge and that edge is a graph bridge. This creates a single topological exterior cut; it does not by itself make the layout invalid.
- The mandatory topology contains 82 edges; 77 are bridges. The small farmstead is the only mandatory graph with a cycle, but its exterior ingress remains a bridge.
- The catalog contains 14 `RESTRICTED` annotations and 84 null access-condition values. Null means no explicit graph condition, not Open, unlocked or public; `RESTRICTED` is not a complete key/lock profile.
- A graph edge does not provide traversal direction, canonical door state, interaction/arrival anchors, collision behavior, access owner or persistence policy. These are required placed-portal authoring data under the access/destruction contract.
- Every placed single-ingress building requires a proven return route and safe handling for locked/blocked/damaged states; no alternate exit is to be invented by this audit.
- Optional node/edge pairs and per-unit stable-key namespaces must remain intact across variant authoring and persistence.

The QA plan registers `BLD-ACCESS-001` through `BLD-ACCESS-018` and global `BLD-PERSIST-001` through `BLD-PERSIST-008` in §13.3. All remain proposed full-product tests; they do not add MVP scope or claim runtime execution.


### 10.30 Fixture, interaction-anchor and module-placement readiness audit — Proposed

See `BUILDING_FIXTURE_INTERACTION_ANCHOR_AUDIT.md` for the static review of fixture definitions, all 20 semantic module-anchor bindings and the placed-anchor evidence contract across the 18 active archetypes.

Controls and findings:
- Keep fixture definitions, semantic anchors, placed fixture/anchor instances, module instances and owner-scoped capacity records distinct.
- 18 of 20 module bindings identify one explicit host and resolve to declared graph/local-key expressions; two remain intentionally polymorphic (authored perimeter segment and existing compatible portal).
- All 20 bindings remain Proposed. The 18 placed-anchor ledger rows remain `EVIDENCE_NOT_LINKED`; no transform, footprint, approach vector, clearance, collision/support result or runtime placement is inferred.
- The 20 module bindings are not a complete ordinary-fixture inventory. Each archetype still needs a fixture/interaction schedule or a reasoned NOT APPLICABLE disposition.
- Interaction reach, candidate arbitration, approach clearance, container transaction and persistence require explicit owner/evidence mapping. No universal numeric interaction radius or placement clearance is introduced.
- QA plan §13.4 registers 18 archetype cases and 14 global fixture/interaction/persistence cases; all remain proposed full-product tests.

No graph, anchor key, module compatibility, capacity, transform, MVP boundary or Canon decision is changed.

### 10.31 Building camera, lighting, occlusion and floor-readability audit — Proposed

See `BUILDING_CAMERA_LIGHTING_VISIBILITY_AUDIT.md` for the static cross-document audit and the 18-archetype review register.

Controls:
- Evaluate the complete supported 360-degree camera rotation and zoom range at entrances, thresholds, stairs/landings, major interaction anchors, large props and exterior retreat routes.
- Use the smallest useful stable semantic occluder group. Camera fade/hide is presentation-only and must not change collision, navigation, AI line of sight, sound propagation, interaction eligibility or discovery state.
- The v1 graph JSON contains no floor-membership or vertical-transition records. Detached/row-house, apartment and small-service-office floor caps do not prove that upper floors or stairs are authored. Every placed multi-floor variant needs stable floor IDs, room-to-floor assignment and explicit lower/upper transition evidence.
- Roof/upper-floor fade must preserve physical geometry, navigation, floor identity and information fairness.
- Review bounded daylight, dusk, night/practical-light, dark-interior threshold, rain/wet-surface and fog scenarios. Exact exposure, color temperature, light intensity, shadow quality and fade thresholds remain prototype decisions.
- Prioritize expensive dynamic shadows near the player; use measured low-cost/baked distant approaches where appropriate. Profile the real target machine and retain gameplay readability at reduced fidelity.
- QA plan §13.5 registers 18 archetype cases and 18 global cases. All remain Proposed full-product tests; no runtime result is implied.
- No camera, light, floor, graph, room, portal, MVP or Canon decision is changed.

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

- Final relative placement of the four defined map areas and their few main streets/short secondary routes.
- Exact instance count and placement of the 18 building archetypes; 18 is a type count, not a building count.
- Which existing landmarks are unique authored assets.
- Modular room kits and which Tier B layouts receive limited floor variants.
- Which Tier A interiors need unique authored room graphs.
- Runtime/seed-specific instance occupancy, access, damage and quest/event bindings within the existing roster. Scenario-level starting rules are specified in `WORLD_DISTRICT_BIBLE.md` §13.2, with content fallbacks in `MAIN_QUEST_CATALOG.md` §5.1 and `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` §10.1.
- Validate the Economy §7.1.5 deterministic building-stock resolver against the 18-archetype roster and scenario access/fairness rules; exact building-instance counts and placement remain separate open level-design work.
- Target density and performance budget by area.
- Any authored destruction set-piece with a clear gameplay purpose.

These are not all immediate Product Owner questions. The team should develop representative prototypes and present only consequential alternatives that affect approved product identity or scope.

## 17. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain authoritative.
- `WORLD_DISTRICT_BIBLE.md` owns city/district principles; `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` owns building behavior; this catalog owns candidate content taxonomy and level briefs.
- No candidate ID or brief is Canon without approval.
- A content change must identify affected routes, quests, resources, AI, audio, save data, localization and QA.
- Never silently expand MVP or imply that a catalog entry is implemented.
- Exact city, building counts, content placement and balancing remain open until grounded by level prototypes and performance evidence.

---

## 18. Controlling crosswalk to the finite 18-archetype city roster

**Authority:** WORLD_DISTRICT_BIBLE.md Section 7.4 owns the finite roster and four-area placement rules. This section maps legacy candidate IDs and reusable briefs to that roster. Anything not mapped to one of the 18 entries is retired or reduced to a room/prop/visual variant; it cannot become an additional building type without a Product Owner scope decision.

**Proposed stable definition IDs:** the second column of Sections 18.1–18.3 assigns one version-1 candidate ID to each of the 18 roster archetypes using the shared namespace building.def.<family>.<archetype> from CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md. These are owner-controlled definition IDs, not placed instance IDs; each placed building still requires a world-scoped instance ID and authored placement key. The names and version-1 assignments remain Proposed and are not approved Save identities.

### 18.1 Eight Tier A authored interior anchors

| Roster archetype | Proposed definition ID (version 1) | Legacy candidate IDs / briefs retained | Consolidation rule |
|---|---|---|
| Starting home | building.def.residential.starting_home | residential.small.home; level_brief.res.starter.home | One authored starting-home definition. Common-home brief is a room-dressing variant, not another archetype. |
| Small shared community hall/shelter | building.def.residential.community_shelter | residential.communal | One compact common-room/shelter building; no separate communal residence and faction headquarters. |
| Small medical center | building.def.medical.small_center | medical.clinic; level_brief.med.clinic | The only signature medical interior; treatment, consultation and limited storage share one small clinic grammar. |
| General grocery | building.def.commercial.general_grocery | commercial.grocery | Compact local store; no separate market or supermarket archetype. |
| Main workshop | building.def.industrial.main_workshop | industrial.workshop; level_brief.ind.workshop | Main repair/production interior for The Works. |
| Warehouse/cargo storage | building.def.industrial.warehouse_storage | industrial.warehouse | Retail storage and transport-depot storage merge into context variants. |
| Small municipal utility facility | building.def.industrial.municipal_utility | industrial.utility | One limited service site; no city-scale utility campus. |
| Small farmstead/garden | building.def.outskirts.small_farmstead | outskirts.farm.home | Farm residence, garden and small service/storage combine into one compact site, not a compound; see proposed level brief §10.8. |

**Proposed husbandry host constraint:** `building.def.outskirts.small_farmstead` is the only currently named candidate host for a goat-compatible enclosure zone. If a placed farmstead is authored to host a goat group, its site brief must explicitly include a contained, sheltered and accessible enclosure zone with a stable building-local key and a declared capacity. The building archetype name alone does not imply that the zone exists. This is an optional site feature within the existing farmstead, not a new building archetype, barn or compound. If no compatible zone is authored, no goat group may be assigned there. Exact footprint, capacity and geometry remain open level-design data.

### 18.2 Eight Tier B modular archetypes

| Roster archetype | Legacy candidate IDs / briefs retained | Consolidation rule |
|---|---|---|
| Detached/row houses | building.def.residential.detached_row_houses | residential.small.home; residential.row.home | Detached and row forms are exterior/room-graph variants in one modular family. |
| Small apartment block | building.def.residential.small_apartment_block | residential.apartment.low | Low-rise only; mid-rise candidate retired. |
| Local pharmacy | building.def.commercial.local_pharmacy | commercial.pharmacy | Small pharmacy only; may share frontage or be combined with a shop. |
| Hardware/general-goods shop | building.def.commercial.hardware_general_goods | commercial.corner.shop; level_brief.com.corner.shop | Hardware/general goods are stock/theme variants, not separate buildings. |
| Small civic/service office | building.def.commercial.small_service_office | commercial.office.small | One small office; no administrative complex. |
| Garage/vehicle repair | building.def.industrial.garage_vehicle_repair | industrial.depot (service-bay subset) | Reuse service-bay grammar and workshop kit; no separate transport depot. |
| Agricultural shed/tool store | building.def.outskirts.agricultural_shed | outskirts.barn | Small shed/tool-store variant, not a large barn complex. |
| Small roadside service stop | building.def.outskirts.roadside_service_stop | outskirts.roadside.service; level_brief.out.roadside.service | Compact roadside building; no fuel or vehicle service guaranteed. |

### 18.3 Two Tier C exterior/limited-access archetypes

| Roster archetype | Legacy candidate IDs / briefs retained | Consolidation rule |
|---|---|---|
| Optional small watch post | building.def.security.small_watch_post | security.checkpoint; level_brief.sec.checkpoint | Retained legacy checkpoint brief maps only to this one optional Tier C watch post; not a security district, base or guaranteed location. |
| Large industrial shell | building.def.industrial.large_shell | industrial.factory.small (exterior shell only) | Downgrade factory to exterior/limited-access shell; no full factory interior or industrial campus. |

### 18.4 Retired candidates — not separate building archetypes

The following candidates are removed from the active city archetype roster. Useful functions may appear only as rooms, props or contextual variants inside one of the 18 retained archetypes:

- residential.apartment.mid — retired; no mid-rise/high-rise block.
- commercial.warehouse.retail — merged into warehouse/cargo storage.
- industrial.depot — no separate transport depot; only service-bay grammar reused by garage/workshop.
- medical.care.home — no separate care facility; a care room may fit the medical center or community hall if justified.
- medical.hospital.wing — retired; no hospital wing/campus.
- medical.lab.small — retired; no standalone research/diagnostic lab.
- security.station — retired; a small desk/room may fit the optional watch post or civic office.
- security.depot — retired; storage may be a locked room in an existing building, not a weapons depot.
- security.compound — retired; no compound or military/security perimeter site.
- outskirts.small.compound — retired; no multi-building defensive compound.
- commercial.corner.shop is not a second entry when used as a hardware/general-goods shop; it is the same small-shop archetype.
- residential.small.home is not an extra entry when used for common residential variants; the Tier A starting home remains its single authored instance and common houses use the Tier B modular family.

### 18.5 Room grammar and level briefs do not expand the roster

Room functions in Sections 7.1–7.4 are reusable rooms, not building archetypes. Reception, treatment, storage, office, loading bay, security desk or care room may exist only where they fit an approved building above.

The seven level-design briefs in Section 10 map as follows:
- Starter home — Tier A starting home.
- Common residential interior — Tier B detached/row-house room variant.
- Corner shop — Tier B hardware/general-goods shop.
- Repair workshop — Tier A main workshop.
- Local clinic — Tier A small medical center.
- Security checkpoint — Tier C optional small watch post.
- Roadside service — Tier B small roadside service stop.

### 18.6 Landmark and POI boundary

Landmarks and POIs are navigation/content anchors, not additional buildings or map districts. Use only a few recognizable landmarks, normally one principal landmark per map area. A landmark may be a silhouette, street feature or one of the 18 buildings; it does not require a new building archetype. Do not add a second layer of district/neighborhood landmarks that overbuilds the map.

### 18.7 Authority and change control

1. WORLD_DISTRICT_BIBLE.md Section 7.4 controls the 18 archetypes and their four-area placement.
2. This Section 18 controls legacy candidate disposition and level-brief mapping.
3. BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md controls door, wall, window, room, destruction and access behavior.
4. GDD.md controls product-level world/building constraints.
5. Any 19th archetype, separate medical/security district, hospital campus, military compound, high-rise block or large logistics hub is out of scope unless the Product Owner explicitly approves a scope change.
6. This crosswalk does not authorize MVP expansion or claim that any building is implemented.

### 18.9 Construction-module host and local-anchor registry — PROPOSED

This registry assigns candidate host archetypes and stable semantic local anchor keys to the existing twelve module definitions. It does not assert that a placed building contains the anchor; the level brief and actual blockout must author and validate it. Keys are building-local and qualified by the exact building definition/version and placed building instance. They are not global IDs, room archetypes or automatic placement permission.

| Module | Candidate host archetype(s) | Required host room/site | Proposed stable local anchor key | Placement constraint |
|---|---|---|---|---|
| shelter.sleeping_area | building.def.residential.community_shelter; conditional building.def.residential.small_apartment_block | room.bedroom or a purpose-authored shared sleeping room | fixture.module_anchor.sleeping_area.primary | Anchor must expose exactly two authored sleeping-slot IDs; each slot must fit the room graph and preserve primary circulation/egress. |
| storage.shelving | building.def.industrial.warehouse_storage; building.def.industrial.main_workshop; building.def.outskirts.small_farmstead | room.storage or room.stockroom | fixture.module_anchor.storage.shelving.primary | Storage owner defines capacity/category profile; shelving cannot obstruct a portal, aisle or required access path. |
| utility.water_storage | building.def.industrial.municipal_utility; building.def.outskirts.small_farmstead; building.def.residential.community_shelter | Authored utility/service area or contained exterior yard | fixture.module_anchor.utility.water_storage.primary | Host must validate structural support, containment, access and an actual source/delivery path; empty capacity is not water stock. |
| utility.water_treatment | building.def.industrial.municipal_utility; conditional building.def.outskirts.small_farmstead | Authored water-processing worksite with a valid untreated-water source | fixture.module_anchor.utility.water_treatment.primary | Must be distinct from water storage; recipe station and safety capability are both required; no potable source is implied. |
| medical.treatment_station | building.def.medical.small_center | room.treatment | fixture.module_anchor.medical.treatment_station.primary | One concurrent treatment-job position; access, staff and supplies remain independently validated. |
| workshop.workbench | building.def.industrial.main_workshop; building.def.industrial.garage_vehicle_repair | room.workshop.bay or a dedicated service-bay anchor | fixture.module_anchor.workshop.workbench.primary | Tool/work-order access and output clearance must validate; one concurrent work-order position only. |
| food.processing_station | building.def.outskirts.small_farmstead; conditional building.def.residential.community_shelter | room.kitchen or an authored communal food-processing surface | fixture.module_anchor.food.processing.primary | Supported recipe and safe-water prerequisites must resolve; no extra food/water stock is created. |
| agriculture.garden_plot | building.def.outskirts.small_farmstead | Authored exterior yard/soil plot | fixture.garden_plot.primary; optional fixture.garden_plot.secondary | Existing §10.8 keys control; no more than two plot-equivalents in the compact farmstead. |
| husbandry.poultry_pen | building.def.outskirts.small_farmstead | Contained, sheltered exterior yard | fixture.husbandry.poultry_pen_anchor | Existing §10.8 candidate key controls; one poultry group only; not compatible with goats. |
| defense.barrier_segment | Any existing archetype/site with a specifically authored perimeter edge | Exterior perimeter segment | fixture.module_anchor.defense.barrier_segment.<stable_local_key> | Each segment key is authored, unique and non-index-derived; preserve at least one required access/egress path. |
| defense.reinforced_gate | Any existing archetype/site with a compatible authored portal | Existing portal only | Reuse the exact existing portal local key; no new module-owned portal key | Gate modifies that portal's access state; it cannot create/duplicate an entrance or override access authority. |
| defense.observation_point | building.def.security.small_watch_post | Authored elevated/safe observation position | fixture.observation.primary | Existing §10.6 key controls; sightline and safe access/egress must be validated; no guard/patrol is created. |

**Key lifecycle and compatibility**
- Every key is unique within its exact building definition/version and resolves through the placed building instance. The same textual local key in a different building definition is a different reference.
- A key cannot be inferred from room display name, scene-node name, coordinate, transform, array position or placement order.
- Removing or relocating a module preserves its module_instance_id; moving to a different host requires a new validated host reference and an explicit relocation transaction.
- A changed anchor meaning or incompatible geometry requires a building definition version change or a new local key; never silently repurpose a key used by a supported save.
- Candidate hosts remain unavailable until their level brief includes the key, footprint, collision, navigation, structural support, access/egress and owner capability validation. A missing anchor fails placement before material reservation.
- The farmstead garden, goat and poultry keys in §10.8 remain authoritative for those features; this section does not rename or duplicate them.

All mappings remain Proposed. The register closes the semantic host/key crosswalk, not actual blockout geometry, placement testing or Product Owner approval.

### 18.10 Proposed per-archetype blockout and capacity profiles — PROPOSED

This table supplies a first bounded data profile for all 18 roster definitions. Dimensions are nominal exterior blockout envelopes in metres, not final collision meshes or exact room geometry. Room counts are semantic room instances/areas within the existing 23-room grammar; repeated room modules do not create new room archetypes. A profile may be reduced during blockout, but it may not be expanded beyond its stated cap without a documented review. All profiles remain Proposed.

**Room-count and portal-count interpretation gate (Proposed):** The ranges below are planning envelopes, not a claim that raw graph-node or total-edge counts are directly comparable. Before a profile is used as a blockout acceptance limit, its level brief must provide a per-archetype count crosswalk that marks each graph node as (a) counted functional room/area, (b) access/circulation space, or (c) exterior/site endpoint; records optional-node inclusion scenarios; and states whether repeated-unit counts are per unit or building-total. Exterior/site endpoints are not interior rooms. Likewise, the portal envelope is the permitted count of distinct exterior-to-interior access openings, not the total number of internal room-to-room graph edges. The v1 graphs currently establish semantic connections, not a complete authored set of exterior doors; one exterior edge in a template is not proof that the profile's upper portal allowance is present. Do not silently change a room/portal range or graph node to force numerical parity; record and resolve any mapping conflict at level-brief review.

| Definition ID | Tier / area | Nominal footprint | Maximum floors | Interior grammar / room-count envelope | Portal envelope | Capacity and service boundary | Production tier |
|---|---|---:|---:|---|---:|---|---|
| building.def.residential.starting_home | A / Residential | 10 × 8 m | 1 | 4–5 rooms: entry, living, kitchen, bedroom, optional storage/service | 1–2 | No guaranteed resident, stock or extra sleeping slot; MVP start anchor only where separately approved | Hero interior, compact |
| building.def.residential.community_shelter | A / Residential or Central/Commercial | 16 × 12 m | 1 | 5–7 rooms: entry, shared living, kitchen, 2 sleeping rooms, storage, optional treatment/service room | 2–3 | No automatic community membership, staff or supplies; sleeping slots only from authored room/slot records or approved module | Hero interior, compact |
| building.def.medical.small_center | A / Central/Commercial | 18 × 12 m | 1 | 5–7 rooms: reception, consultation, 1–2 treatment rooms, medical storage, staff/service room | 2 | Treatment capacity only from authored valid treatment position/module; no guaranteed doctor, medicine or special infection treatment | Hero interior, high readability |
| building.def.commercial.general_grocery | A / Central/Commercial | 14 × 10 m | 1 | 3–5 rooms/areas: sales floor, counter/service, stockroom, optional office/cold-storage area | 2 | Stock quantity and quality are Economy-owned and finite; no guaranteed food or water | Hero interior, compact |
| building.def.industrial.main_workshop | A / Industrial/Services | 20 × 14 m | 1 | 4–6 rooms/areas: workshop bay, tool storage, material storage, office, service access, optional utility room | 2–3 | Work capacity only from authored station/tool/labor availability; no guaranteed tools, parts or workers | Hero interior, high readability |
| building.def.industrial.warehouse_storage | A / Industrial/Services | 24 × 16 m | 1 | 3–5 zones: loading bay, main storage, secondary storage, office/control, service access | 2–3 | Capacity and stock are explicit Economy/Storage records; no guaranteed cargo or duplicate shipment stock | Hero interior, large but bounded |
| building.def.industrial.municipal_utility | A / Industrial/Services | 14 × 10 m | 1 | 3–4 rooms: control room, utility/service room, storage, optional staff/entry room | 2 | One limited utility function only; no city-scale power/water network or guaranteed operating service | Hero interior, restricted |
| building.def.outskirts.small_farmstead | A / Outskirts | 14 × 10 m building + 12 × 10 m bounded yard | 1 | 4–6 rooms: entry, living, kitchen, bedroom, storage, optional laundry/utility; yard anchors in §10.8 | 2 | Up to two garden plots, one poultry group and one optional goat group only when their exact anchors/inputs exist; no self-sufficient settlement | Hero interior + compact exterior |
| building.def.residential.detached_row_houses | B / Residential | 10 × 8 m per detached unit; 8 × 8 m per row unit | 1–2 | 3–5 rooms per unit using residential grammar; row variants share walls and access rules | 1–2 per unit | No guaranteed occupant, loot or sleeping assignment; modular room/prop variants only | Modular interior |
| building.def.residential.small_apartment_block | B / Residential | 18 × 12 m | 2 | Shared entry/stair plus 4–8 compact units; 2–4 rooms per unit; no high-rise extension | 2–3 | No assumed occupancy count, bed capacity or communal service; each unit/slot is authored and separately assigned | Modular repeated interior |
| building.def.commercial.local_pharmacy | B / Central/Commercial | 10 × 8 m | 1 | 3–4 rooms/areas: sales/counter, restricted medical storage, back room, optional office | 2 | Medicine stock is finite and Economy-owned; no guaranteed general or special medicine | Modular interior |
| building.def.commercial.hardware_general_goods | B / Central/Commercial | 12 × 8 m | 1 | 3–4 rooms/areas: sales floor, counter, stockroom, optional service access | 2 | Tools/materials only where stock and provenance records exist; no guaranteed rare components | Modular interior |
| building.def.commercial.small_service_office | B / Central/Commercial | 12 × 10 m | 1–2 | 3–5 rooms: reception, 1–3 work/records rooms, storage/service | 1–2 | No assumed public authority, records truth or staffed service; information has provenance | Modular interior |
| building.def.industrial.garage_vehicle_repair | B / Industrial/Services | 16 × 10 m | 1 | 3–4 areas: service bay, tool/parts storage, small office, optional yard | 2–3 | Vehicle repair only with compatible tools, parts, labor and valid work order; no guaranteed working vehicle | Modular interior |
| building.def.outskirts.agricultural_shed | B / Outskirts | 10 × 8 m | 1 | 2–3 areas: tool/storage bay, covered work area, optional small office | 1–2 | Seed/feed/tools are finite site stock; no barn complex, animal group or production capacity implied | Modular/small interior |
| building.def.outskirts.roadside_service_stop | B / Outskirts | 12 × 8 m | 1 | 2–3 areas: public room, service/storage room, optional small bay | 2 | No guaranteed fuel, vehicle repair, food, staff or functioning service | Modular/small interior |
| building.def.security.small_watch_post | C / Any of four areas, optional | 6 × 6 m | 1 | 1–2 compact rooms/areas: sheltered post and optional service/store | 1–2 | No security faction, guard roster, patrol or guaranteed equipment; observation only at authored safe sightline | Exterior/limited access |
| building.def.industrial.large_shell | C / Industrial/Services | 24 × 18 m | 1 | Exterior shell and at most one explicitly authored limited-access area; no full factory floor plan | 1–2, may be blocked | No production line, stock, factory service or interior content implied | Exterior shell only |

**Candidate node-count crosswalk for the seven flagged profiles (Proposed; requires level-brief confirmation)**

The classifications below are a consistent counting proposal, not a change to the graph or a declaration that the spaces have been laid out. “Counted” means a functional room/area included in the §18.10 room envelope; “circulation” means access/vertical movement excluded from that envelope; “conditional” means counted only when the optional node is instantiated and authored as usable.

| Building | Counted functional nodes | Excluded circulation / shell nodes | Optional count effect | Candidate count vs. profile |
|---|---|---|---|---|
| Municipal utility | control, utility/service, storage | entry | staff adds 1 | 3–4; matches 3–4 if entry is circulation |
| Detached/row unit | living, kitchen, bedroom, storage | entry, stair | storage adds 1; stair does not add a room | 3–4 in current graph; within 3–5, with one profile slot not represented |
| Apartment block (per unit) | living, kitchen, bedroom, storage | per-unit entry; shared lobby, corridor and stair are building-core circulation | storage adds 1; shared core counted separately from per-unit envelope | 3–4 per authored unit; within 2–4 upper range, but current graph does not realize the 2-room lower variant |
| Agricultural shed | bay and storage are candidates; the `work` node's service-passage archetype/functional role is unresolved | entry is circulation; `work` is not excluded until its role is resolved | office adds 1 | UNRESOLVED: profile names a covered work area; do not assert 2–3 until node semantics are reconciled |
| Roadside service stop | public room; service/storage mapping unresolved between `service` and `stock` | entry is circulation; `service` is not excluded until its functional role is resolved | loading bay adds 1 | UNRESOLVED: profile describes one service/storage area but graph separates service and stock |
| Small watch post | post/control; shelter may be combined with it or a separate functional area | entry threshold only if the authored variant uses it as circulation | store adds 1 | 1–2 by authored combined/separate variant; confirm in blockout brief |
| Large shell | none by default | shell envelope is non-traversable exterior/shell scope until a level brief explicitly authors a traversable interior; service passage is conditional | service area adds at most 1 when explicitly authored and accessible | 0–1 interior rooms; consistent with “shell + at most one limited-access area” only if shell is not counted as an interior room |

**Two additional content-coverage gaps (not room-count conflicts)**
- Community shelter: the profile includes an optional treatment/service room, but the current graph has no optional treatment or service node. Add one only through a separately reviewed graph/source revision; do not reinterpret the mandatory shared living/lobby nodes as treatment space.
- General grocery: the profile names optional office/cold-storage, while the graph only contains an optional back-office node. The office node does not prove cold-storage capability. A cold-storage function requires an explicit room/module/anchor and Economy-owned storage/temperature rules before it can be claimed.

**Crosswalk safeguards**
- A circulation node remains a real traversable space; exclusion applies only to the §18.10 functional room-count metric, not to geometry, collision, navigation, egress or production workload.
- For repeated units, report both per-unit functional count and building-total instantiated count; do not multiply by an assumed unit count.
- A shell/yard/exterior endpoint is not an interior room merely because the export currently serializes a node. Its placement scope and traversability must be explicit in the level brief.
- These classifications are proposed defaults. If a later authored brief gives a space a distinct functional role (for example, a staffed reception or a separately usable shelter room), the count crosswalk must be updated with that evidence.

**Shared definition fields for every row**
- stable building definition ID/version and exact four-area placement family;
- nominal footprint, floor cap, room/portal graph revision and local-key namespace;
- authored access/entry/egress and collision/navigation acceptance;
- capacity profile with explicit zero/none where the archetype provides no service;
- resource/service anchors and their owner domains, with no guaranteed stock/actors;
- structural/damage/destruction policy and save-state owner;
- exterior/interior visual kit, material/lighting/audio profile and LOD/performance tier;
- camera occlusion/readability, accessibility and interaction anchor requirements;
- level-brief status, required dependencies, QA cases and known limitations.

**Capacity rule:** this table does not grant population, sleeping slots, treatment jobs, workshop jobs, vehicle bays, food/water, inventory stock or community ownership. Each such capability must be authored as an explicit slot/anchor/module/service record and committed by its owning domain. Missing capacity means zero available capacity, not an inferred default.

**Blockout gate:** before a building archetype can be called content-complete, its brief must replace nominal envelopes with exact exterior dimensions, room/portal graph and stable local keys; validate collision, navigation, sightlines, camera occlusion, access/egress, actor traversal, module-host compatibility, resource/service anchors and target-hardware performance. These proposed profiles are a bounded data baseline, not proof of completed geometry or a production asset.

### 18.11 Proposed semantic room/portal graph templates for all 18 archetypes — PROPOSED

This section defines a stable semantic topology baseline for each of the eighteen building definitions. It uses only the existing 23 room archetypes in §7 and does not add a room type, building type, floor, service or capacity. It is a graph contract for level-design blockout, not final geometry: dimensions, exact transforms, wall openings, collision meshes, navigation and placed instances remain to be authored and tested.

**Graph notation and identity**
- Each row declares one graph definition ID at version 1. Each room token is a stable local room key qualified by the exact building definition/version and placed building instance; the room archetype after the colon must resolve to one of the existing §7 room definitions.
- Each portal token is a stable local portal key connecting the two named room keys. An edge is traversable only if the placed portal exists, its access state allows passage, and collision/navigation/egress validation succeeds.
- The exterior entry/exit is represented as an explicit exterior endpoint, not an extra room archetype. A blocked/locked portal remains in the graph with its access state; it is not deleted or silently rerouted.
- Optional rooms and repeated units are instantiated only when the level brief authors their local keys. An optional node does not imply stock, occupants, loot, service or capacity.
- A graph revision change that changes node/edge meaning requires a definition-version change or a new graph revision. Runtime node names, scene paths, array indices and generated coordinates are not persistent identities.

| Building definition ID | Proposed graph ID / v1 | Required room nodes (stable local key : existing room archetype) | Required portal edges (stable local portal key : endpoint → endpoint) | Graph-specific constraint |
|---|---|---|---|---|
| building.def.residential.starting_home | building.graph.residential.starting_home.v1 | entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage (optional) | entry.main: exterior → entry; entry.living: entry → living; living.kitchen: living → kitchen; living.bedroom: living → bedroom; bedroom.storage: bedroom → storage (optional node/edge) | Single-floor compact graph; storage is optional; no additional sleeping slot without an authored slot record. |
| building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 | entry: room.entry.vestibule; shared: room.lobby.shared; living: room.living; kitchen: room.kitchen; sleep.a: room.bedroom; sleep.b: room.bedroom; storage: room.storage | entry.main: exterior → entry; entry.shared: entry → shared; shared.living: shared → living; shared.kitchen: shared → kitchen; shared.sleep.a: shared → sleep.a; shared.sleep.b: shared → sleep.b; shared.storage: shared → storage | Two bedroom nodes are not automatically two assigned residents or module sleeping slots; preserve a clear shared egress route. |
| building.def.medical.small_center | building.graph.medical.small_center.v1 | entry: room.entry.vestibule; reception: room.reception; consult: room.consultation; treatment.a: room.treatment; treatment.b: room.treatment (optional); med.store: room.medical.storage; service: room.service.passage | entry.main: exterior → entry; entry.reception: entry → reception; reception.consult: reception → consult; reception.treatment.a: reception → treatment.a; treatment.a.treatment.b: treatment.a → treatment.b (optional); reception.med.store: reception → med.store (restricted); reception.service: reception → service | Medical storage access is restricted; treatment nodes grant no staff, medicine or treatment eligibility. |
| building.def.commercial.general_grocery | building.graph.commercial.general_grocery.v1 | entry: room.entry.vestibule; sales: room.sales.floor; counter: room.counter.service; stock: room.stockroom; office: room.back.office (optional) | entry.main: exterior → entry; entry.sales: entry → sales; sales.counter: sales → counter; counter.stock: counter → stock (staff/restricted); stock.office: stock → office (optional/restricted) | Stockroom and office are not public circulation; stock quantity is finite and Economy-owned. |
| building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 | entry: room.entry.vestibule; bay: room.workshop.bay; tools: room.storage; materials: room.stockroom; office: room.back.office; service: room.service.passage | entry.main: exterior → entry; entry.bay: entry → bay; bay.tools: bay → tools; bay.materials: bay → materials; entry.office: entry → office; bay.service: bay → service | Output clearance and tool/material access must be validated; no tools, workers or production capacity are guaranteed. |
| building.def.industrial.warehouse_storage | building.graph.industrial.warehouse_storage.v1 | loading: room.loading.bay; main: room.storage; secondary: room.stockroom; office: room.back.office; service: room.service.passage | loading.main: exterior → loading; loading.storage: loading → main; main.secondary: main → secondary; main.office: main → office (restricted); loading.service: loading → service | Main/secondary storage zones share no implied inventory; each storage ledger/capacity is authored by Economy/Storage. |
| building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 | entry: room.entry.vestibule; control: room.control.room; utility: room.service.passage; storage: room.storage; staff: room.back.office (optional) | entry.main: exterior → entry; entry.control: entry → control; control.utility: control → utility (restricted); utility.storage: utility → storage; control.staff: control → staff (optional/restricted) | One limited utility function only; graph does not imply city-scale network or active service. |
| building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 | entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage; utility: room.laundry.utility (optional); yard: exterior yard endpoint | entry.main: exterior → entry; entry.living: entry → living; living.kitchen: living → kitchen; living.bedroom: living → bedroom; entry.storage: entry → storage; kitchen.yard: kitchen → yard; storage.yard: storage → yard | Yard is an authored exterior site endpoint governed by §10.8; plots, goat and poultry anchors remain separately keyed and capped. |
| building.def.residential.detached_row_houses | building.graph.residential.detached_row_houses.v1 | Per unit: entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage (optional); stair: room.stair.core (optional; upper-floor variant only) | Per unit: entry.main: exterior → entry; entry.living: entry → living; living.kitchen: living → kitchen; living.bedroom: living → bedroom; living.storage: living → storage (optional); entry.stair: entry → stair (optional; upper-floor variant) | Instantiate each unit graph in a unique unit-local namespace; shared party walls do not create cross-unit portals. |
| building.def.residential.small_apartment_block | building.graph.residential.small_apartment_block.v1 | Shared: lobby: room.lobby.shared; corridor: room.corridor.short; stair: room.stair.core; per authored unit: entry: room.entry.vestibule; living: room.living; kitchen: room.kitchen; bedroom: room.bedroom; storage: room.storage (optional) | exterior.main: exterior → lobby; lobby.corridor: lobby → corridor; corridor.stair: corridor → stair; per unit: corridor.unit.entry: corridor → unit.entry; unit.entry.living: unit.entry → unit.living; unit.living.kitchen: unit.living → unit.kitchen; unit.living.bedroom: unit.living → unit.bedroom; unit.entry.storage: unit.entry → unit.storage (optional) | Unit count is authored and bounded by §18.10; no implied occupancy or cross-unit access; two floors maximum. |
| building.def.commercial.local_pharmacy | building.graph.commercial.local_pharmacy.v1 | entry: room.entry.vestibule; sales: room.sales.floor; counter: room.counter.service; med.store: room.medical.storage; back: room.back.office (optional) | entry.main: exterior → entry; entry.sales: entry → sales; sales.counter: sales → counter; counter.med.store: counter → med.store (restricted); med.store.back: med.store → back (optional/restricted) | Medical storage is restricted and stock remains finite; no guaranteed special medicine. |
| building.def.commercial.hardware_general_goods | building.graph.commercial.hardware_general_goods.v1 | entry: room.entry.vestibule; sales: room.sales.floor; counter: room.counter.service; stock: room.stockroom; service: room.service.passage (optional) | entry.main: exterior → entry; entry.sales: entry → sales; sales.counter: sales → counter; counter.stock: counter → stock (restricted); stock.service: stock → service (optional) | No guaranteed rare component; back-of-house access is controlled by Building/Access. |
| building.def.commercial.small_service_office | building.graph.commercial.small_service_office.v1 | entry: room.entry.vestibule; reception: room.reception; office.a: room.back.office; records: room.storage; office.b: room.back.office (optional); corridor: room.corridor.short (optional) | entry.main: exterior → entry; entry.reception: entry → reception; reception.office.a: reception → office.a; office.a.records: office.a → records (restricted); office.a.corridor: office.a → corridor (optional); corridor.office.b: corridor → office.b (optional/restricted) | Records have provenance and access controls; office count remains within §18.10. |
| building.def.industrial.garage_vehicle_repair | building.graph.industrial.garage_vehicle_repair.v1 | entry: room.entry.vestibule; bay: room.workshop.bay; tools: room.storage; parts: room.stockroom; office: room.back.office (optional); yard: exterior service endpoint | entry.main: exterior → entry; entry.bay: entry → bay; bay.tools: bay → tools; bay.parts: bay → parts; entry.office: entry → office (optional); bay.yard: bay → yard | Vehicle approach and bay clearance must be validated; no guaranteed vehicle, tools, parts or repair service. |
| building.def.outskirts.agricultural_shed | building.graph.outskirts.agricultural_shed.v1 | entry: room.entry.vestibule; bay: room.loading.bay; storage: room.storage; work: room.service.passage; office: room.back.office (optional) | entry.main: exterior → entry; entry.bay: entry → bay; bay.storage: bay → storage; bay.work: bay → work; work.office: work → office (optional/restricted) | Small agricultural shed only; no barn complex or animal group implied. |
| building.def.outskirts.roadside_service_stop | building.graph.outskirts.roadside_service_stop.v1 | entry: room.entry.vestibule; public: room.living; service: room.service.passage; stock: room.storage; bay: room.loading.bay (optional) | entry.main: exterior → entry; entry.public: entry → public; public.service: public → service; service.stock: service → stock (restricted); service.bay: service → bay (optional) | No guaranteed fuel, food, repair capability, staff or operating service. |
| building.def.security.small_watch_post | building.graph.security.small_watch_post.v1 | shelter: room.entry.vestibule; post: room.control.room; store: room.storage (optional) | exterior.access: exterior → shelter; shelter.post: shelter → post; post.store: post → store (optional/restricted) | One-floor compact graph; observation anchor in §10.6 requires safe sightline and access/egress; no guard/patrol implied. |
| building.def.industrial.large_shell | building.graph.industrial.large_shell.v1 | shell: room.loading.bay or exterior-only shell; service: room.service.passage (optional limited-access) | exterior.main: exterior → shell; shell.service: shell → service (optional/blocked) | Exterior shell may have no traversable interior; at most one explicitly authored limited-access area, with no implied factory production line. |

**Portal and room graph validation**
- Every declared node and edge must be instantiated in the exact building definition/version before it can be referenced by a module, quest, actor spawn, resource placement or save record.
- Each graph must pass connected-component review for intended public circulation and explicit restricted dead ends; every occupied/treatment/work room must have a valid egress path under the authored access state.
- A portal is an opening/connection identity, not a promise that a door is installed. Door/lock/barricade state is owned by Building/Access; a reinforced gate may only modify an existing portal.
- Repeated room nodes (bedrooms, treatment rooms, apartment units) require distinct stable local keys and explicit instance counts. A repeated archetype label is not an identity.
- **Floor assignment is a placement-time requirement, not implied by the graph template or the §18.10 floor cap.** For every authored multi-floor building instance, its level brief must define stable floor IDs and the §6.2 floor data, assign every instantiated room node to its floor, and record each vertical transition with the exact lower/upper floor IDs, stair/ramp/lift identity, landing/portal keys, walkable elevations and navigation connection. A stair room node by itself is not proof of an inter-floor traversal route. Shared apartment circulation and per-unit room namespaces must be mapped without inferring unit count or floor assignment.
- The v1 semantic JSON currently carries no floor-membership or vertical-transition records. Therefore detached/row-house and apartment templates remain floor-agnostic; a 1–2 or 2-floor profile is only a cap. No multi-floor layout may pass blockout acceptance until the placement/level-brief evidence supplies the mapping above. Single-floor variants remain valid without inventing an upper floor.
- Module anchors in §18.9 must resolve to a declared room/site node or existing portal endpoint in the same building graph. If no compatible node exists, the module is not placeable; do not add an unregistered room to make the module fit.
- The graph templates are Proposed. The level brief/blockout must replace every abstract node/edge with exact local geometry, portal dimensions, collision/navigation data, sightlines, camera occlusion and access/egress tests. No room/portal graph is considered production-complete until those artifacts exist.

### 18.12 Construction-module anchor-to-room-graph binding — PROPOSED

This binding makes the §18.9 candidate host registry resolvable against the §18.11 graph templates. It does not claim that any anchor has been placed in a production blockout. A module is eligible only when its exact building definition/version, placed instance, graph revision, room/portal local key, fixture anchor and clearance have all been authored and validated.

| Module | Exact candidate host definition | Required graph ID / room or portal local key | Fixture/anchor binding | Eligibility note |
|---|---|---|---|---|
| construction.module.def.shelter.sleeping_area | building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 / sleep.a OR sleep.b | fixture.module_anchor.sleeping_area.primary | One module binds to one selected bedroom node and authors exactly two distinct sleeping-slot IDs; never bind the same module to both rooms. |
| construction.module.def.shelter.sleeping_area | building.def.residential.small_apartment_block | building.graph.residential.small_apartment_block.v1 / unit.<stable_unit_key>.bedroom | fixture.module_anchor.sleeping_area.primary qualified by the unit local namespace | Conditional candidate only; the exact unit and bedroom node must exist in the placed graph; apartment-unit capacity and module slots are separately authored. |
| construction.module.def.storage.shelving | building.def.industrial.warehouse_storage | building.graph.industrial.warehouse_storage.v1 / main OR secondary | fixture.module_anchor.storage.shelving.primary | One shelving instance per unique anchor; Economy authors capacity/category limits and access. |
| construction.module.def.storage.shelving | building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 / tools OR materials | fixture.module_anchor.storage.shelving.primary | Storage capability is limited to the selected authored room; do not duplicate the stock ledger. |
| construction.module.def.storage.shelving | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / storage | fixture.module_anchor.storage.shelving.primary | Compact farmstead storage only; no extra warehouse capacity implied. |
| construction.module.def.utility.water_storage | building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 / utility | fixture.module_anchor.utility.water_storage.primary | Requires source/delivery route, containment and structural support; module adds empty capacity only. |
| construction.module.def.utility.water_storage | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / yard OR storage | fixture.module_anchor.utility.water_storage.primary | Yard placement requires a contained exterior footprint; indoor storage requires authored load-bearing clearance. |
| construction.module.def.utility.water_storage | building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 / storage | fixture.module_anchor.utility.water_storage.primary | Conditional only; storage room must be separately approved for water containment/load and access. |
| construction.module.def.utility.water_treatment | building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 / utility | fixture.module_anchor.utility.water_treatment.primary | Requires untreated-water source and separate food/water processing work surface; utility room alone is not the processing surface. |
| construction.module.def.utility.water_treatment | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / kitchen | fixture.module_anchor.utility.water_treatment.primary | Conditional only; kitchen requires explicit processing surface, untreated-water source, safe heat and output clearance. |
| construction.module.def.medical.treatment_station | building.def.medical.small_center | building.graph.medical.small_center.v1 / treatment.a OR treatment.b | fixture.module_anchor.medical.treatment_station.primary | One module instance occupies one treatment node and creates one concurrent job position only. |
| construction.module.def.workshop.workbench | building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 / bay | fixture.module_anchor.workshop.workbench.primary | Requires tool access and output clearance inside the bay. |
| construction.module.def.workshop.workbench | building.def.industrial.garage_vehicle_repair | building.graph.industrial.garage_vehicle_repair.v1 / bay | fixture.module_anchor.workshop.workbench.primary | Conditional until the garage brief/blockout exists; preserve vehicle approach and service-bay clearance. |
| construction.module.def.food.processing_station | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / kitchen | fixture.module_anchor.food.processing.primary | Requires safe-water, fuel, supported recipe and destination capacity; does not imply stock. |
| construction.module.def.food.processing_station | building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 / kitchen | fixture.module_anchor.food.processing.primary | Conditional communal surface; must not obstruct the shared circulation/egress graph. |
| construction.module.def.agriculture.garden_plot | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / exterior yard endpoint | fixture.garden_plot.primary OR fixture.garden_plot.secondary | Existing §10.8 keys remain authoritative; maximum two plot-equivalents for this host. |
| construction.module.def.husbandry.poultry_pen | building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 / exterior yard endpoint | fixture.husbandry.poultry_pen_anchor | Existing §10.8 key remains authoritative; one poultry group; containment and safe separation from goat enclosure required. |
| construction.module.def.defense.barrier_segment | Any of the 18 active archetypes only where a level brief authors a perimeter boundary | Exact authored exterior perimeter segment key; no interior room key is inferred | fixture.module_anchor.defense.barrier_segment.<stable_local_key> | No default host or free perimeter placement. Structural support and required access/egress must pass. |
| construction.module.def.defense.reinforced_gate | Any active archetype/site with a compatible authored portal | Reuse the exact existing portal local key in that building's §18.11 graph instance | No module-owned portal anchor; module references the existing portal identity | Gate cannot create, duplicate, rename or move the portal. |
| construction.module.def.defense.observation_point | building.def.security.small_watch_post | building.graph.security.small_watch_post.v1 / post | fixture.observation.primary | Requires authored sightline, stable access and safe egress; no observer, guard or patrol is created. |

**Resolver binding requirements**
- The host tuple consists of building_definition_id, building_definition_version, building_instance_id, graph_id, graph_version, room_or_portal_local_key, fixture_anchor_key, module_definition_id and module_definition_version. Exterior-site modules use the authored site/perimeter endpoint identity instead of a room node.
- For conditional candidates, the module definition's compatible-host set is not enough: the level brief must mark the specific graph node/portal as module-compatible and provide the exact anchor footprint, collision, structural support, clearance and capacity.
- A room graph edge is not a fixture anchor. A portal-bound gate references an existing portal; a room-bound module references a fixture anchor within one room node; an exterior module references an authored site/perimeter endpoint.
- If a graph node or portal is optional and absent from the placed instance, its dependent module is unavailable. The resolver must fail closed before material reservation.
- All bindings remain Proposed. The table resolves semantic IDs and owner boundaries only; no placed anchor, exact transform, footprint mesh, collision/navigation result or runtime placement permission is claimed.



### 18.13 Placed-anchor geometry and instance evidence contract — PROPOSED

Sections 18.9–18.12 establish semantic host, local-key, graph and module-binding identity. This section defines the minimum authored data required before those semantic bindings can become placed, implementation-ready anchors. It deliberately does **not** invent coordinates, transforms, collision dimensions, capacity counts or geometry that are not present in an approved level blockout.

**Identity and coordinate-frame rules**
- A semantic `fixture_anchor_key` is a definition-level local key. A placed anchor is a distinct world-scoped instance bound to the exact `building_definition_id`, `building_definition_version`, `building_instance_id`, `graph_id`, `graph_version`, `room_or_portal_local_key`, and anchor key. The same text key in another building instance is not the same placed anchor.
- Every level brief must declare a stable `coordinate_frame_id`, its origin semantics, axis mapping, handedness, unit, rotation representation/order and parent-frame reference. The frame convention must be explicit and consistent within the building instance; it must not be inferred from the engine, scene hierarchy, asset pivot or world orientation.
- Geometry dimensions use metres, consistent with §18.10. Exact local position, rotation, footprint vertices/dimensions, vertical envelope and clearance envelope are authored from the approved blockout. Nominal §18.10 envelopes are upper-bound planning references, not substitutes for these values.
- Stable identity must never be derived from coordinates, transforms, array order, scene-node names, generated indices or placement order. A geometry-only move may retain identity only when semantic meaning and compatibility are unchanged; changing anchor meaning, room/portal association or compatibility requires a new local key or definition revision and an explicit compatibility disposition.
- A reinforced gate references an existing portal identity and access-state owner; it has no independent portal transform or module-owned portal key. Exterior modules reference an authored site/perimeter endpoint. Neither may synthesize a new graph edge.

**Minimum placed-anchor record**
Each placed fixture/site anchor record must contain the following fields, with unresolved values represented explicitly rather than guessed:

| Field | Required content | Owner / authority |
|---|---|---|
| `anchor_instance_id` | Stable world-scoped placed-anchor identity; never coordinate-derived | World/Building |
| `building_definition_id`, `building_definition_version`, `building_instance_id` | Exact host definition and placed instance | World/Building |
| `graph_id`, `graph_version`, `room_or_portal_local_key` | Exact §18.11 graph revision and existing local node/portal/site endpoint | World/Building |
| `fixture_anchor_key`, `anchor_kind` | Exact §18.9/§18.12 semantic key and room-fixture, portal-reference, exterior-site or perimeter kind | World/Building |
| `coordinate_frame_id`, `origin_semantics`, `axis_mapping`, `handedness`, `unit` | Declared building-local frame; unit is metres | Level Design / World |
| `local_transform.position_m`, `local_transform.rotation` | Authored local position and orientation; scale is explicit when not identity | Level Design |
| `footprint.shape`, `footprint.geometry`, `vertical_envelope_m` | Authored footprint shape/vertices or dimensions and occupied vertical envelope | Level Design / Technical Art |
| `clearance_envelope` | Required service, interaction, maintenance and actor clearance around the full footprint | Level Design |
| `support_surface_ref`, `structural_load_limit` | Exact supporting surface and verified load limit where relevant; otherwise reasoned N/A | World/Building / Level Design |
| `collision_profile_ref`, `navigation_profile_ref` | Resolved collision and traversability profiles, including no-blocking/clearance behavior | Physics / Navigation |
| `access_egress_test_ref`, `sightline_camera_review_ref` | Evidence for access, safe egress, actor traversal, sightline and camera readability | Level Design / QA |
| `compatible_module_definition_ids` | Explicit allowlist; empty means no module can be installed | Construction / Building |
| `capacity_instance_refs` | References to separately authored capacity/slot records; never a bare inferred number | Owning service domain |
| `evidence_refs`, `status`, `unknown_owner`, `acceptance_case_ids` | Source blockout/asset revision, validation state, owner for every UNKNOWN and required QA cases | Level Design / QA |

**State vocabulary**
- `EVIDENCE_NOT_LINKED`: the GDD registry has no inspectable blockout/placed-instance artifact reference. This does not assert that no external work exists.
- `AUTHORED_UNVALIDATED`: a versioned artifact and exact values exist, but one or more required geometry or traversal checks have not passed.
- `VALIDATED_BLOCKOUT`: all required geometry, collision, navigation, support, access/egress and camera checks pass for the cited artifact revision.
- `BLOCKED`: a named acceptance check fails; the stable rejection reason and responsible owner are recorded.
- `NOT_APPLICABLE`: a field is genuinely inapplicable and includes a reason; it must not be used to conceal missing evidence.

`UNKNOWN` is a field value, not a passing state. Every UNKNOWN must name its owner, the evidence required to resolve it and the acceptance case that will verify it. Zero, empty string, identity transform and nominal §18.10 dimensions must not be used as silent stand-ins for unknown geometry.

**Per-archetype evidence ledger**

The following ledger binds every active building definition to its graph template and records the current GDD evidence state. `EVIDENCE_NOT_LINKED` means no verifiable placed-geometry/anchor evidence reference is registered in this catalog as of this revision; semantic graph and module-key definitions in §§18.9–18.12 remain Proposed.

| Building definition ID | Graph ID / version | Placed graph instance | Exact transforms / anchor footprints | Capacity instances | Geometry and traversal evidence |
|---|---|---|---|---|---|
| building.def.residential.starting_home | building.graph.residential.starting_home.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.residential.community_shelter | building.graph.residential.community_shelter.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.medical.small_center | building.graph.medical.small_center.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.general_grocery | building.graph.commercial.general_grocery.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.main_workshop | building.graph.industrial.main_workshop.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.warehouse_storage | building.graph.industrial.warehouse_storage.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.municipal_utility | building.graph.industrial.municipal_utility.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.outskirts.small_farmstead | building.graph.outskirts.small_farmstead.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.residential.detached_row_houses | building.graph.residential.detached_row_houses.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.residential.small_apartment_block | building.graph.residential.small_apartment_block.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.local_pharmacy | building.graph.commercial.local_pharmacy.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.hardware_general_goods | building.graph.commercial.hardware_general_goods.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.commercial.small_service_office | building.graph.commercial.small_service_office.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.garage_vehicle_repair | building.graph.industrial.garage_vehicle_repair.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.outskirts.agricultural_shed | building.graph.outskirts.agricultural_shed.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.outskirts.roadside_service_stop | building.graph.outskirts.roadside_service_stop.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.security.small_watch_post | building.graph.security.small_watch_post.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |
| building.def.industrial.large_shell | building.graph.industrial.large_shell.v1 | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED | EVIDENCE_NOT_LINKED |

**Capacity and module-instance separation**
- A module anchor grants eligibility only. A placed module requires a separate stable `module_instance_id`, exact definition/version, validated anchor reference, accepted construction transaction and owner-domain operational state.
- Sleeping slots, treatment positions, work-order positions, storage limits, vehicle bays, crop plots, animal enclosures and utility throughput are separate capacity instances with stable IDs, units, limits, access rules and owner references. The number of rooms, anchors or modules does not itself create capacity.
- A capacity record must identify its owning domain and the exact physical anchor/module instance that hosts it. Duplicate capacity references, duplicate stock ledgers and inferred slots are rejected. Absence of a valid capacity record means zero available capacity.
- Building/World owns building identity, graph placement, authored anchors and structural support; Construction owns placed-module lifecycle and installation state; each service domain owns its operational capacity and output; QA owns acceptance evidence. The ownership matrix remains controlling if a conflict is found.

**Acceptance gate for each archetype**
1. The placed building instance resolves to one active definition/version and one graph revision.
2. Every required room and portal key is instantiated exactly once; optional/repeated nodes have explicit instance keys and counts.
3. Every module-compatible anchor resolves to a unique local key, exact transform, footprint and clearance in the declared coordinate frame.
4. Collision, navigation, structural support, actor traversal, portal access, camera/sightline and safe egress checks pass; no anchor blocks a required route.
5. Every non-zero capacity is backed by an owner-scoped capacity instance; all absent/unsupported capacities resolve to zero.
6. The artifact revision, evidence links, test IDs, unresolved UNKNOWNs and owner dispositions are recorded. A changed blockout revision invalidates prior evidence until rechecked.

**Current disposition:** this section closes the missing *authoring and evidence contract* for placed anchors; it does not close the production geometry/evidence gap. All eighteen rows remain `EVIDENCE_NOT_LINKED` until actual artifact references and acceptance results are added. No coordinates, module placements, capacity quantities, new building types, new modules or MVP features are introduced. All proposed fields remain subject to domain-owner and Product Owner review.

**End of document.**


### 18.14 Proposed machine-readable graph and module-binding export

The companion `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json` exports the semantic topology and candidate bindings already defined in §§18.9, 18.11 and 18.12. It contains:
- exactly 18 building graph records, each keyed by the existing building definition ID and versioned graph ID;
- typed room/site endpoint nodes with stable local keys, existing room-archetype references, optionality and multiplicity scope;
- typed portal edges with stable local portal keys, endpoint expressions, optional/restricted status and repeated-unit qualification;
- exactly 20 candidate module-to-host/graph/local-key/fixture-anchor binding records, including conditional and authored-site/perimeter/portal cases;
- the source table expressions for traceability.

**Repeated-unit identity:** nodes/portals marked PER_UNIT or PER_AUTHORED_UNIT use the explicit placeholder expression `unit.<stable_unit_key>.<local_key>`. This is a namespace rule, not a generated unit ID. A level brief must author the actual stable unit key. Shared nodes such as an apartment-block lobby/corridor remain unqualified; per-unit endpoints resolve only within the corresponding unit namespace.

**Validation:** the focused checker compares the 18 exported graph/building IDs and source node/edge expressions to §18.11, checks all room-archetype references against the 23-room grammar, validates portal endpoints against declared local keys, and compares all 20 exported binding records with §18.12 source rows. It checks module/host/graph references and local-key resolution. Read-only structural validation of the current export found 18 graphs, 20 bindings and no unresolved room, endpoint, host, graph or binding-key reference.

**Evidence boundary:** this is semantic graph/anchor identity only. It does not provide placed building instances, exact transforms, coordinates, room dimensions, portal dimensions, collision/navigation meshes, access/egress test evidence, sightlines, camera reviews, capacity instances or runtime placement permission. All bindings remain Proposed and fail closed until exact placed-anchor evidence under §18.13 exists. No new room archetype, building archetype, module, anchor permission or MVP feature is introduced.

### 10.24 Cross-archetype blockout acceptance protocol — Proposed

This protocol is the minimum evidence gate for a greybox/blockout review of any of the 18 building definitions. It does not approve geometry or expand MVP. A reviewer records PASS / FAIL / NOT APPLICABLE plus a screenshot, graph/scene reference or reproducible test note for every applicable check.

#### A. Graph and traversal integrity
1. Instantiate the exact definition/version and stable local keys; resolve every repeated-unit placeholder to a unique authored unit key before evaluating endpoints.
2. Confirm every mandatory traversable room has an intentional portal path from an exterior entry or a documented one-way transition. Optional rooms must either have a valid portal when instantiated or be explicitly designated non-traversable data/anchor nodes; an isolated ROOM_NODE is not silently accepted as a room.
3. For every permitted optional-node combination, verify endpoint resolution, no dangling portal, no duplicate local key and no unintended cross-unit link.
4. Walk every authored room and portal in both directions where the transition is intended to be bidirectional. Confirm a valid return route to exterior; any intentional one-way transition must be signposted and separately approved.
5. Verify all exterior-to-interior access points against the building's portal envelope. Internal room links, windows and yard/site endpoints are not counted as exterior portals.
6. Confirm door states (open, closed-unlocked, closed-locked, blocked, damaged/destroyed where supported) keep visual state, authoritative access state, collision and navigation consistent.
7. Validate player, zombie and survivor navigation profiles separately. No actor may pass through a closed/blocked portal unless its movement rules explicitly permit it.

#### B. Player and threat route quality
1. Test at least one direct entry-to-objective route, one retreat-to-exterior route and every authored branch/optional route.
2. Test a hostile approach from each legal zombie entry portal and from each connected exterior approach. Zombies may use only authored door/portal routes; **zombies never enter through windows**, including open, broken or ground-level windows.
3. Record dead ends, choke points, narrow doorways, door-swing conflicts, actor bottlenecks, blind corners and places where furniture/fixtures can trap the player. A dead end is not automatically a failure, but must have a deliberate risk/reward and a viable escape or clearly authored one-way condition.
4. Test player and zombie traversal with doors open, closed, locked and blocked. Validate that a door does not create a navigation bypass or leave a stale path.
5. For stairs/floors, validate landing-to-landing connectivity, floor identity, vertical clearance and return path. A stair node alone does not prove an upper floor exists or is traversable.
6. Test egress under the most restrictive authored state (for example, a locked restricted room, a closed main door or a blocked optional branch). Required player access must not depend on an unapproved destructible wall.

#### C. Camera, visibility and spatial readability
1. Validate the complete approved camera rotation range and supported zoom distances, not one showcase angle.
2. At every entry, threshold, stair landing and major interaction anchor, verify player silhouette, immediate threat, portal destination and interaction target remain legible.
3. Check roof/wall/partition/prop occlusion using the smallest useful semantic occluder group. Fading must not change collision, navigation, line of sight or sound propagation, and must not reveal unrelated undiscovered rooms.
4. Check doorway transitions for opacity flicker, sudden exposure, hidden actors and interaction prompts that jump between adjacent fixtures.
5. Verify furniture, shelves, racks, vehicles and equipment preserve the required navigation width and do not create camera traps or hide a threat that is otherwise within legitimate player awareness.

#### D. Content, state and persistence
1. Confirm every searchable fixture has an owning container/loot record, stable identity, valid approach anchor and persistence policy. Repeated searches must not duplicate contents.
2. Confirm restricted spaces have an explicit access rule and readable feedback; do not add arbitrary locks solely to create difficulty.
3. Confirm stock, occupants, services, beds, vehicle repair, utility output and medical treatment are not implied by room presence alone. Each requires its owning system's explicit state/record.
4. Verify destruction only changes explicitly destructible components and updates visual, collision, navigation, sound and persistence together. No global collapse or unbounded debris is implied.
5. Verify save/restore preserves building definition/version, room and portal identities, door/access states and persistent fixture/container state without changing the authored graph.

#### E. Blockout evidence package
For each accepted building variant, attach: (i) top-down room/portal diagram with stable keys; (ii) floor/height map where multi-floor; (iii) exterior portal schedule; (iv) player and zombie route traces; (v) camera screenshots at representative obstruction cases; (vi) collision/navigation validation notes; (vii) optional-node variant list; and (viii) unresolved issue list. No exact dimensions or performance claim is accepted without measured blockout/runtime evidence.

### 10.25 Per-archetype risk and acceptance focus — Proposed

| Building | Primary route / egress risk to test | Zombie / encounter route focus | Camera / occlusion focus | Blockout acceptance blocker |
|---|---|---|---|---|
| Starting home | Entry-to-living retreat; bedroom/storage branches must not trap player | One legal exterior door approach; no window ingress | Living/bedroom partitions and roof fade at entry | Safehouse route and required exit remain traversable |
| Community shelter | Shared hub must retain readable routes to every branch and exterior | Multiple branches from hub must not become unavoidable blind ambush pockets | Shared-hub visibility without exposing unrelated sleeping rooms | Missing optional treatment/service node remains unimplemented; existing six branches validated |
| Medical small center | Reception branching must preserve access/egress to consult, treatment and storage | Restricted treatment/storage thresholds and approach visibility | Reception occlusion, treatment-room privacy and counter/fixture overlap | Validate all treatment branches and explicit access states; no service assumed |
| General grocery | Entry-sales-counter-stock route; delivery access only if separately authored | Shelf aisles must not create AI traps or invisible approach lanes | Shelf-height occlusion and player silhouette between aisles | Continuous public route plus valid restricted stock access |
| Main workshop | Bay must connect to tools/materials/service/office without blocking exit | Large bay sightlines and restricted service approach | Vehicle/tool prop occlusion around work anchors | Work envelope and pedestrian egress both remain clear |
| Warehouse storage | Loading-to-storage return route; separate pedestrian path from handling area | Long aisle segmentation and side-branch threat visibility | Rack/stack occlusion and distant threat readability | Aisle navigation, office restriction and handling clearance verified |
| Municipal utility | Entry-control-utility-storage return path; apparatus cannot block egress | Restricted utility approach and one-way dead-end risk | Control interaction visible without revealing all restricted contents | Resolve utility node's service-passage semantic mismatch before acceptance |
| Small farmstead | House-to-yard links; utility-room candidate is excluded from the v1 placed instance | Yard approach and outbuilding exposure; no implied safe zone | Roof/yard transition and interior-to-exterior camera continuity | Keep the isolated optional utility candidate uninstantiated; reconsider only through a versioned graph revision with authored portal and stable key |
| Detached/row unit | Entry retreat; upper-floor stair and optional storage branches | Party walls prevent cross-unit navigation; threats use only authored exterior access | Tight domestic partitions and stair/landing camera | Test detached and row variants, unit identity and floor mapping |
| Small apartment block | Shared lobby/corridor/stair and every unit entry; floor return route | Shared-core chokepoints and unit-door approaches | Stairwell/floor visibility and unit doorway readability | Resolve symbolic per-unit endpoints for each stable unit key; validate all instantiated units |
| Local pharmacy | Public route terminates at counter; restricted medical storage remains reachable only by authored access | Counter approach and restricted threshold, without guaranteed special loot | Counter/display occlusion and storage doorway visibility | No accidental treatment interaction; stock access and persistence valid |
| Hardware/general goods | Customer aisle route and restricted stock egress | Heavy goods/shelves cannot create impassable AI lanes | Low fixture occlusion and readable counter approach | Optional service node's functional role defined before instantiation |
| Small service office | Reception-to-exterior egress; optional corridor/office pair must not create pocket | Short sightlines; records room access and exit legibility | Filing cabinets/partitions cannot hide player or interaction target | Optional corridor and office must be instantiated as a coherent connected pair |
| Garage/vehicle repair | Pedestrian egress independent of vehicle bay-to-yard route | Yard approach and vehicle-shell concealment | Vehicle/equipment occlusion around bay and yard threshold | Yard remains exterior endpoint; vehicle clearance only after actual vehicle workflow is authored |
| Agricultural shed | Entry-to-bay/storage/work route and safe exterior retreat | Exposed work apron; storage aisles and bay approach | Roof/large opening transition and deep storage occlusion | Work node role/archetype and loading-vs-storage functional split resolved |
| Roadside service stop | Public-to-service-to-stock route; secondary exterior portal only if explicitly added | Exposed approach, optional bay and retreat alternatives | Long exterior sightlines balanced with interior cover | Service/stock role and optional bay clearance resolved |
| Small watch post | Shelter-to-post-to-exterior retreat; optional store reachable | Observation approach must not create a fortified kill-box | Validated observation cone with player/threat silhouette readability | Decide combined vs separate shelter/post area and test egress |
| Large industrial shell | Exterior-only variant has no interior route; limited variant has one explicit access/return route | Perimeter approach and limited-access threshold | Large mass occlusion around approach and retreat | Settle shell-envelope vs traversable loading-bay representation before any interior navigation |

This table is a risk-based test focus, not a statement that any route, camera result, collision mesh or blockout has already passed. Each row becomes testable only after the relevant variant is actually authored.

### 10.26 Dimensional authoring and clearance contract — Proposed

**Numeric proposal boundary:** the initial values in §11 of the actor-profile contract are prototype hypotheses only. They do not authorize final door, corridor, room, stair, ceiling or exterior dimensions. Apply the §10.26 derivation only after the actor profile and traversal tests pass.
**Actor-profile authority:** derive actor dimensions and movement limits from `ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md` and the versioned profiles owned by Player/Movement, Zombie AI, NPC/Movement and Camera/Presentation. That contract now contains an initial numeric tuning hypothesis in §11, but every such value is explicitly **PROPOSED / NOT CANON**; no approved actor or camera profile exists yet.

This section defines how building dimensions are to be derived and measured. It deliberately does not assign unsupported metre values: the authoritative player, zombie and survivor collision envelopes, movement capabilities and approved camera limits must be available before numeric dimensions can be frozen. All formulas below are design constraints for blockout, not measured or runtime-validated values.

#### A. Measurement basis

Before a building blockout receives numeric dimensions, its authoring package must reference:
- player standing and crouched collision envelopes, including effective horizontal diameter and vertical height;
- every zombie movement profile used by the encounter, including any damage-impaired profile that changes traversal;
- survivor collision envelope where survivors can enter the building;
- maximum supported step-up, slope/grade, turning/avoidance envelope, movement speed, acceleration and braking capability for each applicable actor;
- the approved camera rotation and zoom/distance range;
- the unit and coordinate-frame contract from §18.13.

Use the largest applicable actor envelope for shared traversal unless a narrower profile is explicitly supported and tested. Visual mesh bounds are not a substitute for collision dimensions.

#### B. Required clearances and derived dimensions

Let Dmax be the largest horizontal collision diameter of actors expected to use a route; Hmax their largest required vertical clearance; M the authored per-side safety margin for collision tolerance, animation and local avoidance. These are measured from the owning actor/navigation specifications, not guessed from character artwork.

| Dimension | Derivation / acceptance rule | Measurement method |
|---|---|---|
| Single-actor doorway clear width | At least Dmax + 2M; increase if the door leaf, frame, handle, access state or approach angle reduces the effective opening | Narrowest unobstructed width between collision boundaries with door fully open |
| Door clear height | At least Hmax plus the approved vertical safety margin | Finished floor to lowest frame/beam/fixture obstruction |
| Single-file corridor width | At least Dmax + 2M at every pinch point; local avoidance must not push actors through walls | Narrowest continuous walkable width, including corners and prop projections |
| Two-actor passing zone | At least the sum of both actors' effective diameters, side margins and the required separation distance | Validate opposing traversal with the actual player and zombie/survivor profiles |
| Turning / junction envelope | Must contain the actor's swept collision envelope plus turning and avoidance margin; do not infer feasibility from corridor width alone | Sweep the largest applicable actor through the tightest authored turn at supported movement states |
| Interaction approach | Preserve the interaction anchor's required approach envelope without overlapping the mandatory egress route | Measure from final collision boundaries, not decorative mesh bounds |
| Room usable area | Must fit the functional fixture footprints, their access/interaction envelopes and at least one continuous required circulation route | Overlay fixture, interaction and navigation envelopes in the same coordinate frame |
| Door-to-corner / door-to-door spacing | Must permit approach, stopping, turning and door interaction without collision or overlapping access states | Derive from actor speed, braking/turning capability and door interaction envelope; test the tightest case |
| Ceiling / vertical clearance | At least Hmax plus vertical safety margin over every walkable route and interaction position | Check beams, lamps, signs, pipes, stairs and roof structure against actor envelope |
| Floor-to-floor transition | Elevation, stair/ramp geometry and landing dimensions must be within the owning actor traversal limits; every transition has explicit navigation connectivity | Measure rise, run, clear width, landing envelope and elevation continuity; test ascent and descent |
| Threshold / step | Must not exceed the applicable actor's approved step-up capability; otherwise author a valid ramp or explicit traversal transition | Measure the finished collision step, not visual trim |
| Exterior approach / retreat | Must preserve the route width and turning envelope through the entry and into the exterior approach; do not let yard props consume the only egress | Sweep actor envelopes from interior to the authored exterior route |

The formulae define minimum design logic, not a universal door standard. M, passing separation, interaction reach and turning envelope remain owner-controlled parameters and must be versioned with the relevant movement/collision profile.

#### C. Door spacing, room proportions and circulation

- Place doors from the actual room graph and functional adjacency, not from a symmetric façade grid. The graph determines which spaces connect; the blockout determines whether the connection is physically usable.
- Avoid placing two door leaves so their open collision envelopes overlap in a way that blocks either route or interaction.
- A doorway opening directly onto a corner must provide enough approach distance for the largest intended actor to align, stop and turn without scraping or becoming stuck.
- Main circulation must remain continuous with required doors in their most restrictive authored state. Optional rooms may be omitted; they must not be required for egress unless the graph explicitly says so.
- Storage, shelves, workbenches, beds, counters, vehicles and animal enclosures must be placed outside required actor and interaction envelopes. A nominal room footprint is not accepted if fixtures consume its only traversable width.
- A room may be compact, but its functional fixtures must remain usable without collision overlap, forced clipping or an accidental one-way trap.

#### D. Floor, stair and roof rules

- Floor elevation is explicit per stable floor ID. Do not infer floor count or height from a stair-room archetype alone.
- Each stair must connect two authored floor/landing endpoints. A stair node without a destination floor is not a valid traversable stair.
- Landing clear width and depth must contain the actor's swept turning envelope and keep the stair portal unobstructed.
- Headroom must be checked along the full stair slope and at both landings, including beams and ceiling transitions.
- A roof/upper-floor camera fade does not remove the floor or alter collision/navigation. Multi-floor geometry remains physically and navigationally explicit.
- No numerical stair rise/run, floor-to-floor height, ceiling height or ramp slope is canonized here; these depend on the approved actor movement envelope and must be validated together.

#### E. Blockout dimensional evidence

Every building variant submitted for acceptance must include:
1. A dimensioned plan with room clear dimensions, portal clear widths/heights and the narrowest circulation pinch points.
2. A section/elevation showing floor elevations, ceiling/headroom, stairs/ramps and vertical obstructions.
3. A collision-envelope overlay for the largest applicable player, zombie and survivor profiles.
4. Door leaf/open-state sweeps and door-to-corner/door-to-door approach checks.
5. Fixture and interaction-envelope overlays proving that props do not consume required egress.
6. Route traces for direct traversal, retreat and the tightest turn/threshold, including relevant door states.
7. A version reference to the actor movement/collision profiles and camera limits used to derive the dimensions.

**Numeric-value status:** no metre values, capsule dimensions, door standards, stair rise/run, corridor widths or floor heights are approved by this section. The first dimensional baseline must be authored only after the owning character/movement specifications provide the missing envelopes and capabilities. Record all chosen values as Proposed until tested in a versioned blockout. Do not claim 40–50 FPS, collision validity, navigation success or camera readability from a dimension table alone.



### 10.27 Provisional dimensional envelope schedule — PROPOSED / NOT CANON

**Purpose and boundary:** translate the actor contract's initial §11 collision-radius hypotheses into a reproducible first blockout sensitivity schedule. This is a calculation aid, not a building standard, approved actor profile, final door/corridor dimension, or runtime result. It does not supersede §10.26's profile ownership, evidence package or numeric-freeze gate.

#### A. Inputs and calculation rules

The schedule uses only the §11.1 candidate standing horizontal radii:
- Player: 0.34 m radius, therefore 0.68 m candidate diameter.
- Functional zombie: 0.36 m radius, therefore 0.72 m candidate diameter.
- Survivor NPC: 0.34 m radius, therefore 0.68 m candidate diameter.

For sensitivity planning only, evaluate a per-side clearance margin **M** at 0.05 m, 0.075 m and 0.10 m. For two-actor side-by-side passing, use a provisional separation variable **S = 0.10 m** as one test point; it is not an approved avoidance distance. The formulas are:
- Single actor: **W = D + 2M**.
- Two actors passing: **W = D1 + D2 + S + 2M**.

The margins and S are deliberately introduced as test variables because neither is approved by the actor contract. Re-run the schedule if the profile owner changes any radius, posture, tolerance or separation assumption. These calculations assume horizontal circular envelopes in a straight, level passage; they do not prove turning, diagonal entry, door-leaf clearance, avoidance, slope, stair or interaction feasibility.

#### B. Calculated straight-passage sensitivity schedule

| Test envelope | M = 0.05 m | M = 0.075 m | M = 0.10 m | Interpretation |
|---|---:|---:|---:|---|
| Player alone (D = 0.68 m) | 0.78 m | 0.83 m | 0.88 m | Candidate straight clear width only |
| Functional zombie alone (D = 0.72 m) | 0.82 m | 0.87 m | 0.92 m | Largest current candidate single-actor envelope |
| Survivor alone (D = 0.68 m) | 0.78 m | 0.83 m | 0.88 m | Candidate straight clear width only |
| Player + zombie passing (D1 + D2 = 1.40 m; S = 0.10 m) | 1.60 m | 1.65 m | 1.70 m | Opposing traffic test fixture |
| Player + survivor passing (D1 + D2 = 1.36 m; S = 0.10 m) | 1.56 m | 1.61 m | 1.66 m | Shared-route test fixture |
| Zombie + survivor passing (D1 + D2 = 1.40 m; S = 0.10 m) | 1.60 m | 1.65 m | 1.70 m | Shared-route test fixture |

Values are rounded to the nearest 0.01 m and are direct arithmetic from the stated candidate inputs. They are not recommended final widths. A nominal opening must be wider whenever the door frame/leaf, handle, wall returns, approach angle, collision implementation, local avoidance or required interaction envelope reduces usable clearance. A passing-width calculation must not be used to imply that the MVP requires simultaneous NPC traffic.

#### C. Blockout test classes and required evidence

| Test ID | Route / spatial class | Minimum setup | Acceptance evidence (not presumed passed) |
|---|---|---|---|
| BLD-CLR-001 | Single-actor doorway and corridor | Largest applicable profile; narrowest portal and pinch point | Measured effective clear width/height, collision overlay, traversal both directions |
| BLD-CLR-002 | Player–zombie opposing passage | Both candidate profiles; straight and offset approach | Repeated opposing trials, contact/deadlock count, minimum separation and route trace |
| BLD-CLR-003 | Player–survivor shared passage | Only where survivor traffic is authored | Same evidence fields as the preceding opposing-passage test; record whether passing is actually required by the design |
| BLD-CLR-004 | Tight turn / door-to-corner | Largest applicable profile; 90-degree turn and door approach | Swept-envelope overlay, approach/stop/turn trace, no trapping or wall penetration |
| BLD-CLR-005 | Door leaf and adjacent portal interaction | Two nearby doors in restrictive/open states | Door-leaf collision sweeps, interaction reach, no overlapping access states |
| BLD-CLR-006 | Fixture interaction and mandatory egress | Room's functional fixtures and interaction anchors | Fixture/access overlay plus continuous egress trace; no fixture blocks required exit |
| BLD-CLR-007 | Threshold / ramp / stair landing | Profile-specific step and slope limits | Measured rise/run/grade, landing and headroom sections, ascent/descent/turn evidence |
| BLD-CLR-008 | Exterior approach and retreat | Interior threshold, exterior approach, yard props and relevant door states | Continuous route trace with no prop-created pinch point or one-way trap |
| BLD-CLR-009 | Camera readability in constrained interior | Supported camera rotation/distance range once owned | Recorded view sweep showing player, threat, portal and interaction remain locatable; no collision inference |

For every applicable test, record: building graph ID and placed-variant ID; stable room/portal IDs; actor profile ID/version and posture; door state; blockout revision; measured clear dimensions; margin and separation inputs; route direction; camera configuration where relevant; engine/build hash; test date; pass/fail/not-run; evidence link; defect ID and owner. Mark a test **NOT APPLICABLE** only with a reason tied to the actual authored route/traffic model.

#### D. Interpretation and freeze gates

1. Use the table to select a small, representative blockout test set; do not multiply every actor, margin and geometry endpoint into an unbounded test matrix.
2. Test the largest applicable actor first for single-file routes, then test only the opposing traffic pairs that the building's authored use actually requires.
3. A straight-passage pass does not establish a turn, door approach, interaction, stair, camera or retreat pass. Those remain separate tests.
4. If a route fails, first identify which assumption failed (actor radius, margin, separation, door leaf, turning envelope, approach length, fixture access or navigation). Do not silently shrink collision profiles or enlarge every room to mask the cause.
5. Keep each candidate dimension Proposed until the owner approves the profile and the versioned blockout passes the applicable §10.26 and §10.27 evidence gates. Product Owner approval remains necessary for any change to product scope or established Canon.

**Status:** all figures in this section are calculated prototype test envelopes only. No building dimensions, actor profiles, route requirements, simultaneous traffic requirement, graph topology, MVP inclusion, collision validity, navigation result, camera result or performance result is approved or claimed.


### 10.28 Eighteen-archetype graph and blockout readiness audit — Proposed

The detailed per-archetype review is maintained in `BUILDING_ARCHETYPE_BLOCKOUT_READINESS_AUDIT.md`. It audits all 18 proposed version-1 graph definitions against their level briefs, graph topology, optional-node pairing, site endpoints, route/egress, camera risks and cross-system ownership.

Key authoring controls:
- The proposed catalog has 18 unique graph IDs and one explicit world-exterior ingress edge per graph. Farmstead and garage additionally expose a yard/site endpoint; those endpoints are not interior rooms.
- Static topology review confirms all 18/18 mandatory graph topologies are connected after symbolic per-unit resolution. At the full candidate-node level, 17/18 templates have every declared node connected; the farmstead's isolated optional `utility` room is the sole exception and remains excluded from the v1 placed instance. This distinguishes mandatory connectivity from optional-candidate completeness and agrees with the Portal Access/Egress audit.
- Municipal utility, agricultural shed and roadside service stop retain unresolved room-role semantics; hardware's optional service node needs a defined role; large industrial shell needs an exterior-envelope versus traversable-room representation decision.
- Apartment unit multiplicity must be expanded through stable unit keys; its profile's two-functional-room lower variant is not represented by the current 3–4-room unit graph. Watch-post shelter/post composition remains a placed-variant decision.
- These are pre-blockout decisions and traceability notes, not permission to edit graph JSON, create room archetypes, approve geometry or expand MVP.

QA registers one proposed archetype-specific test per graph as `BLD-GRAPH-001` through `BLD-GRAPH-018` in QA plan §13.2. A static graph review cannot pass collision, navigation, camera, interaction, persistence or performance acceptance. All actor/camera numeric hypotheses remain Proposed / Not Canon.


### 10.29 Portal access-state, egress and persistence audit — Proposed

See `BUILDING_PORTAL_ACCESS_EGRESS_PERSISTENCE_AUDIT.md` for the static audit of all 18 graph templates and 98 portal edges.

Controls established by the audit:
- After resolving one representative stable unit key and omitting optional branches, all 18 mandatory graph templates are topologically connected to the abstract exterior endpoint.
- Every graph has exactly one exterior ingress edge and that edge is a graph bridge. This creates a single topological exterior cut; it does not by itself make the layout invalid.
- The mandatory topology contains 82 edges; 77 are bridges. The small farmstead is the only mandatory graph with a cycle, but its exterior ingress remains a bridge.
- The catalog contains 14 `RESTRICTED` annotations and 84 null access-condition values. Null means no explicit graph condition, not Open, unlocked or public; `RESTRICTED` is not a complete key/lock profile.
- A graph edge does not provide traversal direction, canonical door state, interaction/arrival anchors, collision behavior, access owner or persistence policy. These are required placed-portal authoring data under the access/destruction contract.
- Every placed single-ingress building requires a proven return route and safe handling for locked/blocked/damaged states; no alternate exit is to be invented by this audit.
- Optional node/edge pairs and per-unit stable-key namespaces must remain intact across variant authoring and persistence.

The QA plan registers `BLD-ACCESS-001` through `BLD-ACCESS-018` and global `BLD-PERSIST-001` through `BLD-PERSIST-008` in §13.3. All remain proposed full-product tests; they do not add MVP scope or claim runtime execution.


### 10.30 Fixture, interaction-anchor and module-placement readiness audit — Proposed

See `BUILDING_FIXTURE_INTERACTION_ANCHOR_AUDIT.md` for the static review of fixture definitions, all 20 semantic module-anchor bindings and the placed-anchor evidence contract across the 18 active archetypes.

Controls and findings:
- Keep fixture definitions, semantic anchors, placed fixture/anchor instances, module instances and owner-scoped capacity records distinct.
- 18 of 20 module bindings identify one explicit host and resolve to declared graph/local-key expressions; two remain intentionally polymorphic (authored perimeter segment and existing compatible portal).
- All 20 bindings remain Proposed. The 18 placed-anchor ledger rows remain `EVIDENCE_NOT_LINKED`; no transform, footprint, approach vector, clearance, collision/support result or runtime placement is inferred.
- The 20 module bindings are not a complete ordinary-fixture inventory. Each archetype still needs a fixture/interaction schedule or a reasoned NOT APPLICABLE disposition.
- Interaction reach, candidate arbitration, approach clearance, container transaction and persistence require explicit owner/evidence mapping. No universal numeric interaction radius or placement clearance is introduced.
- QA plan §13.4 registers 18 archetype cases and 14 global fixture/interaction/persistence cases; all remain proposed full-product tests.

No graph, anchor key, module compatibility, capacity, transform, MVP boundary or Canon decision is changed.

### 10.31 Building camera, lighting, occlusion and floor-readability audit — Proposed

See `BUILDING_CAMERA_LIGHTING_VISIBILITY_AUDIT.md` for the static cross-document audit and the 18-archetype review register.

Controls:
- Evaluate the complete supported 360-degree camera rotation and zoom range at entrances, thresholds, stairs/landings, major interaction anchors, large props and exterior retreat routes.
- Use the smallest useful stable semantic occluder group. Camera fade/hide is presentation-only and must not change collision, navigation, AI line of sight, sound propagation, interaction eligibility or discovery state.
- The v1 graph JSON contains no floor-membership or vertical-transition records. Detached/row-house, apartment and small-service-office floor caps do not prove that upper floors or stairs are authored. Every placed multi-floor variant needs stable floor IDs, room-to-floor assignment and explicit lower/upper transition evidence.
- Roof/upper-floor fade must preserve physical geometry, navigation, floor identity and information fairness.
- Review bounded daylight, dusk, night/practical-light, dark-interior threshold, rain/wet-surface and fog scenarios. Exact exposure, color temperature, light intensity, shadow quality and fade thresholds remain prototype decisions.
- Prioritize expensive dynamic shadows near the player; use measured low-cost/baked distant approaches where appropriate. Profile the real target machine and retain gameplay readability at reduced fidelity.
- QA plan §13.5 registers 18 archetype cases and 18 global cases. All remain Proposed full-product tests; no runtime result is implied.
- No camera, light, floor, graph, room, portal, MVP or Canon decision is changed.
