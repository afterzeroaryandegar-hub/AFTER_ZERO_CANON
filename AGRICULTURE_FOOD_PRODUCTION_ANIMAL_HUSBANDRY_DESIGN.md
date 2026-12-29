# AFTER ZERO — Agriculture, Food Production & Animal Husbandry Design

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: GDD.md, DECISIONS.md, MVP.md.
- Related systems: Economy & Resource Distribution, Crafting & Construction, World Environment & Weather, World Simulation, Community Management, Character/Survival, Vehicle/Transportation, World & District.
- Scope: full-product food acquisition, cultivation, husbandry, processing, storage, distribution and community food security.
- MVP boundary: this document does **not** expand MVP 0.1. Agriculture, animal husbandry and production management remain outside the approved MVP.

> This specification translates the approved food-supply direction into a proposed system model. It does not approve crop species, animal species, exact yields, season lengths, food values, nutrition formulas, real-world geography, or a mandatory farming progression path. All quantitative examples and implementation details remain proposed until tested and approved.

## 1. Purpose and design outcomes

Food production is one of several complementary ways communities sustain themselves after the collapse. It should create meaningful long-term planning, settlement identity and resilience without turning the player into a full-time farm manager.

The approved GDD requires food security to emerge from multiple sources:
- cultivation in suitable safehouse or other locations;
- animal husbandry where space and resources permit;
- hunting and gathering from the environment;
- purchasing or trading with human groups.

Production capacity depends on land, water, labor, security and environmental conditions. The system must allow gradual expansion, but must not require daily manual management or repetitive chores.

The intended experience:
- a small plot can provide useful but limited support;
- larger production requires land, water, labor, protection and time;
- different communities can develop different food capabilities;
- food can be stored, processed, transported and traded;
- weather, season, threats and labor availability affect outcomes in understandable ways;
- production failure is possible but should be causal, legible and recoverable;
- the player can delegate routine work and focus on strategic decisions.

## 2. Authority and design constraints

### 2.1 Approved product direction

The following are controlling:
- Food supply uses complementary sources rather than one mandatory source.
- Agriculture and cultivation may occur at safehouses or suitable locations.
- Animal husbandry is possible only where space and resources support it.
- Hunting and gathering remain valid environmental sources.
- Trade and purchase from human groups are valid supply routes.
- Production capacity depends on land, water, labor, security and environmental conditions.
- Production can expand gradually.
- The system must make community food security and planning meaningful.
- The player must not be forced into daily detailed production management or repetitive activity.
- Crafting/construction is medium-depth and practical; avoid excessive recipe chains and specialist micromanagement.
- The environment system can affect agriculture and resource access.
- Community members can be assigned and delegated tasks within the broader community rules.

### 2.2 Explicitly unresolved

Do not assume:
- the country or real-world coordinates of the fictional town;
- climate and default opening-season direction, which are proposed in `WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md`;
- final crop-specific planting windows and yields as approved balance; the compact proposed crop roster and initial seasonal windows are recorded in section 20.1 and remain prototype-tuned;
- fish and wild-food species, exact yields and nutrition values remain unselected. The proposed crop and optional livestock roster is in sections 6.4, 8.2 and 20.1;
- crop yields, growth durations, spoilage rates or nutrition values;
- guaranteed fertile land, reliable irrigation or safe water;
- that all communities can farm or keep animals;
- that every farm must be a large fenced compound;
- that farming is mandatory for survival or the only route to a stable community;
- that animals are automatically tame, domesticated or safe;
- that hunting and gathering can replenish without ecological limits.

### 2.3 Proposal labels

Every species list, field size, yield, process duration, production capacity, food value and threshold in this document is a design proposal. It must not be copied into DECISIONS.md as Approved without the required review.

## 3. Design pillars and non-goals

### 3.1 Pillars

1. **Food security over farm simulation:** the player makes a few meaningful supply decisions, not hundreds of tiny agricultural adjustments.
2. **Multiple viable supply routes:** cultivation complements scavenging, hunting, gathering and trade.
3. **Causal production:** outputs require suitable inputs, time, labor, land, water and conditions.
4. **Visible constraints:** the player can understand why a plot or herd is productive, limited or failing.
5. **Delegated routine:** survivors perform repeated tasks according to assigned priorities and capability.
6. **Environmental coherence:** weather and seasons affect production through a small number of legible factors.
7. **Persistent accounting:** stored food, consumed inputs, harvested output and losses reconcile exactly.
8. **Risk and resilience:** security, contamination, disease, pests, theft and weather can matter, but must not create constant punishment.
9. **Performance-aware simulation:** active farms receive detail; distant farms use aggregated progress.
10. **No mandatory specialization:** a player can sustain a community through a combination of routes.

