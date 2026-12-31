# AFTER ZERO — Vehicle, Driving & Transportation System Design

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Scope: Full-game design proposal. No implementation authorization and no MVP 0.1 expansion.
- Baseline: GDD.md, MVP.md, ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md, CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md, WORLD_DISTRICT_BIBLE.md, WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md, WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md, ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md.

> This document expands the already-approved vehicle direction in the GDD. Existing approved decisions are distinguished from proposed details. No exact vehicle roster, real-world brand, fuel rate, price, damage threshold, or new canon is established here.

---

## 1. Purpose and Design Pillars

Vehicles extend the player's practical reach through a large, connected city. They create meaningful choices around distance, load, time, noise, access, risk, and maintenance. They must not replace the core survival experience or turn the game into a detailed automotive simulator.

Pillars:
1. **Useful mobility:** vehicles make longer journeys and heavy transport practical, but do not make every journey safe or effortless.
2. **Readable handling:** driving remains predictable from the approved elevated third-person camera.
3. **Meaningful condition:** fuel and mechanical condition matter without dozens of simulated components.
4. **Purposeful variety:** vehicle classes differ by practical role, not by an overwhelming catalogue of near-identical models.
5. **Risk with agency:** noise, visibility, road condition, damage, and route choice create risks the player can anticipate.
6. **Logistics continuity:** passenger and cargo movement reconcile with inventory, economy, community, and regional travel.
7. **Performance discipline:** bounded physics, simple collision, and data-driven definitions suit the approved hardware target.

Experience goals:
- Finding a usable vehicle feels valuable but is not mandatory for the opening survival loop.
- Each vehicle solves a recognizable problem: distance, passenger capacity, cargo weight, protection, or access.
- The player understands why a vehicle is unavailable, unreliable, noisy, damaged, or unable to use a route.
- Leaving a vehicle behind is a valid decision.
- Community transport is a constrained service, not teleportation or an inventory shortcut.

Non-goals:
- Simulating every engine subsystem, bolt, tire-pressure fluctuation, or fluid circuit.
- Racing-game tire physics, drivetrain simulation, or soft-body crash deformation.
- Licensed manufacturers or exact real-world specifications.
- A universal upgrade ladder where every later vehicle is better in every dimension.
- Continuous manual convoy management or mandatory driving.
- Unrestricted vehicle construction.

## 2. Approved Baseline vs Proposed Details

### 2.1 Existing approved GDD direction

These are approved product decisions:
- A range of vehicles can be driven and is an important part of exploration and survival.
- The player can find selected vehicles, restore them to usable condition, repair and maintain them, and use them for travel.
- Vehicles support longer journeys and transportation of survivors and resources.
- Fuel and technical condition are managed simply but meaningfully.
- Useful role variety matters more than complex customization or mechanical detail.
- Exact repair scope, parts, and upgrades are delegated to detailed design.
- Vehicle movement on different surfaces can produce different sound.
- Engine sound from a moving vehicle can attract nearby zombies. Attraction varies by vehicle type and engine loudness; the response is instinctive and gradual.
- An active vehicle alarm can attract many zombies from farther away. After it stops, attracted zombies search around the last heard location for a limited period.
- Vehicle bodies are complete movement obstacles for zombies. Zombies do not pass over, through, or across vehicles, including overturned or damaged vehicle bodies; they move around open paths.
- Player travel is direct movement through the 3D world. Longer survivor-group journeys may be simulated over time using destination, route or travel priorities, route condition, threats, vehicle, equipment, and readiness.
- World time and regional simulation use the authoritative clock.

### 2.2 Proposals introduced here

The three vehicle archetypes, seat counts, cargo roles and common-fuel simplification are now proposed in Section 4. Remaining proposals include fine driving/handling tuning, collision/rollover tuning, keys/access, fleet jobs, UI, persistence details and QA thresholds. The baseline capacity, fuel, condition and repair values are proposed in Sections 4, 6 and 8.

No proposal becomes canon merely by appearing in this document.

## 3. System Ownership and Integration Contracts

| Concern | Authoritative owner | Vehicle system contract |
|---|---|---|
| Vehicle identity and runtime state | Vehicle system | Owns archetype, instance, condition, fuel, seats, cargo limits, operational state |
| Player input | Player/controller | Supplies driving and interaction requests |
| World time | SimulationClock | Supplies authoritative elapsed time |
| Fuel and stock | Vehicle owns in-tank fuel quantity/consumption; Inventory owns portable carried fuel; Economy/Storage owns site fuel stock and reservations | Refueling is one source-to-tank transaction; portable and in-tank quantities are not duplicated |
| Cargo | Inventory owns physical item quantity/custody; Vehicle enforces capacity; Logistics owns shipment/manifest and journey references | Vehicle load is derived from Inventory custody; no second cargo quantity or shipment ledger |
| Zombie hearing | Zombie AI/perception | Receives engine, impact, horn, and alarm sound events |
| Weather/surface context | Environment | Supplies surface and visibility context |
| Collision geometry | Physics/world | Reports bounded contact and impact context |
| Occupant health | Survival/Health | Resolves occupant injury and health consequences exactly once; Vehicle owns only vehicle damage/condition |
| Routes and estimates | World/District owns route topology; Navigation/Regional Simulation resolves traversability and estimates; Logistics owns persistent journey progress | Supplies read-only route status, distance, access and travel estimates; Vehicle references the exact owner-scoped route tuple and does not advance a parallel journey |
| Community authority | Community/faction | Validates driver, passenger, ownership, permissions, and assignments |
| Persistence | Save layer | Serializes authoritative state once |

### 3.1 Single-writer and reconciliation rules

Every persistent vehicle field has one authoritative writer. Consumers may receive events such as impact, engine start, fuel consumed, or cargo loaded, but may not independently repeat the originating state change.

- Fuel is deducted once from the correct source.
- Cargo exists in exactly one custody location at a time.
- One collision creates one impact resolution, not repeated damage every frame.
- Regional travel completion cannot also move the same group through local simulation.
- Save/load cannot replay fuel consumption, cargo transfer, breakdown, or journey completion.

**Ownership boundary:** Vehicle owns the physical vehicle instance, local vehicle state (including fuel, condition, position and cargo-capacity limits), and vehicle access. It does not own cargo item quantities, shipment lifecycle or the persistent journey record. Inventory owns physical item/stack quantity and custody while player- or vehicle-carried; Economy/Storage owns site stock, reservations and source/destination accounting; Logistics (the journey/shipment record owner within Regional Simulation) owns manifest references, journey/shipment lifecycle and custody-transition provenance. The vehicle record stores only the manifest reference and derived load/capacity summary, never a second cargo quantity ledger. World/District owns route topology.

## 4. Vehicle Role Taxonomy

The full-game baseline contains **exactly three vehicle archetypes**, one per role family. All remain PROPOSED until final Product Owner review. Variations in color, body damage, trim and condition are not separate archetypes.

| Archetype ID | Vehicle archetype | Seats (including driver) | Cargo limit | Fuel tank | Baseline consumption | Route capability | Main trade-off |
|---|---|---:|---:|---:|---:|---|---|
| VEH_PASS_01 | Compact passenger car | 4 | 120 kg, enclosed trunk | 20 L | 8 L / 100 km | Standard roads; limited rough/narrow access | Best passenger balance, weakest cargo/rough-route capability |
| VEH_UTIL_01 | Utility pickup | 4 | 350 kg, exposed cargo bed | 30 L | 12 L / 100 km | Standard roads and moderate rough-surface tolerance | Flexible load role, exposed cargo and highest fuel burden |
| VEH_CARGO_01 | Light cargo van | 3 | 450 kg, enclosed cargo space | 25 L | 10 L / 100 km | Standard roads; restricted on rough/narrow routes | Best protected cargo, bulkier handling and limited passenger seats |

