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
- a real-world city or country; the setting is a fictional compact city;
- the opening season or starting weather; the proposed fictional temperate climate is defined in WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md §7.7; the game calendar presents one seasonal cycle in Gregorian or Solar Hijri form without changing world time;
- no additional crop/livestock species beyond the proposed four-crop and two-animal-group baseline; fish/wild food species remain undefined;
- final approval and balance validation of proposed crop yields/growth durations, Economy-owned spoilage windows and Survival-owned food restoration values;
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
| Food item identity and quantity | Inventory for carried/in-transit stacks; Economy/Storage for site stock and freshness batches | Stores physical quantity and custody once; Inventory references the authoritative Economy freshness record where applicable |
| Hunger and consumption | Survival/Health | Owns hunger/need state and applies consumption effects; Inventory commits carried-food quantity/custody changes, while Economy/Storage commits site-stock changes |
| Land and plot geometry | World/Construction | Validates usable area, access, placement and structures |
| Weather and season | Environment | Supplies time-consistent environmental conditions |
| Water availability | Economy/Infrastructure | Supplies usable water quantity and quality |
| Labor and skills | Character/Progression for proficiency/learned knowledge; Character/Social for availability; Survival/Health for physical condition; Community/Faction for task assignment | Supplies read-only actor eligibility inputs; the task coordinator cannot overwrite skill, condition or availability |
| Crop process | Agriculture | Owns plot/crop stage, work requirements and expected harvest |
| Animal state | Husbandry | Owns herd identity, health/status, care needs and production state |
| Hunting/gathering | World activity/resource systems | Owns harvestable wild resources and their depletion/recovery |
| Processing and recipes | Crafting/Food Processing | Validates transformation inputs, tools, station and outputs |
| Storage and spoilage | Economy/Storage | Owns stock location, storage conditions, degradation and reservations |
| Trade and transport | Economy/Storage and Inventory for stock/custody transactions; Logistics for shipment/journey lifecycle; Vehicle for vehicle state; World/District for route topology | Coordinates delivery without duplicate cargo, shipment, journey or route state |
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
- A save/load operation must not replay a harvest, feeding, processing or delivery transaction.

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

This template does not approve species as Canon. The current selected proposal is the four-archetype roster in Section 6.4.1; exact values and local climate tuning remain Proposed.

### 6.4.1 Bounded crop roster — PROPOSED

The full-game baseline uses four crop archetypes only. They are broad gameplay roles, not a commitment to simulate many cultivars or botanical sub-species.

| Crop ID | Crop | Primary role | Broad seasonal fit | Output |
|---|---|---|---|---|
| CROP_POTATO | Potato | Staple/root crop; dependable stored food | Spring planting; warm-season growth; harvest later in the growing cycle | `item.food.fresh.produce` batch; may become `item.food.preserved` through the preservation recipe; crop identity is metadata |
| CROP_BEAN | Bean | Food diversity and dry-storage potential | Warm-season planting/growth | `item.food.fresh.produce` batch; may become `item.food.preserved` through the preservation recipe |
| CROP_CABBAGE | Cabbage | Cool-season leafy crop | Spring or autumn growing window where climate permits | `item.food.fresh.produce` batch; may become `item.food.preserved` through the preservation recipe |
| CROP_TOMATO | Tomato | Warm-season fresh produce | Warm-season planting/growth | `item.food.fresh.produce` batch; may become `item.food.preserved` through the preservation recipe; crop identity is metadata |

- The calendar/season system owns the actual seasonal window and local climate eligibility; this table does not create a second calendar.
- No daily farming calendar, cultivar tree, greenhouse simulation or per-plant state is required. Use plot-level batches and a few readable growth stages.
- Crop identity is retained as metadata on seed and harvest batches; it does not create a unique inventory item for every growth stage.
- Crop failure, spoilage and harvest quantities must come from actual plot/weather/storage state, not a scripted guarantee.
- Additional species are excluded from the baseline roster unless they introduce a materially different gameplay role and receive Product Owner approval.

### 6.4.2 Crop cycle and yield baselines — PROPOSED

A **standard plot** is one fixed gameplay planting unit; do not expose square metres, per-row spacing or per-plant inventory. A small farmstead/garden supports one or two standard plots. Each plot grows one crop archetype per cycle.

| Crop | Valid growth window | Typical cycle | Successful standard-plot output |
|---|---|---:|---:|
| CROP_POTATO | Spring planting; warm-season growth | 70–90 in-game days | 40–60 fresh-produce batches (20–30 FDSU) |
| CROP_BEAN | Warm-season planting/growth | 50–70 in-game days | 30–45 batches (15–22.5 FDSU); may be preserved/dried |
| CROP_CABBAGE | Spring or autumn where climate permits | 60–80 in-game days | 30–45 batches (15–22.5 FDSU) |
| CROP_TOMATO | Warm-season planting/growth | 60–80 in-game days | 30–45 batches (15–22.5 FDSU) |

**Scale and supply interpretation — PROPOSED:**
- The yield table is per standard plot, not per farmstead or community. A small farmstead supports one or two standard plots; annualized crop output is approximately 0.19–0.45 FDSU per plot per in-game day across the listed crop/cycle bounds.
- Two standard plots therefore remain a supplemental source, not a complete community food supply. At the 22-member planning population, community demand is 22 FDSU/day; even two plots at the upper bound provide about 0.90 FDSU/day (about 4.1% of that demand) before storage, interruption and distribution constraints.
- Community-plot and field-scale production must be represented as additional standard-plot-equivalents with separately valid land, labor, water, protection and storage capacity. Do not silently multiply yields or assume that every community owns such land.

