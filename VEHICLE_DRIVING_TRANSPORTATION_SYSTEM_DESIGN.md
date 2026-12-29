# AFTER ZERO — Vehicle, Driving & Transportation System Design

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Scope: Full-game design proposal. No implementation authorization and no MVP 0.1 expansion.
- Baseline: GDD.md, MVP.md, ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md, CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md, WORLD_DISTRICT_BIBLE.md, WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md, WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md, ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md.

> This document expands the already-approved vehicle direction in the GDD. Existing approved decisions are distinguished from proposed details. No exact vehicle roster, real-world brand, fuel rate, price, damage threshold, or new canon is established here.

---

## 1. Purpose and Design Pillars

Vehicles extend the player's practical reach across a compact, connected fictional town. Journeys should feel meaningful without requiring excessive travel distances. They create meaningful choices around distance, load, time, noise, access, risk, and maintenance. They must not replace the core survival experience or turn the game into a detailed automotive simulator.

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

The following remain proposals: vehicle classes; driving inputs and handling; fuel representation; mechanical condition bands; repair tiers and parts families; passenger seating and cargo capacity; collision and rollover behavior; keys, locks, and recovery; community fleets and transport jobs; UI, tuning values, persistence fields, and QA thresholds.

No proposal becomes canon merely by appearing in this document.

## 3. System Ownership and Integration Contracts

| Concern | Authoritative owner | Vehicle system contract |
|---|---|---|
| Vehicle identity and runtime state | Vehicle system | Owns archetype, instance, condition, fuel, seats, cargo limits, operational state |
| Player input | Player/controller | Supplies driving and interaction requests |
| World time | SimulationClock | Supplies authoritative elapsed time |
| Fuel and stock | Inventory/economy | Validates and reconciles fuel transfer/consumption |
| Cargo | Inventory/logistics | Enforces capacity and unique custody |
| Zombie hearing | Zombie AI/perception | Receives engine, impact, horn, and alarm sound events |
| Weather/surface context | Environment | Supplies surface and visibility context |
| Collision geometry | Physics/world | Reports bounded contact and impact context |
| Occupant health | Character/health | Resolves occupant injury exactly once |
| Routes and estimates | Navigation/regional simulation | Supplies route status, distance, access, and travel estimates |
| Community authority | Community/faction | Validates driver, passenger, ownership, permissions, and assignments |
| Persistence | Save layer | Serializes authoritative state once |

### 3.1 Single-writer and reconciliation rules

Every persistent vehicle field has one authoritative writer. Consumers may receive events such as impact, engine start, fuel consumed, or cargo loaded, but may not independently repeat the originating state change.

- Fuel is deducted once from the correct source.
- Cargo exists in exactly one custody location at a time.
- One collision creates one impact resolution, not repeated damage every frame.
- Regional travel completion cannot also move the same group through local simulation.
- Save/load cannot replay fuel consumption, cargo transfer, breakdown, or journey completion.

## 4. Vehicle Role Taxonomy

The full game should use a compact, role-based roster. These are proposed families, not a commitment to include every family in the first release.

| Proposed family | Primary utility | Trade-off |
|---|---|---|
| Compact passenger vehicle | Low-profile local travel and a small passenger group | Limited cargo and rough-route access |
| General passenger vehicle | Balanced passenger and cargo utility | Moderate fuel use and limited protection |
| Utility/pickup vehicle | Flexible cargo and equipment transport | Exposed cargo and larger profile |
| Van/light cargo vehicle | High enclosed cargo capacity | Bulkier handling and restricted access |
| Heavy transport vehicle | Large loads and community logistics | High fuel demand, difficult maneuvering, route restrictions |
| Two-wheeled/light mobility vehicle | Narrow access and low resource demand | Very limited cargo/passenger capacity and high rider exposure |
| Specialized service vehicle | A justified authored role such as medical, maintenance, or recovery | Scarcity, specialist upkeep, or limited availability |

Roster rules:
- Prefer a few strongly differentiated vehicles over many cosmetic variants.
- Each archetype must have a clear gameplay role.
- Variants should share data and systems where possible.
- A rare vehicle must not be a universal upgrade.
- Distribution should reflect district identity, pre-collapse use, and post-collapse scarcity.
- Do not introduce a vehicle solely to justify a new subsystem.

Each vehicle definition should identify a stable archetype ID and content version, display/localization data, role tags, visual/audio references, handling profile, seats, cargo capacity, fuel compatibility/capacity, condition profile, noise profile, collision/access tags, and world distribution constraints.

### 4.1 Default first-release vehicle shortlist — Proposed