**Role rules:**
- The compact passenger car is the ordinary travel option; it is not an armored shelter.
- The pickup supports equipment, material and small-group transport; its exposed bed does not guarantee cargo protection.
- The light van supports enclosed logistics and community delivery; it is not a heavy truck or bus.
- Medical, maintenance and recovery roles are job/fit-out variants of these three archetypes where practical, not a fourth vehicle family.
- Two-wheelers, heavy trucks, buses, ambulances as a separate class, armored vehicles and military vehicles are excluded from the baseline.
- No cosmetic trim, fuel condition, damage state or interior layout creates a new gameplay archetype.
- A rare vehicle is not a universal upgrade; each has clear route, cargo, passenger, noise and fuel trade-offs.
- The city remains compact with a few main streets and short secondary routes; no highway network or oversized transport map is introduced.

**Fuel simplification:** the three baseline archetypes use one common vehicle-fuel resource family. Do not split petrol/diesel/grades or add alternative propulsion types in the baseline. The table's tank capacities and baseline consumption rates are the proposed quantitative values. They intentionally compress usable tank capacity for the compact game world; they are gameplay balance values, not a claim about real-world factory specifications.

### 4.0.1 Quantitative capacity and operating baseline — PROPOSED

The Section 4 archetype table is the single source of truth for seats, cargo limit, tank capacity and baseline consumption.

**Cargo and passenger rules:**
- Cargo limits are cargo-only: 120 kg passenger car, 350 kg pickup, 450 kg light van.
- Fuel already held inside the vehicle's tank is excluded from cargo weight; portable fuel containers carried in the cabin/cargo area count toward the applicable cargo limit using their standardized item weight. Refueling transfers fuel from inventory/site stock into the tank atomically; it does not create or duplicate cargo.
- The seat count includes the driver: passenger car 3 passenger seats, pickup 3 passenger seats, van 2 passenger seats.
- Passenger seating does not consume the cargo weight allowance. This is a deliberate abstraction; do not calculate each survivor's body weight or introduce a separate total-payload simulation.
- Cargo above 75% of the archetype limit applies the existing +10% fuel modifier. The cargo limit itself is a hard limit; oversized objects require a separately authored handling rule.
- Enclosed passenger-car trunk and van cargo receive basic weather/visibility protection; pickup cargo is exposed. None is invulnerable or protected from every authored hazard.
- Inventory owns carried cargo quantity, item condition and physical custody; Economy/Storage owns site-stock quantity, reservations, source/destination accounting and food-freshness batches; Logistics owns shipment lifecycle/provenance. Vehicle only enforces vehicle capacity and access.

**Fuel and practical range:**
- Tank capacities: passenger car 20 L; pickup 30 L; van 25 L.
- Baseline consumption: passenger car 8 L/100 km; pickup 12 L/100 km; van 10 L/100 km.
- Each archetype therefore has an approximate standard-road full-tank range of **250 km** before modifiers. This is a planning estimate, not a guaranteed range.
- Apply existing bounded modifiers only: rough surface +20%; cargo above 75% +10%; sustained aggressive driving +10%; diagnosed condition fault below 50 +10%; additive total capped at +40%.
- At 20% tank capacity, show a low-fuel advisory. At 10%, show a critical-fuel warning. At 0%, powered travel is disabled.
- Fuel is consumed from actual distance and authoritative movement intervals, never per rendered frame. Idling does not consume fuel in the baseline.
- Refueling uses item.material.fuel and the atomic transfer rules in Section 6. Partial fills are allowed. Fuel may not be duplicated by cancel/save/load/region transitions.

**Passenger protection bands (qualitative, not another numeric meter):**
- Compact passenger car: moderate enclosed protection; ordinary seating, no armor.
- Utility pickup: moderate front-cabin protection; exposed cargo bed and no protected rear passenger compartment beyond its authored seats.
- Light cargo van: moderate enclosed-cabin/cargo protection; fewer passenger seats. Cargo enclosure is not a substitute for occupant protection.
- A severe impact produces one occupant injury event through Survival/Health. Vehicle condition and character injury are resolved by their respective single owners.

**Driving speed bands:**
- Low-speed maneuvering: 0–15 km/h.
- Normal local travel: 15–40 km/h.
- High-speed travel: 40–60 km/h, available only on suitable clear road segments; noise, stopping distance and collision risk rise.
- Reverse is limited to 0–10 km/h. These are proposed caps/bands, not a promise that every street supports the top speed.
- Narrow/rough routes, obstructions, weather and vehicle condition may lower safe speed. No highway network is added.

### 4.0.2 Per-archetype handling and route envelope — PROPOSED

The three vehicle archetypes use the same simplified handling model, but each receives an explicit relative profile so route access and handling differences are not left to implementation guesswork. These are design tiers, not simulation-grade physics constants; numeric acceleration, braking distance and steering curves remain prototype-tuning parameters.

| Archetype | Low-speed maneuverability | Acceleration response | Braking response | Steering response | Turning envelope | Rough-surface tolerance | Supported route envelope |
|---|---|---|---|---|---|---|---|
| VEH_PASS_01 — Compact passenger car | High | Medium | High | High | Tight | Low | Standard roads and narrow urban routes; uneven surfaces only at reduced speed; no severe rubble, deep water or blocked routes |
| VEH_UTIL_01 — Utility pickup | Medium | Medium | Medium | Medium | Medium | Medium | Standard roads and moderate rough-surface routes; wider service/rural paths where clearance permits; no deep water, severe rubble or blocked routes |
| VEH_CARGO_01 — Light cargo van | Low | Low | Medium | Low | Wide | Low | Standard roads and wide service routes; narrow alleys and rough surfaces restricted; no severe rubble, deep water or blocked routes |

**Shared interpretation and constraints:**
- High/Medium/Low are relative authored handling tiers. They map to bounded acceleration, braking, steering and grip parameters in the vehicle controller; they are not player-facing numeric meters.
- The passenger car is easiest to maneuver in tight urban space but least tolerant of rough surfaces. The pickup trades tighter handling for moderate rough-surface tolerance. The van trades maneuverability for enclosed cargo capacity.
- All archetypes use the global speed bands in §4.0.1. High-speed travel is available only on suitable clear standard-road segments; a vehicle's access tag never overrides an obstruction or route closure.
- A route must satisfy both the vehicle's access tags and the route's clearance, turning-space, surface, load and obstruction data. If any hard constraint fails, the route is invalid; the system may offer a documented detour or a clearly labeled risky route only where the route rules permit it.
- Stairs, deep water, severe rubble, impassable barriers and blocked routes are hard exclusions for all three baseline archetypes. No vehicle can drive through building interiors or teleport across a disconnected route graph.
- Damage/fault flags may reduce the relevant handling tier by one bounded step only when the diagnosed fault justifies it; the single 0–100 condition index remains authoritative. No separate steering/brake durability meters are introduced.
- Prototype testing may tune the mapping from tiers to controller values, but it must preserve the relative role trade-offs and hard route exclusions above. Any change to the three-archetype roster or addition of a new route class requires explicit scope review.

### 4.0.3 Per-archetype definition-field validation — PROPOSED

This register consolidates the typed fields already defined across §§3–4, 6–8, 10–13, 15–16 and 19. It is a content-completeness crosswalk, not an approval of the vehicle roster or proof of a production-ready controller.

