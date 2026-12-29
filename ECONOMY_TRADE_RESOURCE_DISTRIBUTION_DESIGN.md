# AFTER ZERO — Economy, Trade & Resource Distribution Design

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Date: 2026-12-29
- Product authority: `GDD.md`, `DECISIONS.md`
- MVP authority: `MVP.md`
- Related design references: `WORLD_DISTRICT_BIBLE.md`, `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md`, `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md`, `FACTION_DOSSIERS.md`, `CHARACTER_BIBLE.md`, `MAIN_QUEST_CATALOG.md`

> This document proposes the full-game economy and resource-distribution model. The current default-release recommendation is direct barter and recorded obligations without a universal currency; this remains Proposed, not approved Canon. Exact prices, item quantities, production rates, named suppliers, real-world locations, faction identities and all numerical examples remain subject to content definition and prototype validation. This document does not expand MVP 0.1.

---

## 1. Purpose and design goals

The economy of AFTER ZERO is a constrained network of goods, services, labor, access, information, and risk in a city after systemic collapse. It should make resources meaningful without turning play into accounting software.

The economy must:
- support immediate personal survival and longer-term community resilience;
- make scavenging, carrying, storing, repairing, producing, and trading distinct choices;
- explain why resources exist where they are found and why they become scarce;
- connect local inventories to settlement needs and regional activity;
- allow communities to specialize without becoming self-sufficient in everything;
- make routes, safety, time, trust, and information matter to exchange;
- support barter and negotiated exchange without presuming a universal currency;
- preserve causal accounting across travel, storage, consumption, production, loss, and save/load;
- remain readable to the player and affordable on the target hardware;
- permit independent, cooperative, trade-focused, combat-focused, and community-building playstyles.

The economy is not intended to simulate every transaction in the city. It simulates changes that can affect survival, access, relationships, exploration, or meaningful world outcomes.

## 2. Canon, proposed design, and unknowns

### 2.1 Established product foundations

The GDD establishes:
- resource scarcity and survival as central gameplay pressures;
- player inventory based on weight and carrying capacity, not a complex physical grid;
- scavenging and resource collection as part of the core loop;
- crafting, repair, and upgrades as broader game systems;
- food and water consumption as survival needs;
- dynamic trade between groups, with prices and access affected by resource scarcity, group needs, and regional conditions;
- background economic simulation with a simple, understandable player interface;
- no requirement for complex caravans or elaborate trade networks in the approved product decision;
- resource access and economic conditions can change as a consequence of player decisions.

The World District Bible establishes distinct resource opportunities by district family and prohibits unlimited, causeless restocking. Essential resources should not depend on one mandatory location, and depleted locations must retain persistent state.

### 2.2 Proposed, not approved

This document proposes:
- a layered resource taxonomy and ledger model;
- supply, demand, scarcity, and exchange evaluation;
- local price/value bands and trade negotiation rules;
- production, repair, replenishment, spoilage, and logistics constraints;
- economic event records and anti-exploit controls;
- player-facing trade and community economy interfaces.

Exact resource catalog, item values, faction specializations, production yields, local exchange conventions and market rules remain open. The default recommendation is no universal currency in the first full-game release; any later currency proposal requires a demonstrated gameplay need and explicit scope review.

### 2.3 Explicit unknowns

Do not assume:
- a universal currency or fixed monetary economy;
- that all communities accept the same exchange medium;
- that any specific faction controls a particular supply chain;
- exact city geography or district placement;
- exact stock levels, population sizes, or daily consumption values;
- a guaranteed source of fuel, medicine, ammunition, food, or clean water;
- that pre-collapse commercial prices remain meaningful after collapse.

## 3. Economy architecture: five connected layers

### 3.1 Personal layer

The player's carried inventory and equipment. This is exact and immediately interactive. Every pickup, use, drop, transfer, and consumption changes authoritative item state.

### 3.2 Site layer

A building, container, shop, workshop, farm, clinic, vehicle storage area, or other physical location. Site stock is persistent and tied to location, condition, access, and provenance. A searched or depleted container does not refill without a valid replenishment cause.

### 3.3 Settlement layer

A safehouse or community's stores, reservations, service capacity, production, needs, and policies. This layer aggregates stock from its actual storage sites; it must not duplicate it.

### 3.4 Regional layer