**Yield outcomes:**
- Failed cycle: 0 output, only when a visible major cause invalidates production (wrong season/climate, prolonged water failure, severe plot damage or loss of required labor).
- Poor cycle: lower end of the crop's output range, caused by a visible/manageable shortage such as limited water or delayed care.
- Normal cycle: middle of the range under adequate conditions.
- Strong cycle: upper end of the range when conditions and care are favorable; no yield beyond the table maximum.
- One seed batch is consumed per planting cycle. No guaranteed seed return or self-replicating crop loop.
- One compost sack prepares one plot for a cycle; compost does not directly multiply yield. Any fertility effect must remain within the stated crop output maximum.
- Harvested/produced food stock held in farmstead storage is capped at 8 FDSU at one time. Unharvested crop remains plot state and is excluded until harvest commits; if storage is full, it remains unharvested or is transferred to a valid alternate store, never deleted or silently created.
- These are seasonal/plot-level cycles, not daily player-managed farming schedules.

### 6.4.3 Per-archetype crop definition-field validation — PROPOSED

This crosswalk consolidates the four crop archetypes against the definition template in §6.4 and the shared plot, water, growth and harvest contracts. Crop-specific values not yet authored remain explicitly UNKNOWN rather than receiving invented defaults.

| Required definition field | CROP_POTATO | CROP_BEAN | CROP_CABBAGE | CROP_TOMATO |
|---|---|---|---|---|
| Stable identity / revision | CROP_POTATO; Proposed v1 | CROP_BEAN; Proposed v1 | CROP_CABBAGE; Proposed v1 | CROP_TOMATO; Proposed v1 |
| Gameplay role | Staple/root crop; dependable stored food | Legume; food diversity and dry-storage potential | Cool-season leafy crop | Warm-season fresh produce |
| Seasonal window | Spring planting; warm-season growth; later-cycle harvest | Warm-season planting/growth | Spring or autumn where local climate permits | Warm-season planting/growth |
| Typical active cycle | 70–90 in-game days | 50–70 in-game days | 60–80 in-game days | 60–80 in-game days |
| Successful standard-plot output | 40–60 fresh-produce batches; 20–30 FDSU | 30–45 batches; 15–22.5 FDSU | 30–45 batches; 15–22.5 FDSU | 30–45 batches; 15–22.5 FDSU |
| Output identity | item.food.fresh.produce; crop identity retained as batch metadata | Same | Same | Same |
| Preservation path | Existing preservation recipe → item.food.preserved | Same | Same | Same |
| Seed input / return | One seed batch per cycle; no guaranteed seed return | Same | Same | Same |
| Irrigation profile | Shared 250 L per active-growth 7-day interval; effective rainfall offset 0/25/50% | Same | Same | Same |
| Plot scale / simultaneous crops | One crop archetype per standard plot; farmstead garden supports one or two plots | Same | Same | Same |
| Labor / care | One planting task, one group-level care/irrigation-review task per active 7-day interval, and one harvest task; no crop-specific labor modifier | Same shared task contract | Same shared task contract | Same shared task contract |
| Growth inputs | Shared seasonal/climate suitability, water sufficiency, sunlight/exposure band, plot condition and severe-disturbance model; no species-specific numeric stress threshold | Same shared model | Same shared model | Same shared model |
| Storage / perishability | Shared item.food.fresh.produce batch policy: 72 h Fresh + 48 h Use Soon, then Spoiled/Unsafe; no crop-specific shelf-life modifier | Same shared policy | Same shared policy | Same shared policy |
| Failure / recovery | Visible wrong-season/climate, prolonged water failure, severe plot damage or required-labor loss; no hidden modifier chain | Same shared failure model | Same | Same |
| Authoritative state | Agriculture owns plot/crop cycle and harvest readiness; Environment supplies season/weather; Economy/Infrastructure owns water stock/reservation; Storage owns output after committed transfer | Same | Same | Same |

**Fields intentionally not specified (UNKNOWN / later validation)**
- Crop-specific numeric temperature bands, frost/heat tolerance, soil suitability modifiers and photoperiod response.
- Crop-specific daily labor minutes or exact stage-by-stage task counts.
- Crop-specific fresh/preserved shelf life, quality decay rates and exact post-harvest processing yield.
- Exact output distribution within each proposed yield range and any crop-specific weather modifier.
- Seed-return probability is not an unknown tuning parameter: the baseline explicitly provides no guaranteed seed return.

**Acceptance rule:** each crop definition must resolve to exactly one plot cycle and one versioned crop definition. A cycle can commit output only after season, plot, water reservation, care, harvest readiness and destination capacity validate. Crop identity persists as batch metadata; it does not create separate item IDs for every species or growth stage. All roster, cycle, yield, water and storage values remain Proposed pending Product Owner review and scenario/balance validation.

### 6.4.4 Shared crop stress, labor and post-harvest contract — PROPOSED