### 3.2 Non-goals

- A full botanical or livestock biology simulator.
- Per-plant individual simulation across the entire city.
- A large agricultural machinery and vehicle-control game.
- Mandatory crop rotation micromanagement.
- Daily watering clicks for every plant.
- Hundreds of crop varieties and recipes.
- A universal farming skill tree or technology ladder.
- A fully simulated wild-animal ecosystem in MVP.
- Unlimited renewable food sources.
- A new currency or market model.
- Expansion of MVP 0.1.

## 4. Food-system architecture and ownership

The food system coordinates several authoritative domains but must not duplicate their state.

| Domain | Authoritative owner | Food-system relationship |
|---|---|---|
| Food item identity and quantity | Item/Economy | Stores actual food stacks, quality, condition and custody |
| Hunger and consumption | Survival/Character | Determines need and applies food consumption effects |
| Land and plot geometry | World/Construction | Validates usable area, access, placement and structures |
| Weather and season | Environment | Supplies time-consistent environmental conditions |
| Water availability | Economy/Infrastructure | Supplies usable water quantity and quality |
| Labor and skills | Character/Community | Supplies worker availability, capabilities and task assignment |
| Crop process | Agriculture | Owns plot/crop stage, work requirements and expected harvest |
| Animal state | Husbandry | Owns herd identity, health/status, care needs and production state |
| Hunting/gathering | World activity/resource systems | Owns harvestable wild resources and their depletion/recovery |
| Processing and recipes | Crafting/Food Processing | Validates transformation inputs, tools, station and outputs |
| Storage and spoilage | Economy/Storage | Owns stock location, storage conditions, degradation and reservations |
| Trade and transport | Economy/Vehicle | Owns agreements, transfer, custody and route delivery |
| World time | SimulationClock | Owns authoritative time progression |
| Persistence | Save layer | Serializes each authoritative state once |

### 4.1 Single-writer rules

- Crop growth is advanced by the agriculture system using authoritative environment/time inputs.
- Animal care and output are advanced by the husbandry system using assigned labor and environment inputs.
- Food stock is owned by inventory/storage, not by crop plots or UI panels.
- Harvest creates a transaction that transfers output into a valid inventory/storage destination.
- Feeding an animal consumes a real item/resource transaction.
- Food consumption is owned by the survival system and must not be repeated by the farm system.
- A trade or delivery changes stock custody once.
- A save/load operation must not replay a harvest, feeding, slaughter, processing or delivery transaction.

## 5. Food supply model

### 5.1 Complementary supply routes

The system recognizes five broad sources:

1. **Scavenging:** immediate, finite discovery of existing food.
2. **Cultivation:** delayed and planned production from suitable land and inputs.
3. **Animal husbandry:** ongoing care with potential food or material outputs, constrained by feed, water, space and health.
4. **Wild acquisition:** hunting, fishing or gathering where the world supports it.
5. **Trade:** exchange with groups, traders or settlements that have accessible surplus.

No source should be universally best. Each has a different combination of immediacy, reliability, risk, labor, storage demand and scale.

### 5.2 Food security is not just total quantity

A settlement's food status should consider:
- currently usable stock;
- stock reserved for immediate use or agreed obligations;
- population actually present;
- projected demand over a short planning horizon;
- expected harvest or deliveries and confidence in them;
- food quality, safety and suitability;
- storage capacity and expected losses;
- access to water and preparation facilities.

The player-facing summary should answer:
- Is there enough food now?
- Is supply likely to remain adequate over the next planning period?
- Which source or constraint is causing a shortage?
- What action would materially improve the situation?

Avoid presenting a dense nutritional spreadsheet as the default view.

### 5.3 Supply status

Proposed summary bands:
- Stable;
- Adequate but limited;
- At risk;
- Shortage;
- Critical.

The bands are informational summaries, not new survival thresholds. Exact calculation and time horizons require balancing.

## 6. Cultivation and crop plots

### 6.1 Plot eligibility

A plot is a managed production area with:
- stable plot ID;
- location and usable area;
- soil or substrate suitability classification;
- water access or assigned water supply;
- sunlight/exposure category where relevant;
- access and workability;
- security status;
- current crop plan and process state;
- assigned labor/work order;
- environmental modifiers.

A plot must not become productive merely because the player places a visual garden object. The system validates site suitability and required inputs.

### 6.2 Plot scale

Proposed scale tiers:
- **Small plot:** low setup cost and modest output; suitable for a safehouse yard or small protected space.
- **Community plot:** greater output, more labor and water demand; needs a more secure and organized location.
- **Field-scale area:** significant capacity and exposure; requires a suitable site, logistics, labor and protection.