Trade availability, resource pressure, route reliability, production capacity, local demand, and major transfers between settlements. This can use simplified aggregate simulation when areas are inactive.

### 3.5 World layer

Only global conditions belong here: broad time, environmental context, systemic disruptions, and carefully defined aggregate indicators. Local inventory and local scarcity must not be copied into a global stock variable without a documented aggregation rule.

## 4. Resource taxonomy

The final item catalog is a separate content deliverable. For simulation and balancing, classify resources by function.

| Category | Examples (illustrative) | Main constraints |
|---|---|---|
| Food and nutrition | packaged food, preserved food, ingredients | spoilage, preparation, water, storage |
| Water | sealed water, treated water, untreated sources | contamination, treatment capacity, containers |
| Medical | first aid, dressings, medicines, specialist treatment | condition, expiry, skill, limited supply |
| Fuel and energy | fuel, batteries, generator inputs | storage safety, compatibility, degradation |
| Materials | timber, metal, fabric, fasteners | weight, processing, tool requirements |
| Components | mechanical/electrical parts | compatibility, condition, rarity |
| Tools and equipment | hand tools, repair tools, protective equipment | durability, maintenance, skill |
| Weapons and ammunition | melee/ranged equipment and compatible ammunition | condition, compatibility, scarcity, noise risk |
| Clothing and protection | garments, footwear, protective layers | condition, fit, environmental suitability |
| Agricultural inputs | seeds, tools, water, soil amendments | season, land, labor, time |
| Information and access | route knowledge, permits, trusted introductions | reliability, authority, exclusivity |
| Services and labor | medical care, repair, transport, security, work time | skill, capacity, risk, availability |

Information, access, labor, and services are not ordinary inventory items. They may be exchanged or committed, but require their own state and fulfillment rules.

### 4.1 Resource properties

Where relevant, each resource definition should declare:
- stable `resource_id`;
- category and tags;
- unit and stack rules;
- weight and carrying implications;
- condition/quality model;
- perishability or degradation;
- storage and handling constraints;
- compatible uses and recipes;
- substitute resources;
- production inputs and outputs;
- trade restrictions or special handling;
- localization and UI display metadata.

Do not add a condition system to every trivial item if it has no gameplay effect.

### 4.2 Substitution

Some goods can substitute for others, but never assume perfect equivalence. A substitute may be less effective, require additional labor, create risk, or be unacceptable to a particular service or buyer. Substitution rules must be explicit and visible when they affect a player decision.

## 5. Supply, demand, and scarcity

### 5.1 Supply is not one number

For a settlement or market context, distinguish:
- physical stock;
- accessible stock;
- reserved stock;
- incoming stock;
- stock in transit;
- stock committed to an agreement;
- unusable, damaged, contaminated, or spoiled stock;
- expected replenishment;
- known local production capacity.

A useful availability calculation is:

`Accessible = UsablePhysical - ValidReservations - RestrictedStock`

Incoming and in-transit goods are not currently accessible. Forecast availability may include them, but must be labeled as expected rather than present.

### 5.2 Demand

Demand derives from:
- population actually present;
- survival and care needs;
- active services;
- work and production plans;
- repairs and maintenance;
- strategic reserve policy;
- agreed deliveries and obligations;
- expected near-term disruption.

Demand should be expressed over a relevant time horizon. A settlement may have enough food for today but not enough to sustain a planned operation next week. The UI should distinguish immediate shortage from projected shortage.

### 5.3 Scarcity bands

Proposed player-facing bands:
- Abundant
- Available
- Tight
- Scarce
- Critical
- Unavailable

Bands should be based on accessible stock relative to expected demand and replenishment confidence. Exact thresholds are balancing parameters, not Canon facts. A band must not imply certainty when the simulation has incomplete information.

**Proposed first-pass coverage thresholds:** calculate `coverage_days = accessible_usable_stock / average_daily_demand` over the relevant local demand horizon. Reservations and restricted stock are excluded; incoming and in-transit stock are excluded until delivery completes. Use these starting bands for goods with measurable daily demand:

| Availability band | Proposed coverage |
|---|---:|
| Abundant | 14 or more days |
| Available | 7 to less than 14 days |
| Tight | 3 to less than 7 days |
| Scarce | 1 to less than 3 days |
| Critical | More than 0 but less than 1 day |
| Unavailable | 0 usable units |