Use only three vehicle roles in the default full-game release:
1. **Compact passenger car:** local travel, two to four occupants depending on the authored archetype, modest cargo, good access through narrow streets.
2. **Light utility van:** flexible enclosed cargo and equipment transport; bulkier handling and restricted access compared with the compact passenger car.
3. **Heavy service vehicle:** one rare authored vehicle for a specific logistics/recovery/maintenance role; high fuel demand, poor maneuverability and strict route access.

Do not ship separate compact/general passenger classes, pickup variants, motorcycles or a full fleet of specialist service vehicles in the default release. Those families remain optional content only if a distinct scenario or measured gameplay need justifies them. No vehicle should be a mandatory key to reach a main-story destination.

### 4.2 Initial vehicle data baseline — Proposed

The three roles below are the only default full-game vehicle archetypes. The broad family list above is a taxonomy reference, not an instruction to ship seven classes.

| Archetype ID | Seats | Cargo limit | Fuel capacity | Baseline consumption | Handling envelope |
|---|---:|---:|---:|---:|---|
| `vehicle.compact_passenger` | 4 | 180 kg | 45 L | 8–11 L/100 km | low profile; tight access; top speed target 80 km/h |
| `vehicle.light_utility_van` | 2–4 | 450 kg | 65 L | 10–14 L/100 km | enclosed cargo; wider turning circle; top speed target 70 km/h |
| `vehicle.heavy_service` | 2 | 900 kg | 90 L | 18–25 L/100 km | rare authored service role; restricted streets; top speed target 55 km/h |

These are simplified gameplay envelopes, not licensed vehicle specifications. Fuel consumption is measured per traveled distance and adjusted only by bounded load/speed/condition factors. Do not add a second fuel class or separate petrol/diesel chemistry. Remaining range is estimated from current fuel, recent consumption and load; it is never a guaranteed route promise.

All three archetypes use the single catalog identity `item.material.fuel`; one item unit is 1 L and inventory weight is 0.75 kg/L. Vehicle fuel is a reserved/consumed quantity from this shared item class, not a second vehicle-only inventory. A transfer or refuel operation must be atomic and cannot create fuel. Fractional volume is supported in 0.05 L increments so short urban trips and partial refueling reconcile with the catalog; internal tank state must not be rounded to whole liters.

**Initial control and handling targets**
- Low-speed maneuvering: 0–15 km/h; normal travel: 15–45 km/h; high-speed travel: above 45 km/h, within each archetype's cap.
- Reverse is capped at 8 km/h for the compact car and van, and 5 km/h for the heavy service vehicle.
- Full-load consumption modifier is initially +15% to +25%; sustained high-speed driving is initially +10% to +20%. Apply only one modifier per causal factor and cap combined consumption uplift at +40%.
- A valid trip estimate includes distance, expected fuel, route access, load and condition. The world map scale and city traversal time remain Blockout measurements, not assumed kilometer distances.

**Condition and repair data**
- Condition is 0–100 and maps to five bands: Good 80–100, Worn 60–79, Damaged 35–59, Critical 1–34, Inoperable 0.
- Bands communicate function; subsystem condition is tracked only when it changes starting, steering/braking, visibility/access or power.
- A single collision/repair event cannot apply the same condition loss twice. No passive parked-vehicle decay.
- Initial prototype repair targets: emergency repair restores at most 10 points to one eligible subsystem; workshop repair restores at most 25 points. Both require a declared part, tool, work time and compatible facility. These values are test defaults, not final economy costs.
- A vehicle cannot become permanently unusable from ordinary travel alone without a communicated cause and a recoverable alternative.

**Cargo and passenger contract**
- Weight is the hard capacity limit. Coarse cargo tags may prevent oversized or unsafe loads; no exact trunk placement simulation.
- Occupants count against seats, not cargo weight. Injured passengers use the same health/medical authority as on-foot characters.
- Cargo has one custody owner during loading, transit, unloading and save/load; passenger state has one vehicle-seat owner.
- Heavy service vehicles cannot use narrow/local-only routes unless the authored route clearance explicitly permits them.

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

A vehicle stores one shared compatible fuel class, current quantity in liters, capacity, and a simple validity state. All three default vehicle roles use this same fuel class; separate gasoline/diesel grades, octane, additives and fuel chemistry are excluded. The UI may show a gauge and approximate remaining range; range is an estimate, not a guarantee.

### 6.3 Consumption factors

Consumption may depend on:
- Vehicle class and base profile.
- Distance traveled.
- Sustained high speed or aggressive acceleration.
- Cargo/passenger load within bounded limits.
- Mechanical condition when a defined fault justifies it.
- Idling only if meaningful and not burdensome.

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

Fuel must not respawn because the player leaves, reloads, or waits. Communities cannot dispatch vehicles without reserving sufficient fuel or a valid abstract travel allowance. No exact abundance, starting quantity, or consumption rate is approved here.

### 6.6 Empty tank