These tiers are a planning abstraction, not a final land-area measurement. Exact sizes and yields remain open.

### 6.3 Crop lifecycle

Proposed lifecycle:
1. Site prepared
2. Ready for planting
3. Planted
4. Establishing
5. Growing
6. Ready for harvest
7. Harvested
8. Fallow / cleanup / next-cycle preparation

Optional states such as damaged, stressed or failed may be used only when a meaningful cause exists and the player can understand it.

### 6.4 Crop definitions

A crop definition should include:
- stable crop ID and content version;
- localized name and category;
- accepted plot/soil suitability;
- planting window or environmental range;
- water requirement profile;
- approximate growth duration;
- labor requirements by stage;
- expected yield band;
- harvest output item(s);
- storage and perishability metadata;
- processing options;
- environmental stress tolerances;
- failure conditions and recovery options;
- seed return or propagation behavior, if applicable.

No species or exact value is approved by this template.

**Recommended compact crop roster for the temperate four-season town:**
- **Potato:** dependable calorie crop; plant in spring and harvest in late summer/early autumn; suitable for storage and community-scale plots.
- **Cabbage:** cool-season crop; use spring and late-summer planting windows for fresh harvests across the year.
- **Carrot:** root crop with practical storage value; use spring or late-summer planting windows.
- **Dry bean:** protein source with storable dried output; plant after the main spring cold period and harvest in early autumn.
- **Wheat:** optional South Edge field crop for later community production; not a requirement for the player's first safehouse. It is not part of the default player-facing crop loop.

This is a deliberately short roster. Do not add many near-identical vegetables. Crop-specific planting windows and yields remain tuning data; all crops must be able to fail or produce less when water, weather, labor or plot conditions are inadequate.

### 6.5 Growth model

Growth should be advanced through bounded time steps or scheduled stage transitions, not per-frame simulation of every plant.

A simplified model may use:
- crop stage;
- elapsed valid growth time;
- water sufficiency band;
- temperature/season suitability;
- sunlight/exposure band;
- plot condition;
- severe disturbance or damage flags.

Avoid independent hidden modifiers that stack unpredictably. A crop should not fail because of a long chain of invisible penalties.

### 6.6 Watering and labor

The default interaction should be assignment and planning, not repetitive manual watering.

Proposed rules:
- a plot with a reliable water source can receive routine watering through assigned work;
- a plot without water access may require manual or scheduled water delivery;
- water consumption is recorded against actual available stock;
- labor tasks are queued and completed by eligible survivors;
- missed work should create a visible delay or manageable stress before total failure, unless a severe external event occurs.

Water quality and treatment requirements are owned by the water/resource system; agriculture must not declare contaminated water safe.

### 6.7 Harvest

Harvest is an explicit transaction:
1. Validate plot is harvestable.
2. Validate worker/player access and available destination capacity.
3. Determine output from crop definition, stage and approved modifiers.
4. Commit output into inventory or storage.
5. Mark the crop cycle harvested.
6. Record seed/by-product outputs if the crop definition supports them.

If storage is full, the system must offer a valid alternative or leave the crop unharvested. It must not silently delete output or create items in an invalid location.

## 7. Soil, fertility and land management

The full game may use a compact soil suitability model rather than detailed chemistry.

Proposed factors:
- soil suitability band;
- prior use/depletion;
- contamination or damage;
- drainage/water retention category;
- maintenance/conditioning status.

Rules:
- soil quality changes only through supported actions or world events;
- repeated planting may reduce productivity if a later approved model requires it;
- composting or soil improvement can restore some capacity if supported by a real recipe/input;
- no invisible permanent degradation should occur without player-facing explanation;
- soil state must be persistent at the plot level, not individually per square meter.

Do not add pH, nitrogen, phosphorus, potassium or detailed laboratory management unless prototype evidence proves a compelling gameplay benefit.

## 8. Animal husbandry

### 8.1 Eligibility and scope

Animal husbandry is optional and conditional. It is only available where the settlement has suitable space, water, feed, labor, containment and security.

Animals are not free food containers. Their ongoing care consumes resources and creates responsibilities.

### 8.2 Proposed husbandry categories

**Recommended optional species set:**
- **Chickens:** small egg production and occasional meat; low space requirement but vulnerable to predators and feed shortages.
- **Goats:** milk and occasional meat; require more space, water and care than chickens.

No cattle, pigs, horses, breeding genetics or large livestock economy are required for the first full-game content envelope. Animals are a late community capability, not a mandatory player system.
- companion or utility animal only if it provides a meaningful approved experience.

The recommended optional livestock candidates are chickens and goats. Their inclusion is scenario-dependent and not mandatory for the first release. Avoid introducing many species with near-identical mechanics.