This section closes the common per-entry stress/labor/perishability fields for CROP_POTATO, CROP_BEAN, CROP_CABBAGE and CROP_TOMATO without adding crop-specific micro-simulation or changing the four-crop roster.

**Shared water and stress resolution**

| State | Entry condition | Production consequence |
|---|---|---|
| ADEQUATE | Valid seasonal window; plot suitable; full scheduled irrigation allocation is available after the defined rainfall offset; required care task is completed; no severe disturbance | Cycle proceeds under normal conditions. Favorable environment/care may resolve to the Strong yield band, never above the §6.4.2 maximum. |
| CONSTRAINED | A recoverable shortfall occurs, such as one underfilled irrigation interval, delayed care task or temporary non-severe plot stress | Cycle continues with the Poor yield band/lower part of its existing output range; the visible cause and recovery action are shown. |
| FAILED | Invalid season/climate window, prolonged water failure, severe plot damage or loss of required labor makes the cycle non-viable | Zero harvest output. No partial output is created from a failed cycle. |

- Every active plot uses the existing 250 L per active-growth seven-day interval, reduced only by the existing effective-rainfall offset of 0/25/50%. No crop-specific water-demand multiplier is added.
- A single recoverable shortfall does not automatically kill a crop. Prolonged water failure or a separate major invalidating cause is required for FAILED.
- No species-specific frost, heat, soil, photoperiod or drought threshold is defined in this baseline. Environment/Calendar owns local seasonal/climate eligibility; all four crops consume the same broad suitability and water-sufficiency contract. Separate crop-specific thresholds are intentionally N/A until a real gameplay distinction and validated local climate data justify them.
- Yield remains within each crop's §6.4.2 range. Poor/Normal/Strong select lower/middle/upper outcome bands; exact distribution weights remain a balance task. Once selected, the outcome is deterministic for the exact world/plot/cycle identity and cannot be rerolled by save/load, harvest retry or region transition.

**Shared labor contract**
- One standard plot requires one planting task at cycle start, one group-level care/irrigation-review task per active seven-day interval, and one harvest task when ready.
- The care task checks water reservation, rainfall offset, plot condition and visible stress; it does not require daily player interaction or per-plant work.
- The task is assigned to one eligible worker under the shared task-readiness contract. No hidden crop-specific skill, knowledge or worker-count multiplier applies.
- Missed/delayed care is a visible constraint and may move the cycle to POOR. Prolonged loss of required labor can make the cycle FAILED under the existing §6.4.2 rule.
- Water stock is reserved/debited once by Economy/Infrastructure; Agriculture owns the plot/cycle state and the task result. No second WDSU debit is created.

**Shared post-harvest quality**
- All four crop archetypes output the existing `item.food.fresh.produce`; crop_definition_id remains batch metadata, not a new item identity.
- All four therefore use the existing Economy/Storage fresh-produce policy: 72 hours Fresh + 48 hours Use Soon, then Spoiled/Unsafe, under the coarse batch-time model. No crop-specific shelf-life modifier is authored.
- Preservation uses the existing RCP_FOOD_PRESERVE_01 and emits `item.food.preserved`; it does not add a crop-specific recipe or a yield multiplier.
- Economy/Storage starts and owns the freshness/exposure record at output commit. Agriculture retains crop-cycle/output-claim provenance; Inventory references the same batch record after physical transfer and does not restart freshness.

**Per-crop resolved baseline**

| Crop ID | Water per active 7-day interval | Labor tasks | Stress model | Output perishability |
|---|---:|---|---|---|
| CROP_POTATO | 250 L less 0/25/50% effective rainfall offset | Plant + one care task/7 days + harvest | Shared ADEQUATE / CONSTRAINED / FAILED | 72 h Fresh + 48 h Use Soon |
| CROP_BEAN | Same | Same | Same | Same |
| CROP_CABBAGE | Same | Same | Same | Same |
| CROP_TOMATO | Same | Same | Same | Same |

**Remaining UNKNOWN / validation-only fields:** exact local temperature/frost/heat limits, measured soil/exposure suitability, exact stage timing under local weather, final output distribution weights, and blockout-specific water-source/plot-anchor geometry. These require Environment, Level Design, Economy and balance evidence; they must not be filled with arbitrary species-specific multipliers.

**Status:** common crop stress, labor and perishability fields are now resolved at the Proposed design-contract level. Actual climate suitability, water-source availability, placed plot geometry, output-balance simulation and save/restore tests remain separate gates. No new crop, item, recipe or MVP feature is introduced.

### 6.5 Growth model

Growth should be advanced through bounded time steps or scheduled stage transitions, not per-frame simulation of every plant. Crop suitability should use broad seasonal windows and a small number of growth stages, not daily player-managed planting calendars.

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
- water reserved for irrigation is unavailable for drinking, cooking or another production job until the reservation is released or consumed;
- irrigation may use only dedicated production-water stock or accessible water above the community's 2-day protected human drinking reserve after commitments/reservations; a reservation that would breach that reserve is rejected unless an explicit emergency authorization applies;
- a fall below the 3-day operating target triggers the community's constrained-supply warning; it does not silently authorize irrigation to consume the protected reserve;
- agricultural water is a production input, not part of the community's baseline daily drinking-water demand. If the same physical stock is included in the community WDSU projection, its reserved quantity is excluded from accessible/unreserved WDSU at reservation time;
- use plot-level demand profiles and scheduled work batches; do not create per-plant water meters or daily watering clicks;
- labor tasks are queued and completed by eligible survivors;
- missed work should create a visible delay or manageable stress before total failure, unless a severe external event occurs.