An empty tank disables powered travel but does not destroy the vehicle. The vehicle can be exited and left persistently disabled. Pushing or recovery is permitted only for supported classes and methods. An engine-off vehicle does not emit continuous engine noise.

## 7. Mechanical Condition and Reliability

### 7.1 Minimal condition model

A compact proposed model may track:
- **Overall condition:** summary state.
- **Engine/powertrain:** starting and sustained powered movement.
- **Mobility/running gear:** steering, braking, and wheel function.
- **Body/glass:** protection, access, visibility, and presentation.
- **Electrical/accessory state:** lights, alarm, and supported accessories.

These are abstractions, not a requirement to expose every subsystem.

### 7.2 Condition bands

Candidate UI bands: Good, Worn, Damaged, Critical, Inoperable. Exact thresholds and whether every domain uses all bands require testing. Communicate practical consequences, not only a percentage.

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

Proposed repair tiers:

| Tier | Intended use | Limits |
|---|---|---|
| Field check | Inspect and identify a fault | Does not restore major damage |
| Emergency repair | Restore limited mobility/basic function | Temporary or restricted |
| Workshop repair | Restore a defined subsystem | Requires parts, capability, facility, and time |
| Specialist recovery | Handle severe immobilization | Rare service, equipment, or community capability |

Repairs may be partial. Outcomes must be predictable before resources are committed. Basic valid repairs should not randomly consume rare materials and fail without warning.

Potential parts families: general mechanical materials, mobility/running-gear parts, electrical components, body/glass/access components, and service consumables. Avoid individual bolts, hoses, fuses, and fasteners unless a specific loop justifies them. Reuse economy/crafting standards.

Maintenance is prompted by condition or known need, not arbitrary timers. Do not make upkeep a recurring full-time task.

### 8.1 Recovery and towing

A disabled vehicle may be moved by a compatible recovery vehicle or authored service. Recovery requires access, capability, and a valid route. Towing cannot pass through obstacles or bypass route restrictions. A community recovery job requires people, equipment, time, and route access. Avoid complex rope physics by default; use a bounded attachment/movement contract.

An unrecoverable vehicle may remain a persistent world obstacle until a valid removal rule applies.

## 9. Cargo, Inventory, and Loading

### 9.1 Capacity

Vehicle cargo uses understandable limits. Weight is primary, consistent with the player's inventory. Coarse volume/category restrictions may apply where shape matters.

Each vehicle defines weight limit, optional coarse volume, enclosed/exposed status, access points, oversized-cargo tags, and protection profile. Do not simulate exact object placement in trunks or beds without clear gameplay value.

### 9.2 Transfer transaction

A transfer must:
1. Validate source ownership and permission.
2. Validate item quantity and condition.
3. Validate capacity and compatibility.
4. Reserve source quantity.
5. Commit once.
6. Reconcile cancellation, interruption, and destination capacity.

Cargo in transit is not simultaneously available in player inventory, community storage, or the source container.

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

The physics/world layer reports a bounded impact event: vehicle identity, impact location, obstacle class, relative-speed band, direction/severity, condition, and load context. The vehicle system resolves vehicle condition once. The character/health system resolves occupant consequences once. Neither duplicates the other's damage.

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

Local driving uses direct movement and obstacle avoidance. Regional journeys use route-level estimates and outcomes. Both modes must reconcile at transitions. Route planning should respect clearance, explain major detours, allow informed risk where supported, and distinguish last-known information from current authoritative state.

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
- World position, orientation, and region.
- Operational/parked/disabled state.
- Fuel type and quantity.
- Mechanical condition domains.
- Damage and accessory state.
- Cargo custody and contents.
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

The default-scenario roster and fuel abstraction are now proposed:
- Compact passenger car, light utility van, and one rare heavy service vehicle.
- One shared fuel class measured in liters; no grade/chemistry simulation.
- Fuel, cargo, passenger, condition, sound and route state have explicit system owners.
- Vehicles are useful but never mandatory to complete a main-story destination.

Remaining work is prototype/integration validation:
1. Prototype simplified driving under the approved elevated camera.
2. Define collision classes and obstacle interaction.
3. Tune fuel capacity, consumption and range from measured traversal and scarcity scenarios.
4. Validate the minimal mechanical condition model and repair costs.
5. Coordinate repair parts/facilities with crafting and equipment.
6. Coordinate cargo custody/transfers with inventory and economy.
7. Coordinate passenger safety/injury with character health.
8. Validate vehicle sound events with zombie perception.
9. Validate route compatibility and obstruction data with world navigation.
10. Validate regional transport inputs/outputs with simulation and community systems.
11. Validate persistence and benchmark physics/active vehicle count on target hardware.

Do not add vehicle classes, fuel grades, vehicle combat, vehicle construction or complex recovery without a distinct approved product need. MVP 0.1 remains unchanged.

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