If demand is zero or cannot be estimated credibly, show `Not evaluated` rather than Abundant. For non-consumable materials and services, use the next valid work-order demand horizon and show the horizon in the detail view; do not compare unlike resources through one universal unit. A low-confidence demand estimate must display a confidence qualifier and may not upgrade a band based on speculative replenishment.

These thresholds are initial UI/economy tuning defaults only. They do not create fixed prices, guarantee stock or override community reserve policy. Prototype scenarios must include a 1-person survivor, the proposed 25–40-person town population, and a short disruption to verify that bands communicate shortages early without flooding the player with warnings.


### 5.4 Local scarcity

Scarcity is local and contextual. A resource may be plentiful in one district and unavailable in another because of:
- prior scavenging;
- local consumption;
- production capacity;
- damaged infrastructure;
- route disruption;
- access restrictions;
- hoarding or reserve policy;
- environmental conditions;
- infected pressure;
- unreliable information.

Do not apply one global price or scarcity value to every district.

## 6. Resource provenance and lifecycle

Every meaningful stock change should have a cause and an auditable path.

### 6.1 Stock lifecycle

A resource batch or stack may move through:
- Generated/Placed by authored world setup;
- Discovered;
- Available;
- Reserved;
- Picked Up;
- Stored;
- In Transit;
- Delivered;
- Consumed;
- Processed;
- Repaired/Recovered;
- Spoiled;
- Damaged;
- Lost;
- Abandoned;
- Destroyed.

Not every item needs a unique batch record, but important or perishable stocks may require provenance and condition tracking.

### 6.2 Provenance

Track source where it matters:
- authored initial placement;
- scavenged site;
- community production;
- trade receipt;
- recovered equipment;
- quest/event reward;
- returned or repaired item.

Provenance helps prevent infinite restocking, supports quest logic, and explains where community reserves came from. It should not create unnecessary tracking overhead for low-value common items.

### 6.3 Depletion and replenishment

A depleted site can replenish only through a valid source:
- new production;
- delivery;
- recovery from another source;
- explicitly authored event;
- a defined renewable process.

A site must not refill merely because the player leaves and returns, reloads a save, or advances time. Renewable resources still have capacity, time, environmental, and access constraints.

## 7. Scavenging and world distribution

### 7.1 District identity

Use the six approved land-use families as distribution context within the five proposed town districts; these families are not six additional districts:
- Residential: household supplies, food, clothing, tools, personal goods.
- Commercial: packaged goods, consumer items, specialist retail stock, storage.
- Industrial: materials, components, tools, maintenance supplies, justified fuel or machinery.
- Medical: medical supplies and care equipment, with controlled access and finite stock.
- Military/Security: specialized equipment and information, limited and plausibly controlled.
- Outskirts: natural/production resources, materials, and transport opportunities where justified.

These are resource tendencies, not guaranteed loot tables or a promise that every district contains every listed item.

### 7.2 Placement rules

- Place resources according to building function, local history, and plausible use.
- Avoid placing high-value goods solely to reward arbitrary exploration.
- Avoid a single mandatory source for critical resources.
- Provide multiple plausible acquisition paths for essential needs, without making any path risk-free.
- Respect storage capacity, packaging, access, and condition.
- Keep distribution consistent with world state and scenario start conditions.
- Preserve authored landmark and narrative logic.

### 7.3 Scavenging states

A searchable site/container may be:
- Unsearched;
- Partially Searched;
- Depleted;
- Restricted/Locked;
- Inaccessible;
- Replenishment Pending;
- Replenished (with recorded cause).

Search progress and depletion must persist where required. Search results should be bounded by remaining stock, container capacity, and item placement. Randomization may vary contents within authored constraints, but must not create resources from nothing.

### 7.4 Search risk and opportunity cost

Scavenging has costs beyond inventory weight:
- time exposed;
- noise and visibility;
- route risk;
- tool wear;
- carrying capacity consumed;
- opportunity cost of leaving another task;
- possible contamination or item damage.

The game should communicate material risks without revealing hidden certainty.

## 8. Production, processing, repair, and renewal

### 8.1 Production contract

A production activity requires:
- a valid recipe or process definition;
- appropriate location and equipment;
- available inputs;
- capable labor;
- time;
- operating conditions;
- storage/output capacity;
- an interruption and failure policy.