### 8.3 Animal group model

For performance and manageable content, animals may be represented in small groups/herds rather than individually simulated at all times.

A group record may contain:
- stable group ID;
- species/archetype ID and version;
- count;
- location/enclosure;
- health and condition band;
- age or production stage band where relevant;
- feed and water status;
- care/handling status;
- current production readiness;
- last care and production timestamps;
- disease/quarantine flags if a future approved health model requires them.

Individual animal identity is reserved for animals with narrative or gameplay importance.

### 8.4 Care loop

Proposed care responsibilities:
- provide appropriate feed;
- provide clean water;
- maintain enclosure and access;
- monitor health and injury;
- protect from predators, threats and theft;
- assign labor for routine care;
- collect output when available.

The player should primarily set a care policy and respond to exceptions. Routine work should be delegated.

### 8.5 Production and reproduction

- Output is conditional on animal state, age/production stage, care, feed, water and time.
- No output is generated if the group lacks required conditions.
- Reproduction, if included, must be bounded and tied to capacity and care.
- Population cannot grow without limit; enclosure, feed, water and labor constrain it.
- Production must not create a self-sufficient infinite loop without ongoing inputs and maintenance.
- Exact yield, intervals and reproduction rules remain unresolved.

### 8.6 Animal welfare and tone

The game may portray animal death, injury and slaughter as part of survival, but presentation should remain consistent with the approved serious, grounded tone. Avoid gratuitous detail or turning animal handling into a shock spectacle.

If slaughter or processing is implemented, it must be a clear player/community action with appropriate time, labor, tool and output rules. It must not happen automatically as a hidden background calculation.

### 8.7 Disease and quarantine

Do not create an expansive veterinary simulation. If animal illness is later included:
- use a small number of legible condition states;
- define plausible transmission/contamination only where relevant;
- provide a clear response or isolation option;
- do not reuse human zombie infection rules;
- avoid invisible losses that cannot be diagnosed or mitigated.

Animal health scope is proposed and requires separate review if it materially changes survival balance.

## 9. Hunting, fishing and gathering

### 9.1 Wild resource model

Wild food sources are tied to world location, season, ecological availability and disturbance. They must not function as unlimited repeatable containers.

Potential activities:
- gathering edible plants or fruit;
- hunting wildlife;
- fishing where water bodies and world design support it;
- collecting other naturally available food resources.

The final activity roster depends on the chosen world geography and authored content.

### 9.2 Resource depletion and recovery

- Harvest reduces a local resource pool or marks a finite node as depleted.
- Recovery is time- and environment-dependent and may be limited by repeated harvesting.
- Noise, visibility, exposure and travel risk may affect the activity.
- Hunting may create sound stimuli if the weapon/action emits an approved gameplay sound.
- A harvested animal or resource node must not reappear immediately without a valid ecological cause.
- Distant areas may update aggregate availability rather than simulate each plant or animal.

### 9.3 Skill and equipment

Equipment and capability may affect access, efficiency or safety, but avoid a mandatory skill gate for basic gathering. Any tool requirement must be visible before the player commits.

## 10. Food processing, preparation and preservation

Food processing belongs to the Crafting/Food Processing domain and uses real item transactions.

Potential process families:
- cleaning and preparation;
- cooking;
- drying or smoking;
- salting or other preservation;
- packaging and storage;
- water treatment for food preparation where relevant.

The final methods depend on world resources, content and balance. Do not assume access to industrial refrigeration or utilities after collapse.

### 10.1 Recipe contract

A food process definition may include:
- stable recipe ID and version;
- input item IDs and quantities;
- accepted substitutes;
- required tool/station;
- required water/fuel/energy;
- labor and time;
- output item and quantity;
- quality/condition outcome;
- contamination or failure conditions;
- storage requirements;
- noise/smell/heat risk tags if gameplay-supported.

### 10.2 Cooking and safety

- The UI should clearly show required inputs and expected output.
- Unsafe or contaminated inputs must not silently become safe.
- Food safety rules should be simple and learnable.
- Cooking must not become an obligatory click-by-click routine for every meal.
- Food effects are owned by the survival system; processing defines the resulting item, not the hunger formula.

### 10.3 Preservation

Preservation extends usable storage life only when a valid process and storage condition exist. It does not create food or guarantee indefinite preservation.

Any freshness/condition model must align with the Economy document. Avoid two competing spoilage clocks.

## 11. Storage, distribution and food logistics

### 11.1 Storage

Food storage is owned by the economy/storage system. Agriculture and husbandry deliver output into valid storage locations.