Water quality and treatment requirements are owned by the water/resource system; agriculture must not declare contaminated water safe. The owning water/economy ledger retains physical quantity and quality. The proposed standard-plot and animal-group water profiles below bound the previously open design input; they remain Proposed and require balance validation before production implementation.

### 6.6.1 Irrigation demand profile — PROPOSED

Use physical litres as the production-input unit; do not convert irrigation into WDSU. WDSU represents safe drinking-water planning only.

| Production unit | Baseline irrigation draw | Accounting interval | Weather adjustment |
|---|---:|---|---|
| One standard crop plot, while actively growing | 250 L | Per rolling 7 in-game days of active growth | Effective rainfall may reduce the draw by 0%, 25% or 50%; maximum offset is 50%. |

Rules:
- The 250 L profile is a bounded planning baseline for one abstract standard plot, not a per-plant or square-metre rate. All four crop archetypes use this shared baseline initially; crop-specific multipliers are intentionally omitted to avoid false precision.
- Agriculture requests the scheduled quantity from Economy/Infrastructure. Economy validates source quantity and quality, reserves the amount, and records actual draw once. A reservation is unavailable to drinking, cooking or other production until consumed or released.
- Environment owns timestamped precipitation observations/history and the regional/local weather interval; World/Building supplies the authored plot exposure, shelter and runoff context. Agriculture combines those inputs to derive the plot's seven-day effective-rainfall adequacy band (none / partial / adequate), then maps it to the existing 0% / 25% / 50% demand offset. The derived plot band and offset belong to the crop-cycle calculation; they are not a second weather record. This is a demand reduction, not a stock credit: rainfall does not create inventory or WDSU.
- Rainwater collection/storage is not assumed. If a future authored structure captures rain, its collected litres must enter Economy stock through an explicit source transaction; do not count the same rainfall both as crop demand offset and captured stock for the same water volume.
- If available water is below the adjusted requirement, apply the existing visible water-sufficiency band and poor/failed-cycle rules. Do not silently borrow drinking reserves or create water.
- The 250 L/7-day baseline and rainfall offsets are director proposals for review and simulation, not approved real-world agronomy.

### 6.7 Harvest

Harvest is an explicit transaction:
1. Validate plot is harvestable.
2. Validate worker/player access and available destination capacity.
3. Determine output from crop definition, stage and approved modifiers.
4. Commit output into inventory or storage.
5. Mark the crop cycle harvested.
6. No seed return is generated in the baseline; record only by-products explicitly listed in the crop definition.

If storage is full, the system must offer a valid alternative or leave the crop unharvested. Unharvested yield remains plot state, is not counted as stored FDSU, and is subject to explicit crop/season/weather loss rules. It must not silently delete output or create items in an invalid location.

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

The previous open-ended list of possible husbandry roles is superseded by the bounded two-group proposal in Section 8.2.1. Do not add work animals, companion animals, pets or further livestock categories to the baseline roster.

### 8.2.1 Bounded animal roster — PROPOSED

The full-game baseline supports two optional animal group archetypes only:

| Animal ID | Group archetype | Primary output | Care burden / constraints |
|---|---|---|---|
| ANM_POULTRY | Poultry group | Eggs only | Small-group housing, feed, water, protection and periodic care |
| ANM_GOAT | Goat group | Milk only | Greater feed/water/space and handling burden than poultry; production is conditional |

- Animals are optional and never required for minimum food viability; scavenging, trade, gathering and crop production remain alternatives.
- No cattle, pigs, sheep, horses, work animals, pets, breeding sub-species or separate veterinary disease simulator are in the baseline roster.
- Production is group/batch-based. Individual animals are simulated only when a specific narrative/gameplay reason exists.
- No breeding/reproduction simulation in the baseline; group counts change only through explicit acquisition, transfer, loss or death. Production remains constrained by feed, water, health, care, shelter and time.
- Animal-derived food enters the existing food safety/storage system; it does not create a separate nutrition model.
- The baseline husbandry loop does not include slaughter/meat production. Poultry and goats are kept for eggs/milk; adding slaughter would require a separate animal-welfare, population and food-processing review.
- If care capacity is lost, production falls or stops; the system must not silently generate replacement animals.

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

### 8.3.1 Host compatibility and placement contract — PROPOSED

Animal groups require an explicit compatible host reference; a generic building, yard or nearby pen is not sufficient evidence of containment.

- The existing `construction.module.def.husbandry.poultry_pen` supports the poultry group only. It must not be treated as goat-safe or silently generalized.
- The initial proposed goat host is an explicitly authored enclosure zone within a placed `building.def.outskirts.small_farmstead`. The new proposed farmstead brief §10.8 specifies `fixture.husbandry.goat_enclosure` as its stable building-local host key, with capacity for one standard goat group (two goats) and required containment/shelter/access. This is an authoring contract, not proof that a final blockout or placed farmstead already contains the zone; assignment remains invalid until the actual site anchor is authored and validated.
- The host zone is part of the existing farmstead site definition, not a thirteenth construction module, separate barn archetype or compound. No new module ID is introduced.
- World/Building owns the host zone's authored placement, physical containment, access and capacity. Agriculture owns the animal-group record, host reference, care/feed/water state and production. Construction owns only separately installed modules such as the poultry pen; it does not duplicate host-zone state.
- A group assignment must validate the exact world/building instance and local host key. If the host is absent, inaccessible, full, damaged beyond containment or incompatible, assignment fails closed; an existing group becomes constrained and produces no output until a valid host is restored.
- Do not infer a capacity, footprint or geometry from the animal group count. These remain open authored level-design values. If a future design requires player-built goat housing rather than a pre-authored farmstead host, that is a separate scope proposal requiring review; it is not included here.