| Required definition field | VEH_PASS_01 — Compact passenger car | VEH_UTIL_01 — Utility pickup | VEH_CARGO_01 — Light cargo van |
|---|---|---|---|
| Stable identity / revision | ID VEH_PASS_01; definition revision v1 Proposed | ID VEH_UTIL_01; definition revision v1 Proposed | ID VEH_CARGO_01; definition revision v1 Proposed |
| Role / gameplay trade-off | Passenger travel; tight handling; lowest rough-route tolerance and cargo | Flexible equipment/material/small-group transport; exposed cargo; highest fuel burden | Protected logistics cargo; bulkier handling; fewest passenger seats |
| Seats incl. driver | 4 | 4 | 3 |
| Cargo capacity | 120 kg, enclosed trunk | 350 kg, exposed bed | 450 kg, enclosed cargo space |
| Fuel family / tank | Shared item.material.fuel; 20 L | Shared item.material.fuel; 30 L | Shared item.material.fuel; 25 L |
| Baseline consumption / nominal range | 8 L/100 km; ~250 km standard-road full tank | 12 L/100 km; ~250 km standard-road full tank | 10 L/100 km; ~250 km standard-road full tank |
| Fuel modifiers / warnings | Shared modifiers; cargo >75% adds +10%; low warning 20%, critical 10%, disabled at 0% | Same shared rules | Same shared rules |
| Global speed bands | 0–15 / 15–40 / 40–60 km/h; reverse 0–10 | Same | Same |
| Relative handling | Maneuverability High; acceleration Medium; braking High; steering High; tight turning | Medium across maneuverability, acceleration, braking and steering; medium turning | Maneuverability Low; acceleration Low; braking Medium; steering Low; wide turning |
| Rough-surface tolerance | Low | Medium | Low |
| Route envelope / hard exclusions | Standard and narrow urban roads; rough/uneven only at reduced speed; no severe rubble, deep water, blocked route, stairs or building interior | Standard and moderate rough-surface roads; wider service/rural paths if clearance permits; same hard exclusions | Standard and wide service routes; narrow alleys/rough surfaces restricted; same hard exclusions |
| Occupant protection | Moderate enclosed protection; no armor | Moderate front-cabin protection; no protected rear compartment beyond authored seats | Moderate enclosed cabin protection; no armor |
| Cargo protection | Basic weather/visibility protection | Exposed cargo bed | Basic weather/visibility protection |
| Condition / fault state | Shared 0–100 condition index; discrete diagnosed fault flags | Same | Same |
| Repair / maintenance | Shared item/recipe/facility capability contract; no vehicle-only parts catalog | Same | Same |
| Cargo / passenger authority | Inventory custody; Vehicle capacity enforcement; Community validates access; Survival/Health owns injury | Same | Same |
| Noise / zombie response | Engine/surface/horn/alarm events resolved through AI perception contract; exact emission strength remains prototype tuning | Same; archetype may select authored relative profile, exact strength unassigned | Same |
| Persistence / lifecycle | Identity, condition, fuel, position, access and references persisted once; cargo/journey records remain in their owning systems | Same | Same |
| UI / warnings | Fuel, estimated range, condition, access, capacity and known faults | Same | Same |

**Shared unresolved per-entry fields — explicitly UNKNOWN until authored or prototype-validated**
- Proposed blockout/collision dimensions, ground clearance, wheelbase and turning targets are defined in §4.0.4; final mesh dimensions and placed collision-envelope revision remain UNKNOWN until the blockout is measured and validated.
- Proposed acceleration, braking, steering and fault-response targets are defined in §4.0.4; final controller curves and measured stopping behavior remain prototype-tuning/validation work.
- Proposed per-archetype relative engine/surface/horn/alarm stimulus bands are defined in §4.0.4; numeric stimulus strength, acoustic falloff, obstruction attenuation and final hearing outcomes remain AI/audio tuning work.
- Exact spawn/placement weights, world-instance counts, condition/fuel distributions and authored service/repair placement.
- Final production mesh, collision/navigation acceptance, target-hardware physics budget and measured performance.

**Acceptance rule:** each vehicle instance references exactly one stable archetype ID and definition revision. A field marked UNKNOWN cannot be silently defaulted by code or level content. Prototype-only physical values must be labeled as tuning data and may not alter the three-role trade-offs, common-fuel rule, capacity limits or hard route exclusions without review. No fourth archetype is introduced.

### 4.0.4 Per-archetype collision, controller and acoustic profiles — PROPOSED

This section supplies a bounded first-pass technical profile for the existing three vehicle archetypes. Values are game-scale blockout/controller targets, not measurements of real vehicles and not final physics constants. They are deliberately simple enough for the approved low-spec hardware target. All values remain Proposed until a playable vehicle prototype, collision blockout and perception tests validate them.

**Physical and collision envelope**

| Field | VEH_PASS_01 — Compact passenger car | VEH_UTIL_01 — Utility pickup | VEH_CARGO_01 — Light cargo van |
|---|---:|---:|---:|
| Nominal visual envelope (L × W × H) | 4.20 × 1.80 × 1.50 m | 5.30 × 1.95 × 1.85 m | 5.10 × 2.00 × 2.20 m |
| Nominal wheelbase | 2.55 m | 3.10 m | 3.20 m |
| Ground-clearance target | 0.15 m | 0.22 m | 0.18 m |
| Minimum turning-radius target | 5.40 m | 6.30 m | 6.80 m |
| Chassis collision footprint target (L × W) | 3.95 × 1.72 m | 5.05 × 1.88 m | 4.90 × 1.92 m |
| Collision body profile | One bounded chassis body; mirrors/door handles excluded from blocking envelope | One bounded chassis body plus exposed cargo-bed boundary | One bounded chassis body; cargo enclosure remains part of the blocking envelope |
| Vertical collision envelope | Ground to roofline; wheels do not create separate blocking bodies | Ground to roofline; cargo load does not silently enlarge the body envelope | Ground to roofline; cargo load does not silently enlarge the body envelope |

The visual envelope and collision footprint are separate authored values. A vehicle's cargo manifest does not change its collision envelope. An oversized load requires an explicit cargo-handling rule and cannot silently expand the collider or pass through obstacles. The blockout must preserve clearance for doors/entry interaction without making open doors persistent collision protrusions unless a specific interaction requires it.

**Affordable collision/physics contract**
- Use one root vehicle movement/physics body with a small, stable set of primitive or convex collision shapes. Do not simulate a separate rigid body for every wheel, panel, suspension arm or accessory.
- Ground contact may use a bounded set of probe points; suspension animation is presentation-only unless a validated gameplay need requires more. No soft-body, per-panel deformation, tire-temperature or detailed drivetrain simulation is part of this baseline.
- Collision resolution is event-driven. One physical contact produces one bounded impact event; continuous overlap must not drain condition or repeatedly damage a zombie every frame.
- The collision footprint must be used consistently by navigation, obstacle avoidance, vehicle-to-vehicle contact and zombie crowd blocking. No subsystem may use the visual mesh as an unverified alternate collider.
- Parked vehicles remain world obstacles. Moving vehicles may not clip through doors, walls, barriers, zombies or other vehicles; a blocked route returns a grounded stop/replan result.
- The collision body does not automatically protect every occupant or cargo item. Occupant injury is Survival/Health-owned; cargo exposure/protection follows the explicit cargo-enclosure rules in §4.0.1 and custody remains Inventory/Economy-owned.

**Controller targets**