Storage definitions may include:
- capacity;
- food-compatible tags;
- environmental protection;
- security/access rules;
- contamination risk;
- temperature or preservation category where implemented;
- ownership/settlement association.

### 11.2 Stock reservation

Food may be reserved for:
- current community consumption;
- medical or special needs if separately defined;
- work crews or expeditions;
- trade commitments;
- seed/feed allocation;
- emergency reserve.

Reservations must be visible to the system that owns the stock. The same unit cannot be promised to multiple uses.

### 11.3 Distribution

Community distribution should be automated under a simple policy:
- routine consumption based on population and approved need rules;
- emergency reserve policy;
- priority allocation for exceptional conditions only where justified;
- player intervention for strategic changes, not every individual meal.

Do not introduce starvation micro-management by requiring the player to assign each food item to each survivor.

### 11.4 Transport

Food transport uses the vehicle/logistics system:
- cargo capacity and weight;
- route access and travel time;
- spoilage or condition risk where relevant;
- security and theft risk;
- delivery confirmation and custody transfer.

A completed journey must not duplicate food stock at origin and destination.

## 12. Community food security and autonomy

### 12.1 Player role

The player should make high-level decisions:
- which supply routes to prioritize;
- whether to invest in a plot, enclosure or processing facility;
- how much labor to assign;
- whether to maintain an emergency reserve;
- whether to trade surplus or keep it;
- whether to accept the risk of an exposed production site.

The player should not need to:
- water every individual crop manually;
- feed each animal one by one;
- approve every harvest;
- move every food item between containers;
- supervise every routine production tick.

### 12.2 Delegation

Work tasks may include:
- prepare plot;
- plant;
- water/maintain;
- inspect;
- harvest;
- feed animals;
- clean enclosure;
- collect output;
- process food;
- move stock to storage.

Tasks must respect worker availability, capability, location, safety, priority and assigned schedule. A task cannot be marked complete if required inputs or destination capacity are missing.

### 12.3 Autonomy and exceptions

Survivors may continue routine tasks according to community policy. Player attention is requested for meaningful exceptions:
- critical water/feed shortage;
- plot damaged or inaccessible;
- harvest at risk;
- storage full;
- serious animal health/security issue;
- production site threatened;
- a major trade or allocation decision.

Routine success should be summarized, not reported as a stream of trivial notifications.

## 13. Environmental integration

Agriculture consumes environment state; it does not create its own calendar or weather model.

Relevant inputs may include:
- season and seasonal phase;
- temperature;
- precipitation;
- water availability;
- sunlight/daylight category;
- soil moisture/suitability;
- severe weather and local damage.

Rules:
- The Environment system owns authoritative weather, season and temperature.
- The water/resource system owns water stock and quality.
- Agriculture applies only crop-specific environmental suitability rules.
- The same environmental condition must not be applied twice through both a global multiplier and a local plot modifier.
- The default opening season and climate are the Proposed early-autumn/temperate baseline in the Environment and Truth Ledger documents; crop-specific planting suitability follows section 20.1 and remains subject to prototype validation.
- The approved temperature boundaries for human survival are not automatically crop thresholds.

### 13.1 Weather events

Severe weather may damage exposed plots or disrupt work only if the event and impact are defined, visible and testable. Avoid random total crop loss as an arbitrary difficulty event.

### 13.2 Seasonal planning

The UI may show a planting suitability forecast or seasonal warning when the world provides that knowledge. Forecast certainty should match the information available in the game world. Do not show exact future weather if the setting has no reliable forecasting source.

## 14. Security, contamination and disruption

Food production sites may face:
- zombie intrusion;
- human theft or conflict;
- animal escape or predation;
- fire or structural damage;
- water contamination;
- crop damage or storage failure.

These risks should be selective and causal. Do not roll random losses every day simply to keep the player busy.

### 14.1 Protection

Possible protection measures:
- fencing and access control;
- lighting or watch coverage;
- enclosed animal areas;
- storage security;
- safe water handling;
- distance from major threat routes.

Protection consumes materials, labor and maintenance. It should reduce defined risks rather than make a site invulnerable.

### 14.2 Contamination

If contamination exists, it must have:
- a plausible source;
- a detectable or discoverable indicator;
- a defined affected scope;
- a response path;
- a rule for whether treatment is possible.

Do not make contamination a hidden random property on every food item.

## 15. Balance framework

The food system must support multiple community sizes and strategies without requiring a universal optimal farm.

Balance variables include:
- population and daily food demand;
- accessible scavenging supply;
- crop cycle duration and yield;
- land and water availability;
- labor hours and competing tasks;
- animal feed and care costs;
- storage capacity and spoilage;
- trade route reliability;
- environmental suitability;
- production site security.