### 8.3.2 Per-archetype animal-group definition-field validation — PROPOSED

This crosswalk consolidates the two approved-for-review group archetypes. It does not authorize new species, individual animal simulation, breeding or slaughter.

| Required definition field | ANM_POULTRY — Laying poultry group | ANM_GOAT — Dairy goat group |
|---|---|---|
| Stable identity / revision | ANM_POULTRY; Proposed definition revision v1 | ANM_GOAT; Proposed definition revision v1 |
| Group size abstraction | 4–6 laying birds; one group record | 2 goats; one group record |
| Production purpose / output identity | Eggs only; item.animal.product.egg | Milk only; item.animal.product.milk |
| Compatible host | construction.module.def.husbandry.poultry_pen; exact placed module/host instance required | building.def.outskirts.small_farmstead / fixture.husbandry.goat_enclosure; exact placed farmstead instance/local key required |
| Feed input | 1 item.animal.feed sack (2 kg) per valid 7-day production interval | 2 item.animal.feed sacks (4 kg) per valid 7-day production interval |
| Clean-water input | 2 L per in-game day | 8 L per in-game day |
| Output cadence / quantity | 3–5 cartons per valid 7-day interval; six eggs per carton | 3–5 one-litre containers per valid 7-day interval |
| Planning-scale output | 1.5–2.5 FDSU per valid 7-day interval | 1.5–2.5 FDSU per valid 7-day interval |
| Required care | One group-level routine task per in-game day; clean water, feed, shelter, containment and protection | Same, with greater feed/water/space/handling burden; one group-level routine task per day |
| Failure / pause | Any critical host, feed, water, care, health or storage condition fails → output pauses; no free output | Same |
| Population changes | Explicit acquisition, transfer, loss or death only; no breeding or hidden replacement | Same |
| Food safety / storage | Perishable output enters existing food safety/storage; farmstead shared 8 FDSU stock cap applies | Same |
| Authoritative state | Agriculture owns group/count/care/feed/water/production; World/Building owns host geometry/access/capacity; Economy/Infrastructure owns physical water stock; Storage owns resulting stock after transfer | Same |
| Persistence | Group identity, archetype revision, count, exact host reference, care/input state and production timestamps; output batch has separate stock identity | Same |
| Player communication | Group readiness, missing input/host, next output window and collected output | Same |

**Fields intentionally not specified (UNKNOWN / later validation):**
- Exact placed enclosure transforms, containment collision/navigation results, measured shelter performance and host-instance evidence remain UNKNOWN. Nominal poultry/goat footprint and one-group capacity targets are now defined in §8.3.3; they are not proof of a placed enclosure.
- Detailed health-condition bands, veterinary treatment, mortality probabilities and disease simulation; these are not invented for the baseline.
- Individual animal identity, age distribution, sex, breeding/reproduction and slaughter/meat yield; these are excluded from the baseline.
- Exact output distribution within the 3–5 range, quality variance and environmental stress modifiers; requires balance/scenario validation.
- Production-water source placement and physical storage capacity are world/economy authoring data, not properties duplicated in the animal definition.

**Acceptance rule:** an animal group is not content-complete until its exact compatible host instance/local key, input reservations, daily care task, seven-day output transaction, storage-capacity check and save/restore identity are all validated. A nominal host key alone does not prove that the enclosure exists in a placed level. All values remain Proposed.

### 8.3.3 Enclosure geometry, capacity and lifecycle/output contract — PROPOSED

This section resolves the physical-host requirements and group-level lifecycle for the two existing animal archetypes. It does not add animal species, individual simulation, breeding, slaughter or a veterinary disease system.

**Enclosure and host profile**

| Field | ANM_POULTRY — Laying poultry group | ANM_GOAT — Dairy goat group |
|---|---|---|
| Exact host authority | construction.module.def.husbandry.poultry_pen on a valid farmstead poultry anchor | building.def.outskirts.small_farmstead / fixture.husbandry.goat_enclosure |
| Nominal clear footprint | 3.0 × 2.0 m, from Crafting §11.2.8 module profile | 4.0 × 3.0 m Proposed clear host-zone target |
| Standard group capacity | Exactly one group of 4–6 laying birds per placed poultry-pen module instance | Exactly one group of 2 goats per placed goat-enclosure host instance |
| Containment requirement | Continuous perimeter enclosure; no gap/edge that permits group escape; one controlled service gate | Continuous, robust perimeter enclosure; no gap/edge that permits group escape; one controlled service gate |
| Shelter requirement | Weather-protected resting/nesting area within the module footprint; feed/water access does not obstruct the gate | Weather-protected resting area within the host zone; feed/water access does not obstruct the gate |
| Access/clearance | One accessible service side for care, feed/water delivery and collection; preserve farmstead circulation/egress | One accessible service side for care, feed/water delivery and collection; preserve farmstead circulation/egress |
| Compatibility | Poultry only; never goat-compatible | Goat only; never poultry-compatible |
| Capacity overflow | A second group requires a separately authored valid host/module instance; no stacking | A second group requires a separately authored goat host instance; current farmstead baseline permits one only |