Output must be bounded by input quantities, throughput, labor, skill, equipment condition, and environment. No production activity creates free inputs.

### 8.2 Production types

Potential full-game production categories:
- food preparation and preservation;
- agriculture and animal/plant production if separately designed;
- water collection and treatment;
- material processing;
- repair and refurbishment;
- crafting and assembly;
- energy generation;
- medical preparation or service delivery.

These are design categories, not an approved recipe list. Each requires separate content and balancing.

### 8.3 Repair and durability

Repair should restore function or condition only when suitable materials, tools, skill, and time are available. Repair may be partial, temporary, or imperfect. Avoid universal repair kits that solve every equipment problem unless explicitly designed as a limited abstraction.

### 8.4 Renewable versus finite sources

Classify sources as:
- finite stock;
- slowly replenishing stock;
- renewable under conditions;
- produced by labor;
- recovered through recycling or dismantling.

Renewable does not mean unlimited. Soil, water, growing time, environmental conditions, labor, and infrastructure constrain output.

### 8.5 Service capacity

Medical care, repair, transport, and security are capacity-limited services rather than item stacks. They require staff, skills, equipment, time slots, and operating conditions. A community cannot promise more service than it can deliver.

## 9. Storage, preservation, and logistics

### 9.1 Storage

Storage locations should define:
- capacity by weight, volume, or category where needed;
- access permissions;
- protection from weather, theft, pests, or damage;
- handling requirements;
- refrigeration/preservation capability if implemented;
- ownership/custody;
- condition and inspection state.

Do not impose detailed container volume simulation on every small object if weight and simple capacity are sufficient for gameplay.

### 9.2 Spoilage and degradation

Perishability depends on item class, condition, storage, and environment. Use category-level or batch-level timers only where spoilage matters. The system must not spoil all goods at the same rate. The player should receive understandable feedback about risk and storage quality.

#### 9.2.1 Initial perishable-goods defaults — Proposed

The item catalog owns item-specific storage profiles and the only authoritative spoilage clock. The initial defaults are:
- Fresh produce: 5 days at ambient storage; 10 days in protected cool storage.
- Prepared meal: 1 day ambient; 3 days cool.
- Potato: 5 days ambient; 14 days cool.
- Cabbage: 4 days ambient; 10 days cool.
- Carrot: 7 days ambient; 21 days cool.
- Dry beans and sealed dry staples: 180 days in dry sealed storage.
- Eggs: 5 days ambient; 14 days cool.
- Raw milk: 6 hours ambient; 2 days cool.
- Raw meat: 1 day ambient; 3 days cool.
- Sealed safe drinking water does not spoil; contamination is an explicit event/state, not an automatic age timer.

“Cool” is the Item Catalog's sustained 0–10°C, dry/protected storage profile, not a synonym for any indoor container. The Item Catalog defines the only item-specific shelf-life defaults; Economy/Storage owns the single batch-quality clock and the authoritative food/water safety state. Actual spoilage transitions, offline time and contamination consequences still require persistence and food-safety prototype validation. Agriculture and Environment may supply conditions but must not run a second clock.

### 9.3 Transport

A transfer requires:
- source stock and authority to release it;
- destination and receiver;
- carrier/transport capacity;
- route and travel estimate;
- custody state;
- risk and interruption handling;
- delivery verification.

Goods are not available at the destination until delivery is completed. Goods in transit are not available at the source. Partial delivery must reconcile delivered, remaining, damaged, lost, and returned quantities.

### 9.4 Route reliability

Route viability depends on known hazards, current conditions, distance, access, time, and transport capability. Route knowledge can be stale. A route marked safe is not guaranteed safe forever. Route disruption may change trade availability and local scarcity without instantly changing physical stock.

### 9.5 Caravans and abstraction

The GDD does not require complex caravans or elaborate trade networks. If later content needs a convoy, represent it as a bounded operation with participants, cargo, route, time, risk, and custody transitions. Off-screen trade can use abstracted delivery events when no player-facing tactical detail is needed.

## 10. Trade and exchange model

### 10.1 No assumed universal currency

The economy must support barter and negotiated exchange. A currency may be considered later if the product owner approves its role and world rationale. Until then:
- goods can be exchanged directly;
- services can be offered for goods or obligations;
- parties can agree on deferred delivery or reciprocal aid;
- local conventions may exist without becoming universal;
- the UI may show comparative value bands without claiming an official price.