### 15.1 Balance goals

- Small settlements can survive through a mixed supply strategy.
- Farming is useful over time but not an instant solution.
- Animal husbandry is a commitment, not free passive output.
- Trade and scavenging remain relevant after agriculture is established.
- A failed crop cycle creates a setback, not automatic campaign failure.
- No one crop, animal or location dominates all strategies.
- The player can understand why projected supply is insufficient.
- A community can recover from moderate disruption with planning and effort.

### 15.2 Scenario matrix

Balance should be tested across:
- small vs medium community;
- secure vs exposed production site;
- water abundance vs water scarcity;
- favorable vs unfavorable season;
- low vs high labor availability;
- reliable vs disrupted trade;
- mixed supply vs agriculture-heavy strategy;
- crop loss or storage failure;
- temporary population increase;
- long travel or expedition demand.

Exact numerical values are not specified here and must be established through simulation and playtesting.

## 16. UI and player feedback

The UX/UI specification owns overall information architecture. Proposed food UI should prioritize decision-relevant summaries.

### 16.1 Settlement overview

Show:
- current usable food stock;
- estimated supply horizon or status band;
- active production sources;
- expected near-term harvest/delivery with confidence;
- critical constraint (water, land, labor, security, storage);
- actions that can address the constraint.

Do not display false precision when forecasts are uncertain.

### 16.2 Plot view

Show:
- plot name/ID as player-facing localized name;
- current crop and stage;
- suitability/status;
- water and labor status;
- expected harvest window or a broad estimate;
- current blocker or required action.

### 16.3 Animal group view

If implemented, show:
- group type and count;
- care status;
- feed/water adequacy;
- enclosure/security state;
- production readiness;
- actionable exception.

### 16.4 Notifications

Use low-frequency summaries for routine progress. Interrupt only for urgent and actionable exceptions. Notifications must not become a daily chore list.

## 17. Persistence and save/load

Persist authoritative state:
- plot identity and location;
- crop archetype/content version;
- crop stage and valid progress basis;
- soil/plot condition where implemented;
- assigned work orders and reservations;
- animal group identity, count, location and care/health state where implemented;
- food output and stock through the inventory/storage system;
- resource depletion and recovery state for harvested wild nodes;
- production facility state;
- pending transactions and delivery state as owned by their systems.

Rules:
- Store stable IDs and versioned definitions; do not serialize scene nodes or live object references.
- A harvest transaction must be idempotent.
- A process completion cannot produce output twice after load.
- A feeding transaction cannot consume feed twice.
- In-transit cargo has one custody owner.
- Restore validation occurs before mutating the live session.
- Unknown content versions fail safely or use an explicitly approved compatibility rule; no speculative migration is allowed.
- Distant production can be advanced by elapsed authoritative time using deterministic, bounded calculations.

## 18. Simulation and performance

The target hardware is a low-end Windows PC baseline. Food production must not add expensive per-frame simulation.

Proposed fidelity tiers:
- **Active/local:** nearby plots, visible animals and active tasks update at gameplay-relevant detail.
- **Near settlement:** crop and animal groups advance through scheduled or coarse intervals.
- **Distant/inactive:** production advances through aggregate state transitions when the region is evaluated.

Rules:
- no per-frame crop growth;
- no individual simulation for every plant;
- no unbounded animal AI in distant regions;
- no large population of physics-enabled animals without profiling;
- use deterministic schedules and compact state;
- update only when a meaningful input or time boundary requires it;
- profile with representative community and world activity.

## 19. QA and validation

### 19.1 Functional tests
- A plot cannot be planted at an invalid or inaccessible site.
- Planting consumes the correct seed/input stock once.
- Growth uses authoritative world time and environment inputs.
- Missing water/labor produces a defined and visible outcome.
- Harvest creates output exactly once.
- Full storage prevents silent loss or duplication.
- Animal care consumes real inputs and respects group capacity.
- Production does not continue when required conditions are absent.
- Wild resource harvesting updates depletion state.
- Food processing consumes inputs and creates outputs atomically.
- Trade and transport transfer custody exactly once.
- Load/restore does not replay completed work or transactions.

### 19.2 Balance tests
- Mixed supply strategies can sustain representative settlement sizes.
- Farming-heavy strategy has meaningful constraints.
- Animal husbandry does not create unlimited net resources.
- Seasonal and weather variation remains survivable and legible.
- A single bad harvest does not force an unavoidable failure state.
- Player workload remains strategic rather than repetitive.

### 19.3 Persistence tests
- Save during each crop stage and restore correctly.
- Save with queued, active, paused and completed work orders.
- Save before and after harvest commit.
- Save with animal care due and with a shortage state.
- Save during transport and verify one custody location.
- Test corrupted or unknown versions with fail-closed behavior.