| Field | VEH_PASS_01 | VEH_UTIL_01 | VEH_CARGO_01 |
|---|---:|---:|---:|
| 0–30 km/h acceleration target | 5.5 s | 6.5 s | 7.2 s |
| Nominal service braking deceleration | 5.0 m/s² | 4.6 m/s² | 4.4 m/s² |
| Maximum front-wheel steering-angle target | 32° | 30° | 28° |
| Steering response tier | High | Medium | Low |
| Maximum global speed cap | 60 km/h | 60 km/h | 60 km/h |
| Reverse speed cap | 10 km/h | 10 km/h | 10 km/h |

For the Proposed constant-deceleration baseline, pure braking distance is calculated as (d=v^2/(2a)), excluding perception/reaction delay and any slope, surface or fault modifier. At 30 km/h, the resulting targets are approximately 6.9 m (car), 7.5 m (pickup) and 7.9 m (van). At 50 km/h, they are approximately 19.3 m, 21.0 m and 21.9 m respectively. These are controller targets, not guaranteed in-world stopping distances. Surface grip, load, diagnosed brake faults and route slope may reduce performance only through bounded, authored modifiers.

**Fault-to-handling mapping**
- The vehicle retains one authoritative 0–100 condition index and a bounded set of diagnosed fault flags. No separate brake, steering, engine or suspension durability meters are introduced.
- A diagnosed brake fault may reduce effective service deceleration by one bounded controller tier and trigger an actionable warning; a steering fault may reduce steering response/maximum angle by one tier; an engine fault may reduce acceleration response by one tier. A fault must affect only the capability it plausibly impairs.
- The same fault cannot be applied twice from one impact event or replayed after restore. A repaired fault clears only through the Vehicle-owned repair outcome; restoring overall condition does not silently clear unrelated faults.
- If the vehicle falls below the supported safe-operation threshold or has a blocking fault, powered travel is disabled or restricted according to the exact fault record. The system must not continue at full performance while merely changing a UI warning.

**Acoustic stimulus profile**

The following are gameplay stimulus bands, not audio playback loudness. They map to the Zombie AI event interface's relative-intensity field; actual hearing distance, falloff, obstruction attenuation, environmental masking and search duration remain owned by the GDD/AI perception tuning contract. Audio playback gain, mute state and asset variant never change gameplay stimulus strength.

| Vehicle event | VEH_PASS_01 | VEH_UTIL_01 | VEH_CARGO_01 | Event contract |
|---|---|---|---|---|
| Engine start/stop | Medium | Medium | Medium | One validated one-shot event per operational transition |
| Engine idle | Low | Low | Low–Medium | One bounded persistent source state only while engine is running |
| Steady movement on standard surface | Low–Medium | Medium | Medium | Bounded moving source state; no per-frame event spam |
| Hard acceleration / rough-surface movement | Medium | High | High | Emit/update only when the event class or surface state changes materially |
| Horn | High | High | High | Accepted one-shot with cooldown; does not become a persistent alarm |
| Active vehicle alarm | High | High | High | Bounded persistent alarm source; on stop, AI investigates the last audible location under its existing memory/search rules |
| Collision / glass breakage | Source/event dependent | Source/event dependent | Source/event dependent | One impact/break stimulus only when the physical event is actually audible |

The relative profile preserves the existing design: engine movement can attract nearby zombies; an active alarm can attract many from farther away; switching the engine off stops ongoing engine noise but does not erase a stimulus already heard. No new alarm system, vehicle class, zombie sense or exact detection radius is added.

**Per-archetype acceptance cases**
1. Measure the placed blockout against the nominal visual/collision envelope; record the actual mesh and collision-profile revision.
2. Verify doorway, alley, road, turning-space, parked-obstacle and vehicle-to-vehicle clearance using the exact collision body.
3. Test the acceleration and braking targets at 0–30, 30–50 and 50–60 km/h on standard and rough surfaces, with empty and >75%-loaded cargo.
4. Verify steering/turning envelope at low speed and the hard route exclusions in §4.0.2.
5. Inject one diagnosed engine, brake and steering fault; verify only the intended capability changes and one repair outcome clears only the selected fault.
6. Verify each engine/horn/alarm event is emitted once with the correct source position and relative band; test moving-source updates, engine-off cessation, obstacle attenuation and post-alarm last-location investigation.
7. Benchmark one moving vehicle, parked vehicles and a bounded multi-zombie contact scene against the target hardware budget; no per-wheel rigid bodies or unbounded sound events are permitted.

**Status and unresolved evidence:** this closes the proposed field baseline for all three archetypes at the design-document level. Actual mesh/asset dimensions, measured controller curves, final collision/nav acceptance, acoustic distance thresholds, environmental attenuation, target-hardware profiling and prototype outcomes remain UNKNOWN until their cited evidence exists. All values remain Proposed and do not approve a fourth vehicle, detailed automotive simulation, vehicle combat expansion or MVP scope change.

### 4.1 Bounded vehicle distribution and availability — PROPOSED

**Relative area distribution (tendencies only):**

| Archetype | Most plausible areas | Secondary possibility | Distribution guardrail |
|---|---|---|---|
| VEH_PASS_01 compact passenger car | Residential, Central/Commercial | Industrial/Services, Outskirts | Common civilian transport; may be abandoned, locked, damaged or fuel-empty. |
| VEH_UTIL_01 utility pickup | Industrial/Services, Outskirts | Residential | Work/maintenance/farm use; cargo bed may be empty or exposed. |
| VEH_CARGO_01 light cargo van | Central/Commercial, Industrial/Services | Residential, Outskirts | Retail/service/logistics use; cargo exists only with a recorded manifest/custody record. |

**Scenario availability:**
- S01 Quiet Neighborhood: vehicles may exist in the world, but no working/accessible vehicle is guaranteed near the starting home. The opening and main narrative remain playable on foot.
- S02 Signs of Life: the three archetypes may be discoverable through existing city areas and community/retail/industrial contexts; no vehicle is guaranteed to be fueled, unlocked or operational.
- S03 Local Siege: one or more vehicles may be damaged, blocked, reserved or inaccessible due to the local threat; no vehicle is automatically destroyed or granted to the player.
- Scenario/seed variation may change instance placement and state only within the authored distribution rules. Vehicles do not respawn when a site is revisited or a save is loaded.
- No mission, ending or essential resource path may require ownership of a vehicle. Walking, trade, community transport or an alternate route remains valid where the world supports it.
- No exact number of vehicles per area is approved. Density and instance count remain content/balance data, not a new city-scale target.

**Vehicle availability state versus condition:**
- Operational state is derived from fuel, access permission, condition and active fault; do not create a second generic health meter.
- Ownership/access may be: unclaimed/abandoned, player-controlled, community-owned, reserved/in-use, or restricted/secured.
- Mechanical condition bands remain Good / Worn / Damaged / Critical / Inoperable. A vehicle may be mechanically sound but locked/reserved, or accessible but inoperable.
- Fuel quantity is finite. A common vehicle-fuel family is used by all three baseline archetypes; portable carried fuel is Inventory-owned, site fuel stock/reservations are Economy/Storage-owned, and Vehicle owns the in-tank quantity. Refueling reconciles the source debit and tank credit once.
- A disabled vehicle remains a persistent world object and obstacle unless a valid recovery/removal event changes it.

Each vehicle definition should identify a stable archetype ID and content version, display/localization data, role tags, visual/audio references, handling profile, seats, cargo capacity, fuel compatibility/capacity, condition profile, noise profile, collision/access tags, and world distribution constraints.

## 5. Driving Experience and Controls

### 5.1 Camera and perspective

Driving remains compatible with the approved Elevated Third-Person Oblique / Isometric-readable camera. First-person and over-the-shoulder views are not the primary driving view.

The camera may follow with a stable offset, modestly adjust framing for speed and vehicle size, preserve awareness of threats and route geometry, and avoid abrupt rotation during steering or collision. Free rotation should remain available where practical without compromising control.