**Recommended default-scenario policy — Proposed:** use direct barter, negotiated exchanges and recorded favors/obligations; do not introduce a universal cash currency in the first full-game release. Communities may use local measures or informal tokens for convenience, but those must not become a mandatory global currency or a second inventory economy. Every exchange must still resolve into explicit item/service quantities, condition, custody and agreed obligations.
### 10.2 Exchange value

Value is contextual and may depend on:
- local supply and demand;
- urgency and time horizon;
- quality and condition;
- buyer's capabilities and current needs;
- seller's reserve policy;
- route and delivery risk;
- trust and prior fulfillment;
- alternatives and substitutes;
- storage and handling costs;
- political or access constraints.

A high-value item is not necessarily useful to every buyer. A community may refuse an offer because it cannot use the item, cannot spare the labor, or cannot accept the associated risk.

### 10.3 Trade quote

A quote should include:
- requested goods/services;
- offered goods/services;
- quantities or limits;
- quality/condition expectations;
- delivery location and window;
- route and custody assumptions;
- obligations and exceptions;
- quote validity;
- known uncertainty.

Quotes can change when supply, demand, route status, or authority changes. A quote is not a completed trade.

### 10.4 Negotiation outcomes

Possible outcomes:
- Accepted;
- Counteroffer;
- Accepted with conditions;
- Deferred;
- Rejected;
- Suspended pending information;
- Cancelled due to changed conditions.

Negotiation should be readable and concise. Do not require the player to haggle through many repetitive dialogue turns to obtain a fair exchange.

### 10.5 Trade agreement lifecycle

Proposed states:
1. Draft
2. Proposed
3. Negotiating
4. Accepted
5. Reserved
6. Ready for Dispatch
7. In Transit
8. Partially Delivered
9. Completed
10. Disputed
11. Breached
12. Cancelled
13. Expired

State transitions require valid authority and conditions. A completed agreement is immutable in its historical record; corrections are appended as compensating events.

### 10.6 Credit and obligations

Deferred exchange creates an obligation, not free stock. Record debtor, creditor, scope, due condition, evidence, permitted transfer, dispute state, and settlement. Avoid complex interest/debt instruments unless later approved. A promise to deliver is not equivalent to goods already delivered.

## 11. Dynamic local price and availability model

### 11.1 Design intent

The GDD approves dynamic trade conditions influenced by scarcity, group needs, and regional conditions, primarily simulated in the background. The player interface should be simple.

### 11.2 Internal evaluation

A trade evaluation may consider:
- accessible stock relative to forecast demand;
- protected reserve and planned commitments;
- buyer need and urgency;
- route reliability and transport cost;
- item condition and substitutability;
- counterpart reliability and outstanding obligations;
- current local policy and access restrictions.

The implementation may use bounded formulas, lookup bands, or authored rules. This document does not prescribe exact coefficients or a single mathematical price equation.

### 11.3 Player-facing output

Prefer:
- favorable / fair / unfavorable exchange;
- common / limited / scarce / critical availability;
- reliable / uncertain / risky delivery;
- immediate / delayed fulfillment.

Show exact quantities and item condition when the player is committing inventory. Avoid exposing a fictitious universal market price if the world has no approved currency.

### 11.4 Anti-manipulation rules

The system should not permit:
- infinite buy/sell arbitrage through instant price refresh;
- repeated save/load to reroll stock or quotes;
- selling reserved or committed goods;
- exploiting duplicate market inventories;
- generating stock by repeatedly opening a trade screen;
- price changes unrelated to any meaningful local cause.

## 12. Community economy and distribution policy

### 12.1 Community priorities

Community resource policy may define:
- essential operating stock;
- emergency reserve;
- protected service allocation;
- maintenance and production inputs;
- tradeable surplus;
- rationing rules;
- allocation review triggers.

Policies are proposals for the full game and do not create a complex management requirement in MVP.

### 12.2 Allocation

Allocation decisions should consider urgency, vulnerability, service continuity, fairness as locally understood, and available alternatives. A policy may be contested or unevenly applied. The player should see the reason and trade-off when a decision materially affects them.

### 12.3 Internal transfers

Transfers between storage sites within one community still require accounting. A transfer changes location/custody, not total stock. Failed transfers must restore or reconcile the source reservation.