### 19.4 Performance tests
Record target hardware, active plots, animal group count, settlements, scheduled jobs, world simulation state, frame time, memory and save duration. Compare active, near and inactive regions. Do not claim performance readiness without target-machine evidence.

## 20. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Farming becomes mandatory | Restricts player freedom | Multiple viable food sources |
| Daily micro-management | Repetitive workload | Delegation and exception-based alerts |
| Infinite production loops | Breaks economy and scarcity | Real inputs, capacity and bounded output |
| Hidden crop failure | Player distrust | Visible causes and recovery options |
| Animals become free passive resources | Balance collapse | Feed, water, labor, space and care costs |
| Spoilage logic duplicated | Inconsistent food state | Economy owns stock condition |
| Weather creates arbitrary loss | Unfair punishment | Causal, bounded impacts |
| Distant simulation becomes expensive | Low-end performance failure | Aggregate scheduled updates |
| Food UI becomes a spreadsheet | Cognitive overload | Summary-first information design |
| Production transactions duplicate on load | Item duplication/exploit | Idempotent transactions and save tests |

## 20.1 Proposed production data baseline

This is the initial data-authoring baseline for the selected compact food-production envelope. All values are Proposed and must be tuned through seasonal simulation; they do not alter the approved Hunger/Thirst rates or authorize agriculture in MVP 0.1.

### Content identity crosswalk — Proposed

Use stable domain IDs for crop plots and animal groups, and the shared Item Catalog IDs for physical inputs/outputs. Do not create parallel food items inside the Agriculture system. One seed-item planting unit is the baseline input for one 10 m² plot. The first production baseline uses 10 m² plot increments; a 40 m² community plot requires four planting units. No fractional seed consumption is needed.

| Production entity | Domain ID | Seed/feed input | Physical output item |
|---|---|---|---|
| Potato plot | `crop.potato` | `item.agriculture.seed.potato` | `item.food.crop.potato` |
| Cabbage plot | `crop.cabbage` | `item.agriculture.seed.cabbage` | `item.food.crop.cabbage` |
| Carrot plot | `crop.carrot` | `item.agriculture.seed.carrot` | `item.food.crop.carrot` |
| Dry-bean plot | `crop.dry_bean` | `item.agriculture.seed.dry_bean` | `item.food.crop.dry_bean` |
| Poultry group | `animal.group.poultry` | `item.agriculture.feed.poultry` | `item.food.animal.egg` |
| Goat group | `animal.group.goats` | `item.agriculture.feed.hay` | `item.food.animal.milk`; meat only through an explicit slaughter/processing transaction as `item.food.animal.meat` |

Harvest and animal production commit through one Inventory/Storage transaction. Crop plots and animal groups do not own duplicate physical output stock. If the destination cannot accept the output, the production event remains pending or uses an explicitly authored overflow destination; it must never delete or duplicate output.

Animal drinking-water demand uses the shared `item.water.safe.drink` stock by default; no separate animal-water item class is introduced. A future non-potable source may be used only when the Water owner explicitly marks its quality safe for that animal use. Irrigation water remains a separate water-system request and does not receive the human drinking-water restoration profile. Harvested potato/cabbage/carrot and egg/milk/meat outputs use the Item Catalog's `fresh_ingredient` recipe group; dry beans use its `staple` group. Agriculture does not author separate hunger effects or duplicate meal items.

### Crop baselines

Calendar convention: 360-day year; spring days 1–90, summer 91–180, autumn 181–270, winter 271–360. The default scenario's “day 12 of early autumn” means year-day 192. Crop windows are approximate eligibility windows, not guarantees of harvest.

| Crop ID | Planting window | Target growth duration | Initial yield per 10 m² plot | Routine water target | Labor baseline |
|---|---|---:|---:|---:|---:|
| Potato | Spring days 20–75 | 95 days | 18–28 kg | 35–55 L/week | 3–5 h per cycle |
| Cabbage | Spring days 10–55; late summer days 125–155; early autumn days 181–195 | 65–80 days | 10–16 heads | 30–50 L/week | 3–4 h per cycle |
| Carrot | Spring days 15–65; late summer days 130–160; early autumn days 181–195 | 75–90 days | 12–20 kg | 25–45 L/week | 2.5–4 h per cycle |
| Dry bean | Spring days 35–80 | 85–100 days | 2–3 kg dried beans | 20–35 L/week | 3–4.5 h per cycle |