### 5.2 Input model

Proposed baseline:
- Directional input for steering.
- Separate accelerate and brake/reverse inputs.
- Contextual enter/exit interaction.
- Optional handbrake for deliberate stops or tight maneuvering.
- Optional horn/alarm interaction when supported.
- Keyboard/mouse and controller parity.

Analog input should be supported where available; digital input must remain smooth. Do not require clutch, gear selection, or manual transmission management.

### 5.3 Simplified handling

Use an arcade-realistic model:
- Acceleration, braking, steering response, and top speed differ by class.
- Steering response is speed-sensitive and bounded.
- Mass influences acceleration, stopping distance, and impact severity in a readable way.
- Supported surface conditions may modify grip or travel reliability.
- Damage may reduce handling or reliability at clear thresholds.
- Ordinary low-speed maneuvering must not cause unpredictable spins or rollovers.

The goal is credible weight and momentum, not simulation-grade tire dynamics.

### 5.4 Speed and maneuvering

Exact speeds are tuning parameters. Use understandable bands: low-speed maneuvering, normal travel, and high-speed travel.
- Low speed supports parking, narrow streets, and obstacle navigation.
- Normal travel is the default handling band.
- High speed increases stopping distance, noise, collision risk, and reaction difficulty.
- Reverse speed is deliberately limited.
- Larger vehicles require reduced speed for tight turns.

### 5.5 Entry, exit, and parking

- Entry/exit points are authored per vehicle.
- Entry requires a valid access point and usable character state.
- Characters cannot teleport through blocked geometry.
- Exiting into an occupied or dangerous location should be prevented or clearly warned where feasible.
- Entry/exit animation may be shortened in urgency, but position and collision remain valid.
- A character cannot occupy two vehicles or be both seated and on foot.
- Parked vehicles have a stable persistent state; they do not drift due to cosmetic simulation.
- Parking does not guarantee safety: zombies may investigate prior sound, and vehicles may obstruct routes or be accessed if their security state permits.

## 6. Fuel System

### 6.1 Design objective

Fuel creates planning decisions around distance, load, condition, and access. It must not become a constant chore or detailed fuel-chemistry simulator.

### 6.2 Proposed representation

A vehicle stores current fuel quantity in litres and an archetype-defined tank capacity. The authoritative gameplay gauge is normalized to **0–100%**, matching GDD; litre quantity is the conversion/custody representation for refueling. The sole baseline fuel item is `item.material.fuel`, whose standard carried unit is one litre in a valid container (ITEM_RESOURCE_CONTENT_CATALOG.md §6.12). All three baseline archetypes accept this same fuel definition; do not create separate fuel IDs or fuel grades. The UI shows a gauge and approximate remaining range; range is an estimate, not a guarantee.

### 6.3 Consumption factors

Baseline consumption on a standard road, normal driving and moderate load is defined by the Section 4 archetype table:
- Compact passenger car: 8 L / 100 km.
- Utility pickup: 12 L / 100 km.
- Light cargo van: 10 L / 100 km.
The tank capacities in that table yield an approximate 250 km full-tank baseline range for each archetype.

Apply only bounded modifiers:
- Rough surface: +20%.
- Cargo above 75% of the archetype limit: +10%.
- Sustained aggressive acceleration/high speed: +10%.
- Condition below 50 only when a diagnosed fault justifies extra consumption: +10%.

Modifiers are additive and capped at +40% over the archetype baseline. Do not calculate consumption per rendered frame; use distance traveled and authoritative movement intervals. Routine idling does not consume fuel in the baseline.

Do not calculate consumption per rendered frame. Use authoritative time and traveled distance or bounded movement intervals.

### 6.4 Refueling contract

Refueling requires compatible fuel, available stock and permission, a valid container or service interaction, sufficient destination capacity, and time for the action.

- Partial refueling is allowed.
- Interrupted transfers reconcile transferred and remaining quantities.
- Fuel is deducted exactly once from the source.
- Cancel/save/reload cannot duplicate fuel.
- Empty vehicles remain recoverable by bringing compatible fuel or using a supported recovery method.
- Multiple fuel grades are not required unless a later decision establishes clear gameplay value.

### 6.5 Scarcity and distribution

Plausible sources include service/industrial locations, storage areas, abandoned vehicles, and community reserves where authored. Stock is finite unless an explicit renewable process exists. Access, contamination, containers, and transfer risk may matter.

Fuel must not respawn because the player leaves, reloads, or waits. Communities cannot dispatch vehicles without reserving sufficient fuel or a valid abstract travel allowance. Exact starting stock and site abundance remain scenario/content data; per-archetype consumption is defined in Sections 4 and 6.3.

### 6.6 Empty tank

An empty tank disables powered travel but does not destroy the vehicle. The vehicle can be exited and left persistently disabled. Pushing or recovery is permitted only for supported classes and methods. An engine-off vehicle does not emit continuous engine noise.

## 7. Mechanical Condition and Reliability

### 7.1 Minimal condition model

The authoritative vehicle condition is **one overall index from 0–100**, matching GDD. Do not maintain separate continuous engine, transmission, brake, wheel, body or electrical health meters.

A small set of discrete diagnosed fault flags may explain a specific functional problem (for example, StartFault, BrakeFault, SteeringFault, ElectricalFault, AccessFault or GlassFault). A fault flag is either present/absent and must have a causal event/diagnosis; it is not another durability bar. The overall index remains the single condition value used for balance, UI and persistence.

### 7.2 Condition bands

The GDD condition bands are the baseline and must be used consistently:
- **75–100:** Usable — normal operation.
- **50–74:** Worn — limited issues may occur; maintenance is advisable.
- **25–49:** Damaged — noticeable performance loss and higher fault risk.
- **1–24:** Critical — high-risk operation; major repair is required.
- **0:** Inoperable — cannot be driven until a valid repair restores condition above zero.

Communicate the band and practical consequences; the exact 0–100 value may be available in inspection detail but need not dominate the HUD.

### 7.3 Causal degradation

Condition changes only with a defined cause: collision, supported operation under a fault, a meaningful environmental rule, a specific authored event, or a documented repair outcome.

Do not degrade every parked vehicle to force chores. Do not introduce weather rust or damage without an explicit rule.

### 7.4 Failure behavior

Failures must be bounded, telegraphed, and fair:
- Critical engine fault may prevent starting or cause a controlled stall.
- Severe mobility fault may limit safe speed or steering.
- Severe brake fault may require immediate stopping.
- Electrical faults may disable selected accessories.
- Broken glass affects protection/presentation but does not arbitrarily rewrite zombie perception.
- Routine use must not destroy a vehicle without a clear cause.

Random failure without a diagnosable condition and warning is prohibited as a default design pattern.

### 7.5 Starting and access

Starting may require a valid key/access permission or a supported alternative, sufficient fuel, functioning powertrain, and absence of a blocking fault. Keys and locks remain a simple proposed layer; no lockpicking minigame is implied.

## 8. Repair, Maintenance, and Recovery

Repair restores a defined function or condition when suitable materials, tools, skill, and time exist. Maintenance prevents or slows a known degradation process.

Proposed vehicle-specific repair and recovery actions (these are not the generic portable-item crafting recipes):