### 12.4 Rationing and shortage

Shortage response may include:
- conservation;
- substitution;
- reduced discretionary use;
- negotiated imports;
- local production;
- relocation or evacuation;
- temporary service limits;
- fair or contested rationing.

The system should provide warning and response windows where plausible. It must not guarantee recovery if the community lacks viable options.

## 13. Regional resource networks

### 13.1 Network model

Represent the regional economy as a graph:
- nodes: sites, settlements, production locations, service hubs;
- edges: routes, access agreements, communication links where relevant;
- flows: goods, labor, services, information, and obligations.

An edge has travel cost, capacity, access status, known risk, reliability, and last verification. Not every road needs a detailed economic simulation; focus on routes that affect meaningful trade or survival.

### 13.2 Specialization and dependency

Communities may specialize based on location, skills, equipment, and history. Specialization creates interdependence but must not make a single supplier an unavoidable bottleneck. Multiple plausible paths should exist for critical needs, though they may differ in cost and risk.

### 13.3 Disruption

A route or supplier disruption can cause:
- delayed deliveries;
- local shortage;
- substitution;
- price/value shifts;
- reserve drawdown;
- negotiation changes;
- production slowdown;
- migration or relocation pressure.

Disruption must propagate through actual dependencies. Do not globally penalize unrelated settlements.

### 13.4 No global omniscience

Each settlement's trade decisions use the information it has. A distant shortage does not change every market instantly unless communication or a visible systemic event carries that information.

## 14. Player economy and progression

### 14.1 Player as scavenger, producer, trader, or community member

The player may specialize in:
- scavenging and exploration;
- transport and delivery;
- repair and crafting;
- gathering or production;
- trading and negotiation;
- community provisioning;
- combat support or security.

These are supported approaches, not mutually exclusive character classes.

### 14.2 Carrying capacity and meaningful choices

The approved weight-based inventory makes carrying capacity a strategic constraint. Item value should be considered alongside:
- weight;
- immediate survival utility;
- condition;
- stack size;
- use opportunity;
- destination need;
- risk of carrying it;
- opportunity cost of leaving other goods.

Avoid creating a single universally optimal loot priority.

### 14.3 Progression without inflation

Player capability may improve through equipment, skills, relationships, access, and infrastructure. Avoid endless numerical price inflation or exponential resource requirements. Progression should unlock options and reduce friction, not erase scarcity or trivialize survival.

### 14.4 No mandatory merchant loop

The player should not be forced to trade to progress. Scavenging, crafting, direct aid, exploration, and other routes should remain viable within the approved design. Trade should create opportunity and social consequence, not become a repetitive toll gate.

## 15. Events and economic consequences

Economic events may include:
- discovery of a previously inaccessible stockpile;
- a damaged storage facility;
- a failed delivery;
- a local production breakthrough or failure;
- a route closure;
- a sudden increase in demand;
- a service outage;
- a trade dispute;
- a community reserve release;
- a verified contamination or spoilage event;
- recovery of tools or infrastructure.

Each event must define:
- trigger and preconditions;
- affected resources and entities;
- source of information;
- stock and service deltas;
- duration or expiry;
- player visibility;
- possible responses;
- persistence and replay behavior.

A narrative event reward must be reconciled with stock accounting. Quest logic must not silently create goods outside the economy ledger.

## 16. Simulation fidelity and performance

Align with the regional simulation design:

### 16.1 Active local economy

Use exact item and transaction state for player-visible inventories, containers, nearby shops, and direct transfers. Avoid background price recomputation every frame.

### 16.2 Near-region economy

Use scheduled stock, need, production, delivery, and route updates. Resolve only meaningful changes between intervals.

### 16.3 Inactive regional economy

Use aggregate stock bands, production capacity, demand pressure, obligations, and major delivery events. Do not simulate every item or individual transaction off-screen.

### 16.4 Fidelity transitions

When a region becomes active:
- materialize local inventories from authoritative aggregate state;
- reconcile storage and site stock;
- preserve reservations and in-transit goods;
- prevent double-counting;
- retain depletion and production history.

When it becomes inactive:
- aggregate only after validating exact local transactions;
- preserve exceptions and high-value item identities where needed;
- record the aggregation boundary and time.

### 16.5 Performance controls