- The poultry footprint is the existing module's nominal installation footprint, not an expansion of its capacity. Construction/Building must validate exact placed transform, anchor, containment, collision/navigation, shelter and clearance.
- The 4.0 × 3.0 m goat footprint is a Proposed level-design target for the existing farmstead host zone, not a new module or building. Building §10.8 retains the stable `fixture.husbandry.goat_enclosure` key; Level Design must replace the nominal envelope with exact geometry and evidence before assignment.
- The two enclosures are separate, non-overlapping host/capacity records. One physical host cannot be double-counted for both groups. No animal group is implied by a building or module definition alone.
- Exact local transforms, boundary height/material, gate dimensions, collision/navigation geometry, actor traversal, shelter/weather performance and target-hardware evidence remain UNKNOWN until the farmstead blockout is authored and validated. The nominal footprints do not grant placement permission.

**Group lifecycle and readiness**

| Group state | Entry condition | Allowed transition / consequence |
|---|---|---|
| UNASSIGNED | Group exists but has no committed compatible host/capacity reservation | → READY only after exact host, local key and one-group capacity validate and assignment commits; otherwise remains non-producing |
| READY | Valid host; feed/water available; daily care current; health/condition permits production; a valid destination policy exists (capacity is checked/reserved at output commit, not held for the whole week) | Advances one valid seven-day production window; no extra output outside the group profile |
| CONSTRAINED | Any critical prerequisite is unavailable or invalid: host/access/containment, feed, clean water, overdue care, health restriction, or no valid destination capacity at the due output commit | Production pauses; one stable block reason is surfaced; no partial/free output |
| TRANSFER_PENDING | An explicit group transfer has reserved a compatible destination and is awaiting one atomic commit | On success, old host capacity is released and new host committed once; on failure, the original host/group state remains authoritative |
| LOST | Explicit loss/death transaction closes the group | Terminal for this group identity; history remains, no hidden replacement or breeding |

- Readiness is derived from existing group/host/input/care/health/capacity records; it is not a new animal health meter. The baseline does not add disease probabilities, veterinary treatment, age/sex distribution or individual animal records.
- Each group has one routine care task per in-game day. Feed is consumed/reserved once per seven-day production interval (1 × 2 kg sack for poultry; 2 × 2 kg sacks for goats); clean water is accounted once per day (2 L poultry; 8 L goats). Missing an input or care task constrains production; no input is silently substituted from the protected human drinking reserve.
- Host damage or invalidation moves a group to CONSTRAINED before output. Restoring the host does not automatically create missing inputs or retroactively generate output; readiness must be revalidated.

**Seven-day output transaction**

| Output field | Required contract |
|---|---|
| Production interval | One seven-in-game-day window with explicit start/end basis; no fractional output for partial windows |
| Output eligibility | Group remained READY for the complete valid interval and all feed/water/care/health conditions passed |
| Quantity | Poultry 3–5 six-egg cartons; goat 3–5 one-litre milk containers, within §8.5.1 bounds |
| Output identity | Existing item.animal.product.egg or item.animal.product.milk; group/archetype and source interval remain provenance metadata |
| Quality | Existing batch Fresh / Use Soon / Spoiled-Unsafe model; no independent animal-product quality grade |
| Freshness | Economy/Storage's shared 72 h Fresh + 48 h Use Soon policy for eggs/milk; begins once at output commit |
| Destination | Reserve valid Economy/Storage capacity before commit; farmstead shared 8 FDSU cap applies |
| Commit/replay | One owner-scoped output claim and one destination transaction; replay returns the committed result and cannot create a second batch |
| No capacity | Output is not committed; group becomes CONSTRAINED and production pauses until a valid destination is available; no output is deleted or silently stored elsewhere |

The output quantity within the existing 3–5 range remains a Proposed balance variable; it must be selected deterministically for the exact group/output window and cannot be rerolled on save/load or retry. A committed batch never restarts freshness after transfer, collection, re-storage or region transition.

**Acceptance cases**
1. Validate one poultry module instance and one goat host instance separately against their exact farmstead local keys and nominal clear footprints.
2. Reject assignment when the host is missing, occupied, inaccessible, incompatible, damaged beyond containment or lacks required service clearance.
3. Verify one-group capacity; reject duplicate assignment and cross-group host sharing.
4. Test every READY→CONSTRAINED cause and recovery; ensure no output accrues during blocked intervals.
5. Test feed, daily clean-water draw and daily care exactly once; verify protected human drinking reserve is not consumed.
6. Test seven-day output claim, destination-capacity failure, retry, transfer and save/restore; no duplicate or lost batch and no freshness-clock reset.
7. Verify loss/death closes the group identity and does not create replacement animals.