| Tier | Time | Intended result | Inputs / limits |
|---|---:|---|---|
| Field check | 10 min | Diagnose condition band and visible fault flags; no condition gain | No repair inputs; requires inspection access |
| Emergency repair | 30 min | Restore +10 condition points; cannot raise condition above 49 and cannot revive a 0-condition vehicle | 1 item.material.mechanical + 0.10 item.material.lubricant; one supported simple fault; requires compatible hand tools and repair capability |
| Workshop repair | 90 min | Restore +25 condition points; may restore a repairable 0-condition vehicle to 25 | 1 item.material.mechanical + 1 item.material.metal.component + 0.50 item.material.lubricant; add 1 item.material.electrical only for an electrical fault; requires workshop bench and suitable capability |
| Specialist recovery | 60–120 min (route-dependent) | Move a disabled/immobilized vehicle to a valid workshop/recovery site; no automatic condition gain | Requires an available recovery service or compatible recovery equipment/vehicle, capable crew/driver, access and valid route; never teleports or repairs by itself |

Repairs may be partial. Outcomes must be predictable before resources are committed. Basic valid repairs should not randomly consume rare materials and fail without warning.

Potential parts families map to the shared item/resource roster; they do not create a second vehicle-only inventory catalog:

| Vehicle repair function | Shared item/resource references |
|---|---|
| General mechanical | item.material.mechanical; item.material.metal.component |
| Mobility / running gear | item.material.mechanical; item.material.metal.component; item.material.lubricant |
| Electrical / accessories | item.material.electrical; item.utility.battery |
| Body / glass / access | item.material.metal.component; item.material.glass |
| Service consumables | item.material.lubricant; item.material.fuel |

Avoid individual bolts, hoses, fuses, or vehicle-only component variants unless a specific gameplay loop justifies them. Repair recipes declare compatibility tags and consume shared resources through the crafting/economy transaction model.

Maintenance is prompted by condition or known need, not arbitrary timers. Do not make upkeep a recurring full-time task.

### 8.1 Recovery and towing

A disabled vehicle may be moved by a compatible recovery service or an existing baseline vehicle equipped/assigned for a valid recovery task; this does not create a fourth vehicle archetype or a dedicated tow-truck class. A pickup may recover a compact passenger car only when a recovery kit, capable crew and valid route are available. Heavier/blocked cases require an authored community recovery service at a suitable site. Recovery requires access, capability, and a valid route. Towing cannot pass through obstacles or bypass route restrictions. Avoid complex rope physics by default; use a bounded attachment/movement contract.

An unrecoverable vehicle may remain a persistent world obstacle until a valid removal rule applies.

## 9. Cargo, Inventory, and Loading

### 9.1 Capacity

Vehicle cargo uses understandable limits. Weight is primary, consistent with the player's inventory. Coarse volume/category restrictions may apply where shape matters.

Each vehicle defines weight limit, optional coarse volume, enclosed/exposed status, access points, oversized-cargo tags, and protection profile. Do not simulate exact object placement in trunks or beds without clear gameplay value.

**Cargo-weight calculation — PROPOSED:** vehicle cargo mass is the sum of each committed cargo quantity multiplied by that item's standardized carried-unit weight in ITEM_RESOURCE_CONTENT_CATALOG.md §6.12, including the packaging/container already included in that unit. For example, one litre of common vehicle fuel in its valid portable container contributes 0.75 kg; fuel already in the vehicle tank is excluded. The same physical quantity must leave player/site custody when it enters vehicle custody, so it cannot be counted twice. Vehicle load is derived from Inventory cargo records and is checked against the archetype's cargo-only kg limit; passenger mass remains excluded under §4.0.1.

Bulk site/settlement stock measured only in litres, FDSU/WDSU or another abstract planning unit is not directly loadable as vehicle cargo. It must first have a valid physical portable-unit/container representation and conversion profile; no empty container, packaging, liquid mass or stock quantity is created implicitly. The three baseline vehicles have no assumed bulk-liquid tank or special freight module. If a stock type has no valid carried-unit profile, vehicle loading fails closed until one is authored.

### 9.2 Transfer transaction

A transfer must:
1. Validate source ownership and permission.
2. Validate item quantity and condition.
3. Validate capacity and compatibility.
4. Reserve source quantity.
5. Commit once.
6. Reconcile cancellation, interruption, and destination capacity.

Cargo in transit is not simultaneously available in player inventory, community storage, or the source container.

**Cargo versus shipment distinction — PROPOSED:** loading the player's own items into a vehicle is an Inventory custody/location transfer and does not automatically create a Logistics shipment. A shipment record is required for a committed origin-to-destination transfer with a carrier, source, destination and manifest. Vehicle cargo storage is a custody location; its displayed contents/load are derived from Inventory records. When a shipment uses the vehicle, the vehicle stores the shipment/manifest reference, not a second item quantity. The bounded manifest-line and partial-delivery contract is in WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md §§12.1–12.2 and CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md §5.10.

### 9.3 Cargo protection and access

Enclosed cargo receives only defined basic protection; exposed cargo may be easier to inspect or access and more vulnerable to specific authored events. No cargo is automatically protected from every hazard. Do not apply generic theft, spoilage, contamination, or weather loss without item-specific rules.

Cargo access requires a valid access point. UI shows load, remaining capacity, and cargo location. Cargo persists when the player leaves the area. Switching between player and vehicle storage cannot duplicate items.

## 10. Passengers and Survivor Transport

### 10.1 Seating and capacity

Each vehicle defines passenger capacity; the driver occupies one seat. A passenger cannot occupy or reserve two seats, or be assigned to simultaneous journeys. Characters must be present or assigned through a valid community transport task. Injured survivors may require special handling or a suitable vehicle. Seat capacity cannot be exceeded.

### 10.2 Passenger safety

Protection may vary by class and condition. Enclosed bodywork offers some separation from external hazards; exposed seating offers less. Severe impacts create occupant injury events through the character health system. Damaged access may affect entry/exit. No vehicle is an invulnerable shelter. Exact protection and injury thresholds are unapproved tuning values.

### 10.3 Group travel abstraction

For local player-controlled travel, passengers move with the vehicle in the world. Longer off-screen journeys may be abstracted using origin/destination, route priority, group readiness, driver and vehicle capability, fuel and condition, passenger/cargo load, known hazards, departure time, and estimated travel window.

Possible outcomes include arrival, delay, reroute, interruption, damage, or request for help only when supported by a causal event. Never generate arbitrary losses merely to create drama.

### 10.4 Medical transport

A transport assignment may consider injury severity, urgency, ability to enter/exit, accommodation, route risk, travel time, and escort/driver availability. Do not create a complex ambulance simulator; support believable decisions without treating passengers as interchangeable cargo.

## 11. Collision, Damage, and Occupant Consequences

Collision communicates mass, speed, and consequence without punishing routine navigation.

Potential classes: low-speed contact with small obstacles; contact with barriers or vehicles; high-energy impact; collision with zombies; and rollover only if separately justified.

The physics/world layer reports a bounded impact event: vehicle identity, impact location, obstacle class, relative-speed band, direction/severity, condition, and load context. The vehicle system resolves vehicle condition once. Survival/Health resolves occupant consequences once. Neither duplicates the other's damage.

Zombie interaction must preserve approved rules:
- Engine and movement sounds can attract zombies.
- Vehicle bodies remain complete movement obstacles.
- Zombies do not pass through, over, or across vehicles.
- A moving vehicle may strike a zombie only if collision and zombie damage systems support it.
- A collision does not automatically kill every zombie or make vehicles unlimited weapons.
- Zombie damage and permanent incapacitation remain owned by zombie damage rules.
- Large groups may obstruct, slow, or stop vehicles through bounded collision and route blockage.

Impact may cause cosmetic damage, a condition reduction, damaged access/glass, temporary loss of a supported function, or immobilization after a sufficiently severe justified event. Avoid per-panel simulation.