Yield bands assume suitable soil, adequate water, timely labor and no severe disturbance. Poor conditions reduce yield or delay maturity; they do not trigger an unexplained random crop wipe. The year-day 181–195 early-autumn windows for cabbage and carrot are intentionally narrow to make a small planting opportunity available in SCN-01; eligibility still depends on the crop's authored temperature/frost profile and the remaining growing window. Do not guarantee a harvest if the environment cannot support maturity. The first prototype should test a 10 m² small plot and a 40 m² community plot; output scales by usable planted area only after labor and water capacity are satisfied. Do not infer exact world map acreage from these values.

### Animal group baselines (optional, community-tier only)

| Group archetype | Default group | Daily feed (baseline; normal range) | Daily clean water (baseline; normal range) | Expected output | Care workload |
|---|---:|---:|---:|---|---:|
| Poultry | 4 laying hens | 0.50 kg poultry feed (0.45–0.55 kg) | 1.0 L (0.8–1.2 L) | 1–3 eggs/day per group, averaged over a 7-day window | 10–15 min/day |
| Goats | 2 adult goats; milk output only for a lactating doe | 2.40 kg hay/feed (2.0–2.8 kg) | 6.0 L (5–8 L) | 0.5–1.0 L milk/day per lactating doe, before processing | 20–30 min/day |

Animal outputs are not guaranteed every day.

Feed quantities are simple gameplay ration units, not a detailed nutritional simulation. Weather/stress may move daily feed and water demand only within the normal ranges shown in the table; it must not create additional species-specific micronutrient meters. Feed/water shortfall, illness, stress, age and production stage reduce or stop output. No reproduction is included in the first baseline; population changes require an explicit authored acquisition event. Slaughter/meat production is a deliberate authored task and not automatic group output. If feed cannot be sourced sustainably, animal husbandry must remain a net cost rather than a free-food exploit.

### Food safety and production transaction defaults

- Crop harvest produces the crop-specific item IDs and commits once to valid storage; output must never be silently discarded because capacity is full.
- Raw milk and meat are not safe-to-eat outputs. Their handling/processing states must be explicit; cooking does not remove arbitrary contamination without a valid process.
- Water consumed by crops is charged to the water system in liters. The water system owns stock and quality; agriculture only requests a valid quantity.
- Missed routine care creates visible delay/stress before crop failure. Severe weather, contamination or intrusion requires a causal event record.
- Use group-level animal simulation and scheduled daily production. No per-animal AI or per-frame crop updates in distant regions.
- This initial crop/livestock authoring baseline does not add fishing, wheat production or additional livestock species. It does not remove the broader approved food-supply routes: hunting and gathering remain valid world activities, with their species, yields and depletion records authored separately when those activity catalogs are completed.

## 21. Open production tasks

The default-scenario content recommendations are now bounded:
- Four player/community crops: potato, cabbage, carrot and dry bean, with qualitative planting windows in section 6.4.
- Wheat is optional community-scale South Edge content.
- Chickens and goats are optional later/community content; no breeding genetics or large livestock economy.
- Crop growth uses the bounded stage model and the initial yield/growth/labor ranges in section 20.1; these remain prototype-tuned values, not approved balance.
- Storage/spoilage remains owned by the item/economy system; agriculture does not create a second decay clock.

Remaining validation work:
- Prototype one small plot and one community-scale production site.
- Integrate water supply/quality, labor and settlement demand.
- Tune yield, growth, labor, crop failure and food preservation through repeatable seasonal scenarios.
- Validate the UI, persistence and deterministic distant progression.
- Wild hunting/fishing and a broad wild-animal ecosystem are excluded from the default first-release content envelope; do not add them as hidden dependencies.

Product Owner review is required only if a proposal makes farming mandatory, changes approved survival pressure/realism, or expands MVP scope.

## 22. MVP protection and change control

- Agriculture, animal husbandry, hunting/fishing progression, food processing depth and community food production are not part of MVP 0.1.
- MVP remains exactly as approved in MVP.md and D-012.
- No crop, animal, farm UI or production job is authorized for the MVP vertical slice by this document.
- The MVP may use a limited authored set of food items for scavenging and consumption only as already defined by MVP.md.
- Any scope change must identify dependencies, cost, performance impact and the affected approved decision before Product Owner review.
- Proposed full-game systems must not be used to justify expanding the vertical slice.

## 23. Definition of completion

This design is ready for production breakdown when:
- each supply route has a clear owner and transaction boundary;
- crop/animal/resource processes have stable IDs and explicit inputs/outputs;
- world-time and environment dependencies are explicit;
- food stock has one authoritative storage/spoilage owner;
- community work is delegable and exception-driven;
- balance scenarios are executable;
- save/load behavior is idempotent and testable;
- target-machine performance can be measured with representative content.

Document completion is not implementation completion, balance approval, ecological validation or product acceptance.