**Status:** this closes the Proposed host geometry *target*, one-group capacity and lifecycle/output authoring contracts. Exact placed enclosure geometry, transforms, collision/navigation/shelter evidence and production/balance validation remain open. No new animal group, module, item, recipe or MVP feature is introduced.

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
- No breeding/reproduction simulation is included in the baseline; group counts change only through explicit acquisition, transfer, loss or death.
- Production is bounded by the group output and feed requirements in Section 8.5.1; it cannot create a self-sufficient infinite loop.

### 8.5.1 Animal group output and care baseline — PROPOSED

Animal production is a small supplemental source, not a replacement for scavenging, trade or crops.

| Group | Standard group abstraction | Feed use | Output per valid 7-day interval |
|---|---|---|---|
| ANM_POULTRY | One small group of 4–6 laying birds; group state, not individual simulation | 1 item.animal.feed sack (2 kg) | 3–5 `item.animal.product.egg` cartons, six eggs each (1.5–2.5 FDSU) |
| ANM_GOAT | One small group of 2 goats; group state, not individual simulation | 2 item.animal.feed sacks (4 kg) | 3–5 `item.animal.product.milk` containers, 1 L each (1.5–2.5 FDSU) |

- Both groups require reliable clean-water access, shelter/enclosure, basic care and available feed. If any critical requirement fails, output pauses; no free output is generated.
- Care is represented as one routine group-level task per in-game day, delegated where possible. Do not simulate individual feeding, milking, egg-laying or veterinary schedules.
- Output is committed once per seven in-game days only while the group is production-ready. Partial intervals do not create fractional output.
- No breeding, slaughter, meat output, individual animal inventory or hidden animal replacement occurs.
- The 8 FDSU cap applies to combined harvested crop and committed animal-product stock held on site. If no destination capacity exists, animal output is not committed and production pauses; unharvested crop remains plot state until a valid harvest transaction.

### 8.5.2 Clean-water demand profile — PROPOSED

| Animal group | Standard group | Clean water demand | Accounting interval |
|---|---|---:|---|
| ANM_POULTRY | 4–6 laying birds | 2 L | Per in-game day |
| ANM_GOAT | 2 goats | 8 L | Per in-game day |

- These are group-level planning quantities, not per-animal simulation values. Use clean water suitable for animal care; it need not be counted as human-safe drinking water unless the water authority independently validates that quality.
- Economy/Infrastructure owns the physical litre stock, source quality, reservation and draw ledger. Husbandry requests and consumes the quantity once per daily care interval; no second WDSU debit is applied.
- Animal-care reservations use dedicated production-water stock or accessible water above the 2-day protected human drinking reserve. If this is unavailable, care/production becomes constrained; do not silently take the protected reserve or create substitute water.
- Rainfall does not automatically satisfy animal clean-water demand. A captured rainwater source may satisfy it only after an explicit collection/storage transaction and a valid quality state.
- If clean water is unavailable, care status becomes constrained and production pauses under the existing no-output-without-critical-input rule. No implicit substitution from the human drinking reserve is allowed.
- The proposed values are intentionally simple starting profiles; validate them against feed/output cadence, group size, storage, drought and community resource balance before approval.

### 8.5.3 Crop and animal production scale cross-check — PROPOSED

The following derived figures are a consistency check on the proposed profiles above, not new production targets:

| Production configuration | Food output rate | Dedicated production-water demand |
|---|---:|---:|
| One crop plot, no effective-rainfall offset | 250 L / 7 days (35.7 L/day average); crop output depends on the selected crop cycle |
| One crop plot, maximum 50% rainfall offset | 125 L / 7 days (17.9 L/day average) |
| One poultry group | 1.5–2.5 FDSU / 7 days (0.21–0.36/day) | 2 L/day |
| One goat group | 1.5–2.5 FDSU / 7 days (0.21–0.36/day) | 8 L/day |
| One poultry plus one goat group | 3–5 FDSU / 7 days (0.43–0.71/day) | 10 L/day |

At the 22-member planning population, the proposed demand is 22 FDSU/day and 44 L/day of human-safe drinking water (1 WDSU = 2 L). One poultry-plus-goat pair therefore supplies only about 1.9–3.2% of community food demand on a seven-day average, before spoilage, interruptions and distribution. It is supplemental by design. Its 10 L/day clean-water draw is separate production water and must not be debited again as WDSU.

One standard crop plot averages approximately 0.19–0.45 FDSU/day across the crop/cycle bounds already listed. A plot plus both animal groups therefore yields approximately 0.62–1.16 FDSU/day before losses; this is still not a self-sufficient settlement food system. The crop's 125–250 L/week draw is separate from the animal groups' 10 L/day. For two plots plus both groups, dedicated production-water demand is approximately 45.7–81.4 L/day averaged over the week, before other production uses. Human drinking demand and the protected reserve remain separate.

The 8 FDSU farmstead stock cap is a local storage limit, not a cap on the harvest that may exist in plot state or be routed to another valid store. A single crop harvest of 15–30 FDSU can exceed that local cap; harvest must therefore remain pending or be split across valid destination stores through explicit capacity-checked transfers. The design must never discard the excess or count it twice. This is an operational storage constraint, not permission to raise the 8 FDSU cap silently.

The Economy protected reserve remains 88 L for two days at 22 people, with a 132 L three-day operating target. Production-water reservations must be funded from dedicated stock or water above the protected reserve after existing commitments. No crop/animal input may consume protected human drinking water by default.