Rollover is not required. If later implemented, it must be rare, causally driven, persistent as an obstacle, and use the health system for occupant consequences. Zombies still cannot cross the vehicle body.

## 12. Sound, Visibility, and Zombie Interaction

Approved GDD rules: surface-dependent vehicle movement sound; engine sound as a major stimulus; attraction varying by type/loudness; active alarm attracting many zombies from farther away; and post-alarm investigation around the last heard location for a limited time.

Potential sound events include engine start/stop, idling, acceleration/movement, surface-dependent movement, horn, alarm, collision/glass breakage, and authored mechanical warning. Each event defines bounded loudness, duration, and source position. Avoid duplicate per-frame events where a controlled loop or one-shot event suffices.

Tactical trade-offs:
- Faster travel may be noisier.
- Damaged vehicles produce extra sound only when a defined fault supports it.
- Alarm is a deliberate high-risk distraction, not a free panic button.
- Engine-off parking reduces ongoing noise but does not erase sound already heard.
- Weather modifies audibility through the environment/perception contract; vehicle sources do not rewrite their authored loudness.

Vehicle lights and silhouette may affect visibility, but zombie visual perception remains owned by AI/perception. Darkness does not make vehicles invisible; tinted glass is not absolute concealment. Existing GDD rules for glass and direct visual detection remain authoritative.

## 13. Roads, Routes, and Access

Route data may classify road type/width, surface/condition, clearance/turning space, obstructions, vehicle restrictions, known hazards, and temporary closures. These are navigation data, not a requirement to simulate road engineering.

Vehicle archetypes may declare coarse access tags: standard road, narrow-route, rough-surface tolerance, clearance class, and heavy-load restrictions. A route is valid only if the vehicle can physically and operationally use it. Never teleport a vehicle through a narrow alley or blocked street.

Dynamic obstruction may result from abandoned vehicles, debris, barriers/gates, zombie concentrations, supported weather conditions, or deliberate community/player changes. Every route-state change needs a cause, location, and persistence rule.

**Route identity:** Navigation/World-District owns route topology. A vehicle journey references the exact owner-scoped tuple (world_id, route_graph_owner_id, route_key, route_definition_version) and, where independently addressable, the route-segment local key within that owner/version. The vehicle system consumes traversability, clearance, restrictions and last-verified information; it does not create a parallel route.def namespace or duplicate route geometry. A changed route graph cannot silently bind an existing journey to a different path.

Local driving uses direct movement and obstacle avoidance. Regional journeys use route-level estimates and outcomes. Both modes must reconcile at transitions. Route planning should respect clearance, explain major detours, allow informed risk where supported, and distinguish last-known information from current authoritative state. The same journey identity cannot be advanced by both local driving and regional simulation.

## 14. Community Fleets and Transport Services

Vehicles may be player-controlled, community-owned, assigned to a service role, reserved for a journey, or unclaimed/abandoned. Ownership and permission are explicit. A vehicle cannot be dispatched to two jobs simultaneously.

A compact fleet view may show role/location, operational state, fuel/condition summary, driver/responsible group, reservation, cargo/passengers, and known service issue. Do not require micromanagement of every parked vehicle.

Potential job types: passenger transfer, medical transport, resource delivery, scavenging expedition, recovery/towing, route reconnaissance, and emergency evacuation.

Every job requires valid origin/destination, vehicle/driver, capacity, fuel/condition, route compatibility, permissions/time, and completion/interruption/cancellation rules.

Delegation requires actual capability, availability, vehicle access, fuel, and route knowledge. Never invent a driver, vehicle, cargo, or fuel. The player sets priorities or approves significant risks rather than steering every remote journey. Transport is capacity-limited: a community cannot promise more journeys than its vehicles, drivers, fuel, and operating time support.

## 15. Security, Abandoned Vehicles, and Persistence

Potential access states: open/unsecured, locked/secured, damaged access, community-controlled, and reserved/in-use. Keep keys, locks, and permissions simple. This document does not approve NPC vehicle theft, hostile appropriation, carjacking, or detailed vehicle combat.

Abandoned vehicles may be intact, damaged, empty, locked, or mechanically unusable. Fuel and cargo follow finite-stock and custody rules. Distribution reflects district and scenario context. Vehicles do not respawn/reset without an explicit world rule. Removal requires a recorded reason and route update.

Persistent state may include:
- Stable vehicle instance ID and archetype/version.
- The vehicle instance ID is the persistent identity of one physical vehicle in one world; it is not the archetype ID and is never regenerated from model, registration-like display text, location, transform, scene path or spawn order. The referenced archetype definition ID/version resolves through `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md`; this document does not create a parallel global namespace.
- Journey, cargo-manifest, occupant-assignment and reservation references are owner-scoped records with stable identities and explicit lifecycle. Reassigning a driver, moving regions, unloading cargo or changing vehicle ownership does not create a new vehicle identity. A destroyed/removed vehicle's identity is retired with its history retained, never recycled.
- Vehicle profile/content definition version, vehicle-state record schema, catalog/manifest revision, world-generation revision and game build are separate compatibility dimensions. A missing required archetype/version or cargo-custody reference follows the shared fail-closed policy; optional presentation assets may use only their declared fallback.
- World position, orientation, and region.
- Operational/parked/disabled state.
- Fuel type and quantity.
- Overall 0–100 mechanical condition index and bounded diagnosed fault flags.
- Damage and accessory state.
- Cargo-manifest reference and derived load/capacity summary only; physical carried/in-transit cargo quantity and custody resolve through Inventory, while site-stock and reservation state resolve through Economy/Storage.
- Occupants and reservations.
- Ownership/access state.
- Last meaningful state-change event and version.

Derived/transient state normally includes wheel rotation, suspension animation, dust/smoke particles, camera offset, and temporary audio mix.

Save/load invariants:
- Identity and archetype version remain stable.
- No duplicate vehicle on load or region streaming.
- Cargo and passengers restore exactly once.
- Fuel is neither refunded nor consumed again.
- Disabled/parked vehicles do not silently reset.
- Local and regional systems do not both advance the same journey.
- Travel events are not replayed after load.
- Missing content versions follow explicit compatibility policy; never silently substitute another archetype.
- No MVP save-schema expansion is authorized.

### 15.1 Vehicle state versus cargo and journey ownership — PROPOSED

Vehicle owns the physical vehicle instance/archetype reference, transform/location, fuel, mechanical condition, operational/access state and vehicle-specific repair outcome. Inventory owns physical carried/in-transit item quantity and custody; Economy/Storage owns site stock and reservations; Logistics owns shipment/journey lifecycle, route reference, manifest line references, progress and custody-transition provenance. The vehicle may reference a manifest and derive load/capacity summaries, but cannot persist a duplicate cargo quantity or independently advance a shipment.

World/District owns route topology and durable route access/closure state. Vehicle owns its own traversal/position/operational state; Logistics owns shipment progress and delivery outcome. Occupant person identity and health remain Character/Social and Survival/Health-owned respectively; Vehicle stores occupant assignment references only. Audio/animation/physics presentation does not become a second writer for durable vehicle or cargo state.

A transfer, unload, refuel or journey transition uses one stable transaction/event identity and validates source/destination custody. Region streaming and save/load cannot duplicate a vehicle, passenger, cargo stack, fuel expenditure or completed travel event. This clarifies ownership only; no additional MVP vehicle feature or save-schema expansion is authorized.

## 16. UI and Player Communication

### 16.1 Driving HUD

Keep it minimal. Candidate elements: speed band/readout if useful, fuel gauge and approximate range, overall condition warning, contextual entry/exit/horn/alarm prompts, and passenger/cargo summary when relevant. No permanent telemetry dashboard.