- Event-driven and scheduled updates over per-frame economic simulation.
- Bounded number of active markets and trade evaluations.
- Cache quotes only with explicit invalidation conditions.
- Avoid pathfinding for every hypothetical trade.
- Profile with representative population and resource counts before selecting update cadence.
- Performance targets remain subject to actual hardware benchmark.

## 17. Persistence, transactions, and integrity

### 17.1 Authoritative ownership

- Inventory/economy owns physical stock, reservations, item transfers, and consumption.
- Production owns work orders and output claims until output is committed to inventory.
- Faction/community simulation owns policy, priorities, and obligations.
- Regional simulation owns aggregate regional activity and transfer scheduling.
- World/time systems own time and environmental state.

Other systems request validated transactions; they do not directly edit stock quantities.

### 17.2 Transaction rules

A stock transfer should be atomic across:
1. validation of source ownership and available quantity;
2. reservation;
3. dispatch/custody transition;
4. delivery confirmation;
5. destination credit;
6. source reservation settlement.

If any stage fails, the system must define whether stock returns, remains in transit, or becomes a recorded loss. No silent duplication or disappearance.

### 17.3 Idempotency

Every transaction/event has a stable ID and replay protection. Reprocessing a completed pickup, delivery, consumption, production output, or quest reward must not apply it twice.

### 17.4 Save/load

Persist authoritative stock, condition, location, reservations, commitments, transit, production jobs, depletion, and relevant economic events. Recomputed presentation values may be regenerated. Save/load must preserve transaction boundaries and not reroll stock or market quotes arbitrarily.

### 17.5 Versioning

This design does not authorize a save schema change, migration, or persistence implementation. Such work requires separate technical design, compatibility tests, and approval.

## 18. UI and player communication

The economy UI should answer:
- What do I have?
- What can I carry?
- What does this place plausibly contain?
- What is scarce here?
- What does this community need?
- What am I committing?
- When and where will delivery occur?
- Why did the exchange terms change?
- What is uncertain or at risk?

Recommended presentation:
- exact item counts for the player's own inventory and direct trade commitments;
- qualitative scarcity bands for uncertain or aggregate regional state;
- clear condition and spoilage warnings where relevant;
- simple comparison of offered versus requested goods;
- visible delivery, reservation, and obligation states;
- concise reason tags such as local shortage, route risk, reserve policy, or damaged stock.

Avoid a universal commodity exchange screen, excessive decimal values, and constant price ticker updates unless separately approved as a product direction.

## 19. Balancing and economy health metrics

Internal balancing may monitor:
- survival-resource availability over time;
- time and risk required to obtain essential supplies;
- proportion of stock from scavenging, production, recovery, and trade;
- stock depletion and replenishment rates;
- trade completion and breach rates;
- reserve adequacy;
- route disruption impact;
- player carry-weight utilization;
- frequency of forced backtracking;
- number of viable alternatives for essential resources;
- economic snowballing or dead-end conditions.

Metrics are diagnostic, not player-facing goals. Exact targets must be derived from playtests and approved pacing.

## 20. QA and validation matrix

| Area | Required validation |
|---|---|
| Stock ownership | No duplicate authoritative quantity across site, settlement, and region |
| Scavenging | Depletion persists across leave/reload and replenishes only with cause |
| Scarcity | Bands reflect accessible stock and demand, not inaccessible reserves |
| Production | Output cannot exceed valid inputs, capacity, labor, and time |
| Spoilage | Only applicable resources degrade under valid conditions |
| Storage | Capacity, access, protection, and custody are enforced |
| Trade | Quote and acceptance do not create or transfer stock prematurely |
| Delivery | In-transit and partial delivery reconcile correctly |
| Price/value | Terms respond to local causes and remain bounded |
| Knowledge | Factions do not react to unknown stock or hidden events |
| Route | Disruption affects only dependent flows and settlements |
| Rationing | Allocation respects policy and records consequences |
| Save/load | Transactions, depletion, and quotes do not reroll or replay |
| Exploits | No infinite arbitrage, duplicate rewards, or free restocking |
| Performance | Scheduled updates remain within measured budgets |
| Player agency | Non-trading playstyles remain viable |

### 20.1 Required scenario tests