**Validation boundary:** arithmetic derived from the proposed crop, animal, Economy and FDSU/WDSU tables only. It does not establish real-world agronomic or husbandry adequacy, source availability, ecological plausibility, nutrition, runtime behavior or balance. All values remain Proposed and require simulation/playtesting before approval.

### 8.6 Animal welfare and tone

The game may portray animal injury or death where a clear world event justifies it, consistent with the serious, grounded tone. Slaughter and meat production are excluded from the baseline. Any future proposal requires separate Product Owner review and must not be added implicitly.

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

Equipment and capability may affect access, efficiency or safety, but avoid a mandatory skill gate for basic gathering. Any tool requirement must be visible before the player commits. If a later authored agricultural task explicitly requires a skill or knowledge prerequisite, use Progression's evidence-based learning contract and shared task-readiness gates; do not infer a gate from the activity label.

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

Any freshness/condition model must align with the Economy document. Food freshness is batch-based with a few readable states (Fresh, Use Soon, Spoiled/Unsafe); no per-item expiry dates, individual countdowns or daily food-stock micromanagement. Avoid two competing spoilage clocks.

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
- The Environment system owns authoritative calendar, weather, season and temperature. Agriculture consumes broad seasonal context; it does not require exact day-by-day crop scheduling from the player.
- The water/resource system owns water stock and quality.
- Agriculture applies only crop-specific environmental suitability rules.
- The same environmental condition must not be applied twice through both a global multiplier and a local plot modifier.
- The proposed temperate four-season climate profile is defined in WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md §7.7; the shared opening state is early autumn (12 Mehr 1405 / 4 October 2026), 16°C and dry/overcast. Agriculture uses broad seasonal crop windows and does not impose crop-specific daily planting schedules or mandatory suitability chores.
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

### 17.1 Crop/animal process versus physical output ownership — PROPOSED

Agriculture/Husbandry owns plot/crop-cycle identity and progress, crop archetype/version, soil/plot process state, animal-group identity/count/care/health process state, assigned production work and the unique harvest/production claim. It does not own a second physical food quantity or post-harvest freshness clock.

On harvest/production completion, Agriculture emits one uniquely identified output claim. Crafting/Production owns any processing work order and its inputs/output claim. The destination owner creates the physical output exactly once: Economy/Storage for site/settlement stock, Inventory for player-carried custody. Economy/Storage owns food batch identity, freshness exposure and spoilage regardless of custody; Inventory carries quantity/custody and references that batch. Logistics owns shipment/journey and custody transition, not cargo quantity.

A save during harvest, feeding, processing or delivery restores one pending transaction or one committed outcome. Replayed process completion cannot create a second output, consume feed twice or duplicate a cargo custody location. Active/near/distant fidelity transitions preserve one crop/animal process identity and cannot run the same interval in both local and aggregate representations. No numeric production rates or approved balance values are changed.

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

## 21. Open production tasks

Delegated tasks:
- validate the selected compact crop roster and its seasonal windows against the proposed fictional climate profile;
- validate the existing food resource/output crosswalk and FDSU mapping against crop and animal production;
- prototype one small plot and one community-scale production site;
- validate the selected poultry/goat group scope, feed use and weekly output against community demand;
- validate water supply, treatment and quality integration against Survival/Economy rules;
- establish yield, growth, labor and demand balance through simulation;
- design wild gathering/hunting resource depletion and recovery;
- validate food-production labor, stock transfer and settlement accounting across Agriculture/Economy;
- validate the Economy-owned storage/spoilage policy against harvest and animal-output cadence;
- create UI prototypes and task-based usability tests;
- establish persistence schemas and deterministic distant progression.

Product Owner review is required only if a proposal changes approved survival pressure, makes farming mandatory, materially changes the intended realism/complexity, or expands MVP scope.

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

---

## Appendix A — Persistent crop, animal-group and output identity contract — PROPOSED

- crop_definition_id identifies an authored crop type; plot_instance_id identifies one persistent world plot; crop_cycle_id identifies one planting-to-harvest cycle on that plot. These identities are distinct and are never inferred from display name, array position, coordinate alone, scene path or current crop stage.
- A crop cycle remains the same record through growth, pause, stress, harvest readiness and recovery. Replanting creates a new cycle identity; it does not overwrite prior harvest history. A plot's stable instance identity survives crop rotation, owner changes and region unload/reload.
- animal_group_id identifies one persistent managed group within a world; species/archetype definition ID and version are separate. Group count changes only through explicit acquisition, transfer, loss or death transactions. A named/narrative animal uses an individual identity linked to, not conflated with, its former group count.
- Every harvest, animal-output collection and food-processing completion has one stable owner-scoped transaction/output-claim identity. The claim records source process/cycle, exact output definition/version, quantity, commit state and one destination transaction. It is provenance, not a second stock ledger; replay returns the committed result and cannot create another batch.
- Economy/Storage owns the authoritative perishable-food batch freshness record and elapsed-exposure accumulator from the output/acquisition commit, regardless of whether the batch is stored, carried or in transit. Inventory owns physical quantity/custody and references that record. Transfer, crop-cycle closure, re-storage or save/restore never restarts freshness.
- Crop/group definition version, crop-cycle/group record schema, catalog/manifest revision, world-generation revision and game build remain separate compatibility dimensions. Required unresolved source, output or destination references fail closed before live mutation; no speculative migration is implied.