### 16.2 Inspection view

A contextual view may show role/identity, operational state, fuel/range estimate, condition bands and known faults, passenger/cargo capacity, currently possible repair options, and access/ownership restrictions. Distinguish known information from uninspected faults.

### 16.3 Warnings and accessibility

Warnings should be event-driven and actionable: low fuel, critical condition, unsafe/blocked route, capacity exceeded, cannot start, or severe damage affecting operation. Avoid frame-by-frame repetition. Range is an estimate, not certainty.

Controls must be remappable; keyboard/mouse and controller must both work. Critical information cannot rely on audio or color alone. UI supports localization and Persian RTL. Camera motion and screen shake should be bounded/configurable. Driving remains readable at supported UI scales and resolutions.

## 17. Balance and Progression

Vehicles may be acquired through plausible world placement, discovery, trade, repair, community access, or authored rewards. No single path is mandatory. Value depends on actual condition, fuel, access, and role, not only archetype.

Prefer horizontal progression: repair capability, field maintenance, route knowledge, access to different roles, and logistics/community capacity. Avoid a universal ladder where later vehicles are faster, stronger, safer, and larger.

Vehicle use trades time saved against noise/visibility; cargo capacity against route access; passenger protection against fuel/maintenance; speed against stopping distance/collision risk; and reach against stranding risk.

The game remains playable on foot. Vehicles expand options but do not gate essential progression behind a rare vehicle or fuel source. Walking, stealth, local scavenging, and community alternatives remain valid.

## 18. Performance and Technical Constraints

The approved low-end target is approximately Intel Core i3-1005G1, 4 GB RAM, and Intel UHD integrated graphics, with 40 FPS minimum target and 50 FPS preferred. This is a product target, not a proven result.

- Use a small number of active full-fidelity vehicles near the player.
- Use simplified updates for distant parked vehicles and regional journeys.
- Do not run full rigid-body simulation for every unloaded vehicle.
- Use stable collision primitives and bounded contact resolution.
- Avoid per-frame scans of all vehicles, cargo, or route graph nodes.
- Use event-driven state changes and time-sliced regional updates.
- Reuse presentation effects where practical.

The Compatibility Renderer and low-end target favor predictable limited physics. Do not depend on soft-body deformation, many articulated parts, or high-frequency simulation for distant entities.

Benchmark one active vehicle in a representative street, multiple parked vehicles, driving among obstacles/zombies, collision resolution, cargo transfer, region unload/reload, and regional journeys. Record frame-time distribution, CPU, memory, active physics bodies, and conditions. Editor smoothness alone does not prove target performance.

## 19. Validation and QA Plan

### Handling
- Test keyboard/mouse and controller.
- Test acceleration, braking, reverse, steering, parking, and tight turns.
- Verify classes feel distinct and camera remains readable.
- Verify low-speed precision and understandable high-speed risk.
- Verify no unexpected flip/spin during ordinary use.

### Fuel and condition
- Test partial refueling, interruption, insufficient stock, full tank, empty tank, recovery, save/load, and region transition.
- Reconcile source and tank quantities exactly.
- Verify no free fuel through reload/repeated interaction.
- Verify each degradation event has a cause.
- Test repair prerequisites and resource/time consumption.
- Ensure critical faults are communicated and parked vehicles do not degrade without cause.

### Cargo and passengers
- Test capacity boundaries and incompatible cargo.
- Test interrupted transfer and cancellation.
- Verify unique cargo custody.
- Test seat assignment, entry/exit, and passenger capacity.
- Test injured passenger handling only after health integration.
- Verify occupants and cargo restore exactly once.

### Collision, zombies, and routes
- Test impact classes and one-time vehicle/occupant consequences.
- Verify zombies cannot cross vehicle bodies, including damaged/overturned states.
- Verify sound attraction, alarm behavior, and weather masking follow approved contracts.
- Test clearance/access restrictions, blocked routes, detours, and route persistence.
- Verify no teleportation through obstacles.
- Verify local/regional journeys cannot complete twice.

### Performance and persistence
- Profile active/inactive vehicle counts separately.
- Test save/load with multiple vehicles and cargo.
- Test region streaming and reconstruction.
- Test deterministic travel reconciliation and long-duration simulation.
- Benchmark on target hardware before claiming the performance target is met.

## 20. Explicit MVP 0.1 Boundary — Unchanged

The approved MVP 0.1 is the small authored connected vertical slice defined in MVP.md.

**Vehicles and the full transportation system are explicitly outside MVP 0.1.** This document does not add:
- Drivable vehicles or entry/exit.
- Fuel, refueling, or fuel inventory.
- Vehicle repair, maintenance, or mechanical condition.
- Vehicle cargo or passenger transport.
- Vehicle collision gameplay or towing.
- Community fleets or transport jobs.
- Vehicle alarms or vehicle-specific sound gameplay beyond any already-approved MVP sound requirement.
- Vehicle persistence or vehicle-related save-schema changes.
- Regional vehicle travel simulation.

The MVP remains focused on one small connected neighborhood, basic player movement/camera, limited buildings, scavenging/inventory, one zombie archetype, basic survival, one safehouse, and reliable save/load.

Any MVP change requires separate review and explicit Product Owner approval.

## 21. Open Design and Engineering Work

Delegated future work:
1. The three archetypes and their baseline capacities, fuel, speed bands and operating modifiers are specified in Sections 4–6; remaining work is instance count/placement and prototype validation of those proposed values.
2. Prototype simplified driving under the approved elevated camera.
3. Define collision classes and obstacle interaction.
4. Prototype-validate the defined litre-based fuel representation, bounded modifiers and approximate 250 km full-tank baseline; do not add fuel grades or per-frame consumption.
5. Prototype-validate the single 0–100 vehicle condition index and discrete diagnosed fault flags; do not add separate component durability meters.
6. Validate shared-item repair inputs, costs, capability and facility requirements against Crafting/Item Catalog; do not create a vehicle-only parts catalog.
7. Coordinate cargo custody/transfers with inventory and economy.
8. Coordinate passenger safety/injury with character health.
9. Define vehicle sound events with zombie perception.
10. Define route compatibility and obstruction data with world navigation.
11. Define regional transport inputs/outputs with simulation and community systems.
12. Validate persistence without changing MVP save scope.
13. Benchmark physics, active vehicle count, and regional abstraction on target hardware.

Escalate to the Product Owner before approving materially new vehicle classes, exact fuel scarcity/consumption/repair costs, vehicle theft, armed vehicle combat, vehicle construction, complex recovery, MVP inclusion, or save-schema expansion.

## 22. Definition of Done

The full-game design is ready for implementation planning when:
- Approved GDD vehicle decisions are preserved without contradiction.
- Each archetype has a distinct justified role.
- Driving is readable from the approved camera.
- Fuel creates planning choices without excessive micromanagement.
- Condition and repair are causal, bounded, and understandable.
- Cargo/passenger transfers have clear capacity and custody rules.
- Collision and occupant consequences have authoritative owners.
- Zombie sound attraction follows approved perception rules.
- Vehicle bodies remain movement obstacles to zombies.
- Route compatibility prevents invalid access and teleportation.
- Community transport requires real vehicles, drivers, fuel, capacity, and time.
- Local and regional travel reconcile without duplicate consequences.
- Persistence preserves identity, condition, fuel, cargo, passengers, and journey state.
- UI communicates actionable information without mechanical-dashboard burden.
- Performance is measured on target hardware.
- MVP 0.1 remains unchanged.

**Guiding principle: A vehicle should extend what the player can attempt—not remove the danger, cost, and judgment that make survival meaningful.**