1. The player searches a container, leaves, reloads, and returns; depleted stock remains depleted.
2. A settlement reserves supplies for a medical need; those supplies cannot also be sold.
3. A trade is accepted but not dispatched; neither party receives the goods prematurely.
4. A shipment is partially delivered; all remaining and lost quantities reconcile.
5. A route closes; only dependent deliveries and markets are affected.
6. A local shortage changes exchange terms while a distant settlement remains unaffected until informed.
7. A production job is interrupted; inputs and partial outputs reconcile without duplication.
8. A perishable stock degrades only under the defined storage/environment rules.
9. A quest reward is granted once and appears in the authoritative inventory.
10. A region switches between detailed and aggregate simulation without changing total stock.
11. A player attempts save/load quote rerolling; stock and transaction state remain consistent.
12. A community can meet essential needs through more than one plausible path without infinite replenishment.

## 21. MVP 0.1 boundary

**This document does not expand or alter the approved MVP.**

The approved MVP includes only:
- a small authored neighborhood;
- limited resource points and searchable containers;
- basic scavenging and inventory;
- a limited set of items;
- food and water consumption;
- the core loop of exploration, threat response, survival management, and return to the safehouse;
- reliable save/load of the MVP session.

The following remain outside MVP 0.1:
- full economy simulation;
- dynamic market pricing;
- faction and settlement economies;
- trade agreements and regional exchange networks;
- production chains and advanced crafting;
- agriculture and renewable resource systems;
- macro supply/demand simulation;
- caravans and off-screen logistics;
- complex spoilage and storage infrastructure;
- regional resource redistribution.

The MVP may use authored, finite item placement and simple inventory transactions. Any required placeholder must remain narrow and must not be mistaken for the full economy described here.

## 22. Open design questions

### 22.1 Recommended default-scenario economic policy — Proposed

- **Exchange:** direct barter, negotiated exchange and recorded favors/obligations. No universal currency, mandatory cash inventory, interest system or global price ticker in the first full-game release.
- **Trade information:** show exact quantities and condition when the player commits an exchange; use local availability bands (Abundant, Available, Tight, Scarce, Critical, Unavailable) for broader market knowledge. Do not pretend that barter has one objective universal monetary value.
- **Condition/provenance:** track condition only where it changes use or safety: perishable food, water contamination, medicine expiry/handling, fuel safety, tools/equipment durability and committed/contaminated materials. Ordinary bulk materials use quantity and ownership/custody; do not add durability to every plank, bolt or scrap unit.
- **Units:** discrete objects use count; liquids use volume; bulk construction materials use weight or a simple standardized bundle. The item catalog owns the final item-specific unit and stack metadata. The player inventory remains weight/capacity based.
- **First-release economic activities:** scavenging, direct trade, basic food/water processing, limited crop production, repair, and a small number of community services. No deep industrial automation, complex commodity futures, or player-run universal market.
- **Tradeable services:** medical care, repair, transport, route information and labor may be exchanged only when a real provider, capacity, time window and fulfillment state exist. A promise is an obligation, not delivered stock.
- **Storage/spoilage:** only goods with a meaningful safety or quality consequence degrade. Storage conditions affect the relevant goods; no arbitrary daily decay of all inventory.
- **Scenario stock:** initial stock is authored or seeded within bounded local scarcity bands and settlement needs. Never guarantee a dominant trade loop or duplicate resources through scenario resets.
- **Simulation cadence:** exact update frequency is a performance parameter. Nearby transactions are immediate and authoritative; inactive regions use scheduled/coarse updates while preserving provenance and ledger reconciliation.

### 22.2 Remaining validation work

- Measure local scarcity, trade fairness, resource throughput and player inventory burden in repeatable scenarios.
- Validate that barter remains legible without a universal currency and that favors/obligations cannot duplicate goods.
- Tune scarcity bands, storage duration, service capacity and regional update cadence from prototype data.
- Freeze item-specific units and condition rules during the content-schema audit.

These are Proposed defaults and evidence gates, not new Canon or permission to expand MVP 0.1.

## 23. Change governance

- This is a proposed design reference, not a Canon approval.
- GDD decisions remain authoritative where this document offers additional detail.
- Any new currency, economy pillar, or material change to player-facing trade requires explicit product-owner approval and a DECISIONS.md entry.
- Any MVP scope change requires separate approval.
- Implementation requires technical architecture, persistence contracts, performance budgets, and test evidence.
- Proposed resource distributions must not establish unapproved city geography, faction identities, or historical facts.

---

**End of document.**
