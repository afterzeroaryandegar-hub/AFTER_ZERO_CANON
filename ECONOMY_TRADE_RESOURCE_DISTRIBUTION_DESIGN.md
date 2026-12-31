# AFTER ZERO — Economy, Trade & Resource Distribution Design

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Date: 2026-12-29
- Product authority: `GDD.md`, `DECISIONS.md`
- MVP authority: `MVP.md`
- Related design references: `WORLD_DISTRICT_BIBLE.md`, `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md`, `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md`, `FACTION_DOSSIERS.md`, `CHARACTER_BIBLE.md`, `MAIN_QUEST_CATALOG.md`

> This document proposes the full-game economy and resource-distribution model. It does not approve a currency, exact prices, item quantities, production rates, named suppliers, real-world locations, faction identities, or any new Canon. It does not expand MVP 0.1. All numerical examples, thresholds, and mechanics are illustrative until tested and approved.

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
- local qualitative value references and agreement-specific trade negotiation rules;
- production, repair, replenishment, spoilage, and logistics constraints;
- economic event records and anti-exploit controls;
- player-facing trade and community economy interfaces.

The bounded item catalog, proposed item values and production-yield baselines are specified; final approval/balance validation remains. Barter-first exchange and local accounting are the current director recommendation; no universal currency is assumed. Community specializations and market behavior remain Proposed pending final review.

### 2.3 Explicit unknowns

Do not assume:
- a universal currency or fixed monetary economy;
- that all communities accept the same exchange medium;
- that any specific faction controls a particular supply chain;
- exact authored city layout or district placement; the city itself is fictional and compact;
- final scenario-specific stock instances and population realization; proposed community ranges/defaults are in FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md 3.3.1, and crop/animal yield ranges are in AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md 6.4.2 and 8.5.1; all remain Proposed pending final review/balance;
- a guaranteed source of fuel, ordinary medicine or ammunition. Food and safe-water access follow the protected opening balance and multi-route fairness rules in Section 7.1.4. The special Zombie Infection medicine has its separate one-entitlement discoverable path and non-duplicating fallback;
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

**Item/resource representation authority:** ITEM_RESOURCE_CONTENT_CATALOG.md Section 6.10 distinguishes carried physical items, batch/site/settlement stock, services/labor, knowledge/access facts and world objects. Economy aggregates stock by location/settlement but never duplicates Inventory custody. Services such as medical care, repair, transport and security remain capacity records, not item stacks.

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

Use the four approved map areas as the only geographic distribution context:

| Map area | Typical resource tendencies | Embedded service/building functions |
|---|---|---|
| Residential | Household food/water, clothing, ordinary tools, small personal supplies and limited first-aid items | Homes, shared shelter and neighborhood services |
| Central/Commercial | Packaged goods, general retail stock, food/water trade, records, office supplies and the city's concentrated medical stock | Grocery, small shops, pharmacy, civic office and the single small medical center |
| Industrial/Services | Timber/metal/components, repair tools, electrical/mechanical parts, maintenance supplies, limited fuel and utility equipment | Main workshop, warehouse, garage and small municipal utility facility |
| Outskirts | Crop/animal inputs and outputs, locally gathered resources, farm tools, limited materials and roadside transport supplies | Farmstead/garden, agricultural shed and optional roadside service stop |

Medical, security, agriculture and logistics are building/service-use functions inside these four areas, not separate districts. Medical items may exist in small amounts in homes or shared stores, but specialist medical stock is concentrated in the clinic/pharmacy/controlled community supply. Security equipment is limited and may occur in a small optional watch post or shared stores; there is no military district or guaranteed weapons cache.

These are resource tendencies, not guaranteed loot tables or a promise that every building contains every listed item.

### 7.1.1 Building-archetype distribution matrix — PROPOSED

The matrix below maps the finite 18 building archetypes from WORLD_DISTRICT_BIBLE.md 7.4 to plausible resource categories. It is a category-eligibility guide, not a fixed quantity, probability or guaranteed loot table.

| Building archetype | Plausible resource categories | Stock character / access |
|---|---|---|
| Starting home | Basic food/water, clothing, household tools, physical records, very limited first aid | Small finite opening stock; opening balance is authored separately. |
| Shared community hall/shelter | Bulk food/water, clothing, general tools, dressings/medicine, records and shared equipment | Community-owned, reserved/allocated stock; access governed by the actual community state. |
| Small medical center | Dressings, general medicine, medical tool kit, physical records, safe water and controlled special medicine source | Finite controlled stock; special medicine is governed by Survival 9.6, not random loot. |
| General grocery | Basic and preserved food, fresh produce where appropriate, safe/untreated water | Finite retail stock; perishables use batch quality states. |
| Main workshop | General tools, wood/metal/components, fasteners, lubricant and limited fuel | Finite site stock plus documented repair/production outputs. |
| Warehouse/cargo storage | Bulk food, materials, components, equipment or fuel according to a recorded manifest/history | Finite custody-tracked cargo; no arbitrary mixed high-value loot. |
| Small municipal utility facility | Electrical/mechanical components, batteries, tools and compatible fuel | Finite service stock tied to an actual utility node; not a general loot warehouse. |
| Small farmstead/garden | Seed batches, compost, agricultural tools, feed, fresh produce, eggs/milk and water where available | Production output is renewable only under plot/group, season, labor, feed and water constraints. |
| Detached/row houses | Household food/water, clothing, tools, physical records and rare first aid | Small finite household stock; varied occupancy/looting state. |
| Small apartment block | Household goods, shared storage, limited food/water and records | Aggregate/household stock; no assumption that every unit is occupied or stocked. |
| Local pharmacy | General medicine, dressings, medical tools and controlled special medicine source where authored | Finite, access-controlled stock; no guaranteed special medicine in every pharmacy. |
| Hardware/general-goods shop | Hand tools, cutting/fastening tools, fasteners, batteries, light sources and general materials | Finite retail stock; item compatibility remains explicit. |
| Small civic/service office | Physical records, maps, keys/access credentials, batteries and ordinary office supplies | Information may persist after stock is depleted; knowledge is separate from paper custody. |
| Garage/vehicle repair | Mechanical components, lubricant, limited fuel, batteries and compatible tools | Finite service/repair stock; vehicle parts are not universally compatible. |
| Agricultural shed/tool store | Seed batches, compost, feed and agricultural tools | Stock tied to the farm/producer; seasonal and ownership constraints apply. |
| Small roadside service stop | Limited fuel, water, basic food, batteries and vehicle maintenance items | Optional finite stock; no guaranteed fuel, safe route or functioning service. |
| Optional small watch post | Portable light, batteries, local communication device, limited protective gear and records | Optional and limited; no weapon cache, military supplies or mandatory quest item guaranteed. |
| Large industrial shell | Scrap, limited mechanical/electrical components and salvageable materials | Exterior/limited access; no full factory inventory or guaranteed rare components. |

**Distribution constraints:**
- The table uses only the 18 archetypes; no hospital wing, laboratory, military compound, transport depot or additional district is introduced.
- Building type establishes plausible categories, not actual item presence. The instance's history, occupancy, access, prior looting, damage and recorded custody determine actual stock.
- High-value items require a plausible source and custody/provenance. A building's category cannot create an item without a stock/placement record.
- Special infection medicine uses the Survival system's deterministic primary/fallback access entitlement. Eligible stock points are a controlled medical stockroom at the small medical center, a local pharmacy, a protected medical reserve in the shared community hall, or a traceable medical manifest in the warehouse. An emergency cache is a container/stock point within one of those existing anchors or an explicitly authored outdoor route/space; it is not a new building archetype. The fallback is a reservation, not a second placed dose. The selected source and fallback must remain discoverable and reachable across each valid scenario/seed, and must not share the same permanent-access failure dependency.
- Food/water access must remain fair across valid scenarios and seeds. The starting home uses its authored opening balance; later access can come from scavenging, trade, gathering, production or community support. No single building is the only route.
- S01 may reduce early contact and community access; S02 is balanced; S03 may restrict routes/stock through threat and damage. None may reduce every viable food/water route or the guaranteed special-medicine access path to zero.
- Loot randomization is deterministic within authored category eligibility and seed constraints. Do not author per-container percentages here; exact distribution tuning belongs to balancing data after the functional matrix is stable.

### 7.1.2 Food/water supply units and physical-item conversion — PROPOSED

Community consumption uses abstract daily supply units; these are ledger values, not new inventory items:

FDSU is a coarse community nutrition-planning equivalent for an average adult-day, not a direct conversion of player Hunger points, item weight or package count. The coefficients below are Proposed planning weights for a mixed diet; their nutritional adequacy and balance still require review. Do not infer community FDSU from the player's compressed Hunger meter. WDSU is a separate physical safe-water planning allowance (2.0 L per adult-day) and is likewise not derived from the player's Thirst meter.
- **FDSU** = one adult-day of adequate food supply for community planning.
- **WDSU** = one adult-day of safe-water supply for community planning.
- Baseline community demand remains 1 FDSU + 1 WDSU per adult per in-game day, matching the GDD's proposed abstraction.
- Personal Hunger/Thirst meters and their item restoration values remain separately authoritative. One FDSU/WDSU is not a fixed number of player-meter points or hours.

Conversion from physical stock into community supply equivalents:
| Physical item | Community supply equivalent |
|---|---:|
| item.food.basic.ration | 1 FDSU per package |
| item.food.preserved | 0.5 FDSU per 0.5 kg package |
| item.food.prepared.meal | 0.5 FDSU per 0.5 kg package |
| item.food.fresh.produce | 0.5 FDSU per 0.5 kg batch |
| item.food.raw.ingredient | 0.5 potential FDSU per 0.5 kg batch; counts as usable supply only when a valid preparation station/capability, safe water and fuel are available |
| item.animal.product.egg | 0.5 FDSU per six-egg carton |
| item.animal.product.milk | 0.5 FDSU per 1 L container |
| item.water.safe.drink | 0.25 WDSU per 0.5 L bottle |
| item.water.treated | 0.25 WDSU per 0.5 L bottle |
| item.water.untreated | 0 WDSU until valid treatment confirms it safe |

**Usable-stock rule:** FDSU counts only accessible, unreserved food that remains safe to consume. Perishable items in Fresh or Use Soon state retain their listed FDSU value; Spoiled/Unsafe batches contribute zero. Shelf-stable ration/preserved food counts only while intact and usable. Raw ingredients remain potential FDSU until valid preparation inputs, station/capability and destination are available. WDSU counts only accessible, unreserved human-safe water; untreated or animal-care-only water contributes zero until the water authority validates it. A reserved or in-transit quantity cannot also remain available in the source site's FDSU/WDSU projection.

**Planning interpretation:** 1 WDSU represents 2.0 L of safe drinking-water equivalent per supported adult-day; therefore four 0.5 L bottles provide 1 WDSU. This is a Proposed community-planning baseline, not a player Thirst-meter conversion and not a claim that all cooking, hygiene, cleaning or agricultural water demand is included. Those uses remain governed by their owning production/activity rules and must not be silently charged again to the daily drinking-water ledger. Physical bottles remain the sole stock; WDSU is only the derived planning equivalent.

Processing is supply-neutral: meal preparation and preservation must preserve total FDSU; water treatment preserves physical volume and converts untreated water into safe WDSU only after validation. No recipe creates net food or water supply.

The economy may aggregate these equivalents for settlement forecasting, but the underlying physical stock remains in one authoritative site/settlement inventory. Conversion is applied once on transfer/reservation; it must not duplicate the physical item or its supply value.

**Production-water physical accounting — PROPOSED:**
- Bulk water used by irrigation and animal care is accounted in physical litres in the Economy/Infrastructure site-water ledger, with source, quality, location, reservation and actual draw. It is not converted into WDSU merely because it is water.
- Safe/treated 0.5 L bottles continue to contribute 0.25 WDSU each only when available for human drinking. Untreated or animal-suitable water contributes no human-safe WDSU until validated by the water authority.
- Agriculture/Husbandry reservations reduce accessible physical litres at reservation time and are consumed/released once. If a water source is also represented in an aggregate WDSU projection, reserved litres must be excluded from the drinking-available projection once; no second physical stock or debit is created.
- Rainfall is an Environment input to Agriculture's crop-demand offset, not a stock deposit. Collected rainwater enters Economy stock only through an explicit capture/storage transaction; the same rainfall volume cannot be counted both as an irrigation offset and as captured stock.

### 7.1.3 Bounded building stock quantities — PROPOSED

The following ranges are starting content bands for one building instance. They are not guaranteed drops. A zero lower bound means the category may be absent. Food/water quantities use FDSU/WDSU; other quantities use the standard carried unit in ITEM_RESOURCE_CONTENT_CATALOG.md Section 6.12; fuel is litres.

| Building archetype | Food / water | Other plausible stock | Guardrail |
|---|---|---|---|
| Starting home | Exactly 2 FDSU + 2 WDSU, materialized as 2 `item.food.basic.ration` packages and 8 `item.water.safe.drink` bottles (0.5 L each) | 0–1 `item.tool.hand.general`; 0–1 `item.medical.dressing` | Same fixed food/water composition in S01/S02/S03; optional extras resolve deterministically once and are not rerolled on reload. |
| Shared community hall/shelter | 2–4 FDSU + 2–4 WDSU per assigned adult | 1–3 general tool sets; 1–3 dressings; 0–2 general medicine doses per site; one special infection medicine dose only if selected as the entitlement source | Community-owned protected reserve; assigned population determines total, not arbitrary container loot. Special medicine is controlled stock, not general loot. |
| Small medical center | 0–2 FDSU + 1–3 WDSU | 3–6 dressings; 2–4 general medicine doses; 1 reusable medical kit | Controlled finite stock. Special infection medicine only if this is the selected entitlement source. |
| General grocery | 8–20 FDSU + 4–12 WDSU | 0–4 FDSU of fresh produce included in the food total, subject to batch state | Food/water retail is finite; no automatic restock. |
| Main workshop | 0–1 FDSU + 0–1 WDSU | 1–3 general tool sets; 2–5 each across wood/metal/mechanical components; 1–3 lubricant units; 0–5 L fuel | Stock follows workshop use and recorded deliveries. |
| Warehouse/cargo storage | 0–20 FDSU + 0–20 WDSU, only if manifest supports it | One primary manifest category 6–20 standard units; optional secondary category 0–8; a controlled medical manifest may contain one special infection medicine dose only if selected as the entitlement source | One or two coherent cargo categories, not a random warehouse of every rare item; special medicine is not a generic warehouse drop. |
| Small municipal utility facility | 0–1 FDSU + 0–2 WDSU | 2–5 electrical packs; 2–4 batteries; 1–3 mechanical packs; 0–8 L fuel | Tied to the actual utility node and its recorded service stock. |
| Small farmstead/garden | 0–8 FDSU on-site stock from actual crop and animal output; 0–2 WDSU only where a safe source exists | 1–3 seed batches; 1–4 compost sacks; 1–4 feed sacks | No harvest or animal output without valid season, plot/group, labor, water/feed and storage; combined crop/animal stock on site is capped at 8 FDSU. |
| Detached/row houses | 1–3 FDSU + 1–2 WDSU | 0–1 household tool set; 0–1 dressing; 0–2 clothing items | Small finite household stock; occupancy/history can reduce it to zero. |
| Small apartment block | 3–8 FDSU + 2–6 WDSU aggregate | 0–2 general tool sets; 0–2 dressings; 0–3 physical records | Aggregate household/shared storage; do not generate stock per floor or every apartment automatically. |
| Local pharmacy | 0–1 FDSU + 0–1 WDSU | 2–5 general medicine doses; 1–4 dressings; 0–1 medical kit | Special medicine only if selected as the one entitlement source. |
| Hardware/general-goods shop | 0–1 FDSU + 0–1 WDSU | 1–3 each of supported tool sets; 1–4 fastener packs; 1–3 metal/wood component packs; 0–2 batteries | Retail stock follows a coherent store inventory. |
| Small civic/service office | 0–1 FDSU + 0–1 WDSU | 1–3 physical records; 0–2 keys/access credentials; 0–1 battery | Knowledge already learned is not duplicated as physical loot. |
| Garage/vehicle repair | 0–1 FDSU + 0–1 WDSU | 1–4 mechanical packs; 1–2 electrical packs; 1–3 lubricant units; 0–2 batteries; 0–10 L fuel | Fuel/parts are finite; no guaranteed working vehicle or universal part compatibility. |
| Agricultural shed/tool store | 0–1 FDSU + 0–1 WDSU | 1–3 seed batches; 1–3 compost sacks; 1–4 feed sacks; 0–2 agricultural tool sets | Stock tied to the associated producer/plot; no independent renewable output. |
| Small roadside service stop | 1–4 FDSU + 1–3 WDSU | 0–8 L fuel; 0–2 batteries; 0–1 lubricant unit | Optional and finite; may be empty, closed or inaccessible. |
| Optional small watch post | 0–1 FDSU + 0–1 WDSU | 0–1 portable light; 0–2 batteries; 0–1 local communication device; 0–1 protective gear item | No weapon/ammunition cache and no mandatory quest item. |
| Large industrial shell | 0–1 FDSU + 0–1 WDSU | 2–8 scrap bundles; 0–2 metal component packs; 0–2 each mechanical/electrical packs | Limited salvage only; no full factory stock or guaranteed rare component. |

**Stock band interpretation and variation:**
- The table's ranges are the authored bounds for one instance. Scenario, history, occupancy, damage, access and prior looting choose a value within the range.
- Deterministic world-seed selection is used. Reloading, leaving/re-entering, waiting or repeating a search never rerolls stock.
- A building's resource category does not imply that every listed item is present. Stock must have an authored placement/manifest or a valid production/delivery event.
- Do not multiply all stock by one global difficulty percentage. Scenario differences are authored as access, damage, route and scarcity changes at specific sites.
- The starting home balance is exactly 2 FDSU and 2 WDSU for all valid scenarios; it is the one protected opening balance, not a recurring refill.
- The 18-building table is a bounded full-game starting balance, not a guarantee that every building archetype appears multiple times.

### 7.1.4 Scenario fairness and essential-resource guarantees — PROPOSED

- **S01 Quiet Neighborhood:** the starting home balance is available. Early community contact may be limited; at least one additional reachable food path and one additional reachable safe-water path must exist through scavenging, gathering, trade or community access.
- **S02 Signs of Life:** balanced access to the existing community/retail/production routes; no extra free stock is created solely because the scenario is more social.
- **S03 Local Siege:** selected sites/routes may be blocked, damaged or contested. At least two distinct viable acquisition paths for food and two for safe water remain reachable over the scenario's intended progression; the starting home balance remains unchanged.
- Across all valid scenarios/seeds, at least one discoverable special-infection-medicine entitlement path and its non-duplicating fallback reservation remain valid.
- No single building is the sole source of all food, all safe water, all general medicine, or an essential crafting input. Some individual recipes may require a specific component, but the component must have more than one plausible acquisition/production route.
- These guarantees protect opportunity, not safety or convenience: a route may require time, negotiation, stealth, combat risk, trade or production work.
- A valid seed must not place every viable essential-resource source behind the same permanently inaccessible route or event state.

**Seed-level path validation:** A food/water path counts only when its source is present, its accessible and unreserved usable supply is at least 1 FDSU for food or 1 WDSU for human-safe water, the route and access state permit acquisition, and any required actor/service is actually available. A production path counts only if its first usable output can be committed before the available protected reserve is exhausted; a crop cycle that takes 50–90 days does not count as an immediate opening path. Untreated water counts only when a valid treatment path and required inputs are also reachable. At least one non-home food path and one non-home safe-water path must be reachable from the starting home within two in-game days in every scenario; S03 must additionally preserve a second distinct viable path for each over the intended progression. Two paths count as distinct only when they use different source locations and do not depend on the same single blocked route or unavailable actor/service. If a seed fails these checks, reject/regenerate it before play; do not spawn supplies, teleport stock, or silently reopen a blocked site to satisfy the quota.

### 7.1.5 Deterministic building stock and loot resolution — PROPOSED

The 18-archetype distribution matrix in §7.1.3 is the authoritative stock table. Do not create a second per-container loot catalogue.

The starting-home conversion is fixed rather than selected from alternative food/water categories: 2 ration packages = 2 FDSU; 8 safe-water bottles × 0.25 WDSU = 2 WDSU. This preserves the same physical opening stock across all three scenarios. It is a Proposed authored opening loadout, not a new MVP requirement.

1. At world generation, resolve each building instance once from its archetype row, scenario state, occupancy/history, damage/access state and prior-looting state.
2. Use a stable, domain-separated key containing `world_seed`, `scenario_id`, `building_instance_id` and `stock_category`. The same inputs must always produce the same stock result.
3. For integer ranges, select a deterministic integer within the scenario-adjusted bounds. For FDSU/WDSU or other half-unit ranges, resolve integer half-units first and divide by two; do not use floating-point random drift.
4. Resolve the selected stock categories through the shared Item Catalog IDs and FDSU/WDSU conversions. The building-level stock ledger is authoritative; containers only expose portions of that ledger and cannot create duplicate stock.
5. Commit the result to persistent world state before play. Reloading, reopening a container or changing search order must not reroll stock. Depletion reduces the same ledger.
6. No generic respawn is permitted. Replenishment occurs only through an explicitly authored event or a renewable production system such as Agriculture/Animal Husbandry.
7. Special infection medicine is excluded from generic loot resolution and uses the single primary/fallback entitlement defined in Survival §9.6; Economy §§7.1.3–7.1.4 define eligible stock points and seed-level path validation.
8. Run the §7.1.4 essential-resource path validation after stock resolution. If the seed fails the scenario minimums, reject/regenerate it before play; never patch the result by spawning or teleporting items.

The stable-hash algorithm itself is an implementation detail; the deterministic inputs, bounds, persistence and no-duplication behavior above are design requirements. This is a seeded stock resolver, not arbitrary per-container random drops.

### 7.1.6 Bulk site-water sources, quality and production reservation priority — PROPOSED

Bulk water for irrigation and animal care is a physical site-water ledger measured in litres, not an item family or WDSU alias. A source record must identify its world/site owner, stable source key, location, usable capacity/volume, quality/suitability, access state, replenishment rule and reservation/draw history. Economy/Storage owns physical litres, reservations and transfers; Environment owns rainfall inputs; the water-safety authority validates potable treatment; Agriculture/Husbandry request and consume production water.

Supported source classes are intentionally limited:
- **Stored site water:** finite bulk volume held in an existing tank/container/site stock record. The water-storage construction module adds capacity only; it does not create water.
- **Existing utility/residual supply:** available only when an authored utility source is present, operational and has a defined finite or bounded replenishment rule. No infinite tap or automatic post-collapse service is assumed.
- **Authored natural source:** surface or groundwater may be used only where the fictional world layout explicitly contains and validates that source. No river, canal, lake or well is guaranteed by the city template.
- **Delivered water:** arrives through a committed shipment/transfer; origin stock is debited and destination stock credited once.
- **Captured rainfall:** enters stock only through a valid authored capture/storage mechanism. Ordinary rainfall used as Agriculture's crop-demand offset is not a stock deposit and cannot be counted twice.

Water quality is a suitability property of the same physical litre, not a second stock. At minimum distinguish potable-safe, animal-care/crop-suitable where explicitly validated, untreated/unknown and unsafe/contaminated. Untreated water contributes 0 WDSU until a valid treatment result is committed. Water suitable for irrigation or animal care is not automatically human-potable.

**Protected-reserve rule:** irrigation and animal-care reservations must use dedicated production-water stock or accessible water above the community's 2-day protected human drinking reserve, after current commitments and reservations. They must not silently draw from the protected WDSU reserve. A post-reservation fall below the 3-day operating target triggers the existing constrained-supply warning; a reservation that would breach the 2-day protected reserve is rejected unless a separately recorded emergency authorization applies. If production water is unavailable, crop growth/care is constrained or paused; no water is created or borrowed invisibly.

Source identity, quality and stock remain one owner-scoped record. Do not create a parallel water-source item ID, a second WDSU ledger or a second physical volume.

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

### 8.4.1 Resource source classes mapped to the active roster — PROPOSED

| Source class | Current roster examples | Replenishment rule |
|---|---|---|
| Finite authored/site stock | Packaged/preserved food, safe/untreated water in containers, medical supplies, special infection medicine, weapons/ammunition, batteries, tools, clothing, fuel, mechanical/electrical components | Depletes through pickup/consumption/transfer. No automatic respawn. New stock requires recorded delivery, authored placement, production or recovery. |
| Conditional renewable production | Potatoes, beans, cabbage, tomatoes; poultry eggs; goat milk | Requires viable plot/group, season/climate, water/feed, labor, care, time and storage. Output is bounded and can fail or pause. |
| Processed/produced stock | Prepared meals, preserved food, treated water, compost, repaired components | Requires declared inputs, capability/station and work order; outputs commit once. Processing does not create net resources without inputs. |
| Recovered/recycled stock | Scrap/materials from dismantling, salvage and repair recovery | Requires an actual source object and valid recovery process; recovery yield is bounded and source state persists. |
| Service capacity (not inventory) | Medical care, repair labor, transport, watch/security, treatment slots | Exists only while qualified staff, time, equipment and operating conditions are available. It cannot be looted or stacked as an item. |
| Knowledge/access (not inventory) | Route knowledge, hazard reports, trusted introduction, access permission | Changes only through observation, communication, authority or a recorded agreement. A physical paper/key may be an item; the learned fact/permission is not. |

**Finite versus renewable guardrails:**
- The presence of a farmstead does not guarantee active crops, harvest or animal output.
- Crop and animal outputs stop or decline when water, feed, labor, shelter, care or seasonal conditions fail.
- Water sources are renewable only when the environment/water system explicitly supports a replenishment process; a container of water is finite.
- Food preservation changes storage life/handling, not the amount of food created.
- Dismantling converts an existing object into bounded recoverable materials; it does not create unlimited raw materials.
- Special infection medicine remains a rare finite item with the Survival system's one logical guaranteed-access entitlement per valid world seed; this entitlement must never duplicate a dose.

### 8.4.2 Closed-loop and non-infinite resource invariants — PROPOSED

The following invariants govern the combined economy, survival, crafting, agriculture and community loops:

1. **Finite scavenging:** picking up or consuming site stock reduces that source's accessible quantity exactly once. Leaving, re-entering, waiting, reloading or repeating a search never restores it.
2. **One physical stock, one supply value:** FDSU/WDSU are derived planning equivalents of physical food/water stock. They are not additional inventory. A physical transfer or reservation changes custody once; aggregate settlement ledgers cannot duplicate site stock.
3. **Daily consumption:** each supported adult consumes 1 FDSU + 1 WDSU per in-game day. A travelling member is charged to exactly one supplying community. Absent/departed/unsupported people are not silently charged to a settlement.

3a. **Support-responsibility handoff:** a travelling or hosted person's daily demand belongs to exactly one supplying community at any instant. A handoff is an atomic ledger transfer with a stable transaction/event ID: validate receiving capacity and coverage, commit the new supplier, then close the former responsibility in the same logical transaction. A failed or interrupted handoff preserves the previous supplier; no interval may charge both or neither. Physical stock is not transferred merely because responsibility changes.
3b. **Guest and player-community accounting:** the recorded host community is the guest's single support-responsibility owner while hosting; the guest counts as one supported adult-equivalent against that host's demand and occupies one existing bed/guest slot. A player-created community receives no virtual reserve or inherited stock: its demand is calculated only from accepted members under its support responsibility, and its reserves consist only of physical stock transferred/produced through valid Economy transactions. A person or stock lot cannot remain in the source ledger after committed transfer.
4. **Food processing is supply-neutral:** one raw-ingredient batch (0.5 FDSU) becomes one prepared-meal package (0.5 FDSU); two fresh-produce batches (1 FDSU total) become two preserved packages (1 FDSU total). Fuel/time are additional costs. No recipe creates net FDSU.
5. **Water treatment is volume-neutral:** four 0.5 L untreated bottles (2.0 L total) become four 0.5 L treated bottles (2.0 L total) after valid treatment. Crafting §4.2 additionally reserves 0.25 L fuel and takes 20 in-game minutes. Safe WDSU is credited only after treatment validates; no water volume is created.
6. **Crop production is input/time/capacity bound:** one seed batch is consumed per plot cycle; yields stay within the crop table; no seed return or unbounded fertility multiplier. Harvest needs valid storage capacity.
7. **Animal production is input/care bound:** feed is consumed at the group rate; clean-water access, shelter and care are required; output is limited to the seven-day table; no breeding or hidden replacement.
8. **Trade is transfer, not creation:** a completed trade subtracts stock from the seller and adds the same compatible quantity to the buyer/custody destination. In-transit stock is unavailable to both parties. No universal currency or instant arbitrage is introduced.
9. **Crafting consumes declared inputs:** inputs are reserved and consumed once; outputs are only those listed in the recipe table. Repair changes condition; it does not create replacement items. Cancellation follows the consumed/unconsumed transaction rules.
10. **Fuel remains finite:** vehicle fuel is consumed by distance and bounded modifiers; fuel stock is never regenerated by waiting or loading. Empty vehicles remain disabled until valid refueling/recovery.
11. **Community growth is capacity bound:** recruitment requires a bed slot and at least two days of projected food and safe-water coverage after admission. Population does not increase automatically with time.
12. **Essential-resource fairness:** every valid scenario/seed preserves the authored food/water acquisition routes and the single special-infection-medicine entitlement/fallback. This guarantees opportunity, not effortless access.

No balancing adjustment may violate these invariants to make a scenario easier. Adjust authored quantities, access, risk, labor, time or capacity within their bounded profiles instead.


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

Perishability uses coarse batch states and two storage classes; no individual expiry countdowns.

| Food family | Ordinary storage: Fresh | Ordinary storage: Use Soon | Spoiled/Unsafe |
|---|---:|---:|---|
| Fresh produce, raw ingredients, eggs and milk | 72 in-game hours | Following 48 hours | At 120 cumulative hours |
| Prepared meals | 24 in-game hours | Following 24 hours | At 48 cumulative hours |
| Basic ration and preserved food | Shelf-stable | Not used | No routine spoilage |

- Powered cold storage advances perishable-food state time at half the ordinary rate (effectively doubles the durations above) while power is valid. Ordinary storage includes carried inventory and non-cooled containers/sites.
- Losing power does not reset freshness or cause an instant spoilage jump; accumulated state time is preserved and advances at the ordinary rate until valid cold storage returns.
- Transfer between storage locations preserves accumulated state time. It never resets freshness.
- Fresh and Use Soon items retain their declared Hunger restoration. Spoiled/Unsafe items cannot be consumed as ordinary safe food. No generic food-poisoning system is added.
- Economy/Storage owns one persistent freshness record and elapsed-exposure accumulator per food batch, regardless of whether the batch is in site storage, player-carried inventory or tracked in transit. This is a batch-state accumulator advanced from the single authoritative SimulationClock; it is not a separate clock or independent time source.
- Inventory owns the physical quantity and custody of player-carried food and stores only a reference to the batch's Economy-owned freshness record. It must not create, reset, independently advance or duplicate freshness state. Economy/Storage owns the freshness state transition and storage-rate calculation; Inventory remains responsible for carried custody and non-food item durability/condition.
- Freshness state time starts at the batch's authoritative creation/production commit: harvest commit for fresh produce, animal-output commit for eggs/milk, acquisition/placement for raw ingredients, and recipe completion for prepared meals. Transfer between sites, into player custody or into transit preserves accumulated exposure and never restarts the accumulator. Unharvested crop remains plot state and is not counted as stored FDSU until a valid harvest transaction commits.

### 9.3 Transport

A transfer requires:
- source stock and authority to release it;
- destination and receiver;
- carrier/transport capacity;
- route and travel estimate;
- custody state;
- risk and interruption handling;
- delivery verification.

Goods are not available at the destination until delivery is completed. Goods in transit are not available at the source. Partial delivery must reconcile delivered, remaining, damaged, lost, and returned quantities. Each delivered portion uses a stable idempotent transaction for its exact quantity; remaining cargo stays in transit until delivered, returned or causally recorded lost. Cancellation after source release cannot erase cargo. The shipment lifecycle and manifest references are owned by Logistics; Economy/Storage remains the sole writer for site-stock reservation, debit and destination credit. See WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md §12.1.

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

**Shipment-state ownership boundary — PROPOSED:** the trade agreement owns commercial terms, parties, reserved obligations and settlement/dispute state. Logistics owns each physical shipment's manifest references, route/journey progress, custody transitions and delivery outcomes. Agreement UI may display In Transit, Partially Delivered or Completed as a projection of linked Logistics shipment outcomes, but it must not maintain a second authoritative movement/delivery state machine. A quote or accepted agreement does not itself move stock; source release, in-transit custody and destination credit are committed through the shared transaction contract. A multi-shipment agreement aggregates its linked shipment outcomes without copying cargo quantities.

### 10.6 Credit and obligations

Deferred exchange creates an obligation, not free stock. Record debtor, creditor, scope, due condition, evidence, permitted transfer, dispute state, and settlement. Avoid complex interest/debt instruments unless later approved. A promise to deliver is not equivalent to goods already delivered.


### 10.7 Trade execution, obligation and settlement transaction boundary — PROPOSED

The following execution gates make the existing quote, agreement, stock-transfer and credit rules auditable; they do not introduce a currency or change barter/value rules.

1. **Quote and acceptance:** a quote is a versioned offer with validity and stated assumptions. Acceptance creates or updates the agreement's commercial record only; it does not reserve, debit, transfer or credit physical stock, nor does it settle a deferred obligation. A stale quote must be revalidated or renegotiated before reservation.
2. **Reservation:** each source owner validates authority, available quantity, quality/condition, permitted reserve and destination terms, then creates a reservation against the agreement and exact shipment/manifest references. An agreement-level commitment is a reference/limit, not a second stock ledger. Repeated reservation requests with the same transaction identity cannot reserve twice.
3. **Dispatch:** source release and transition into in-transit custody commit through the shared stock transaction contract. A dispatch record references the agreement, shipment and manifest lines; it does not independently debit or duplicate cargo quantities. Before dispatch, cancellation releases only still-pending reservations. After dispatch, cancellation requires a return, reroute, loss or other explicit custody-resolution transaction.
4. **Partial delivery:** destination credit is limited to the quantity actually accepted under the manifest line and delivery evidence. Undelivered remainder stays in transit, is returned, or is recorded as loss/dispute through an explicit outcome. Agreement-level delivered totals are projections of committed shipment-line outcomes, never a second quantity ledger.
5. **Credit and settlement:** a deferred obligation is created only under the accepted agreement's explicit credit terms and stable obligation ID; it records debtor, creditor, scope, due condition and evidence. Delivery may satisfy only the corresponding fulfilled portion. Settlement records the actual obligation amount/portion discharged and references the delivery or other authorized performance evidence. A promise, reservation or dispatch alone is not fulfillment unless the agreement explicitly defines a separately authorized advance. Repeated settlement/replay cannot discharge the same portion twice.
6. **Correction and dispute:** committed history is not rewritten. Disputes, reversals, returns, shortages and compensations append linked events with their own stable IDs and references to the original agreement, shipment, manifest line and transaction. Save/restore recovers either the pending transaction under its original identity or its committed result.

The agreement owns commercial terms and obligation/dispute state; Economy/Storage and Inventory own their respective stock quantities/custody; Logistics owns shipment/journey and delivery evidence; Faction/Community owns its policy and agreement authority. These are ownership clarifications only and do not authorize a save-schema change or MVP scope expansion.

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

### 11.2.1 Minimal local exchange evaluation — PROPOSED

Use a qualitative local-utility evaluation, not a universal numeric price or spendable value score.

**Availability bands for essential consumables with a forecast demand:**
- **Critical:** projected coverage is below the 2-day protected reserve. The stock is not tradeable unless a separately authorized emergency transfer is recorded.
- **Scarce:** coverage is at least 2 but below the 3-day operating target. Trade requires explicit local authority and must not breach the protected reserve.
- **Limited:** coverage is 3 to less than 5 days. Ordinary tradeable surplus is restricted to stock above commitments and the 4-day tradeability threshold; the 3-day operating target remains a warning/coverage target, not the trade-release threshold.
- **Common:** coverage is at least 5 days. Normal trade evaluation may proceed, subject to other obligations.

For non-consumable capability items, Critical means no usable alternative exists for an active essential service/work order; Scarce means one usable alternative remains; Limited means two or three; Common means four or more accessible usable alternatives and no outstanding demand. These are availability classes, not prices.

**Offer assessment:**
1. Apply hard constraints first: valid authority, unreserved stock, acceptable condition, compatible use, viable route/custody and no breach of the 2-day protected reserve.
2. Assess each party's local need and availability class for the offered/requested goods or service.
3. **Fair** means both parties receive a current need or a credible accepted obligation, with no protected-reserve breach.
4. **Favorable** means one party exchanges surplus for a higher-priority need or a service it cannot otherwise provide.
5. **Unfavorable** means a party gives scarce/critical stock for a lower-priority item or an unbacked promise. It may be accepted only with an explicit emergency, political or relationship rationale recorded in the agreement.
6. Trust and prior fulfillment affect credit eligibility and delivery confidence; route risk affects delivery terms. Neither creates stock or silently changes the physical quantity.

Negotiation is limited to one initial offer and at most one counteroffer before accept, reject, defer or cancel. Do not require repeated haggling. The player sees qualitative bands and exact committed quantities/condition, never a universal monetary price.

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

### 12.5 Community allocation, reserve and rationing transaction boundary — PROPOSED

Community/Faction owns the policy decision: priority, eligibility, protected-reserve purpose, allocation limit, authority, reason and review condition. Economy/Storage owns the physical stock, authoritative reservation, release/consumption, custody and resulting ledger. A policy allocation is not a second stock quantity and does not itself consume or transfer goods.

1. **Evaluate:** calculate food and safe-water coverage from Economy/Storage's accessible stock projection, excluding valid reservations, inaccessible/damaged quantities and stock outside the community's custody/control. Use the existing FDSU/WDSU planning rules; do not convert bulk production water into safe WDSU without the existing quality validation.
2. **Authorize:** validate the decision-maker's scoped authority and the current policy/version. Any emergency override of a protected reserve records its reason, beneficiary/purpose, quantity/limit, authorizer and review/expiry condition. Priority changes cannot silently rewrite the reserve thresholds or create stock.
3. **Reserve:** submit a uniquely identified allocation request to Economy/Storage. The owner validates physical quantity, custody, quality, competing reservations, protected-reserve eligibility and destination/service capacity, then creates one reservation. The community stores the allocation/reservation reference and policy rationale, not a duplicate quantity or mutable reserved-stock ledger.
4. **Fulfil or release:** actual issue/consumption or transfer commits through the Economy/Storage transaction contract (and Inventory destination owner where applicable). A reservation alone does not count as consumption, delivery or fulfilled need. Unused/expired/cancelled allocation releases only its own unconsumed reservation. Reassignment requires release/revalidation or an explicit atomic owner transaction; two policies cannot spend the same reservation.
5. **Rationing:** rationing changes the authorized allocation policy/limits and records affected group, amount/basis, duration, reason and review point. It cannot directly edit item nutrition, Survival needs, population demand, or physical stock. Resulting consumption and survival effects are committed by their respective owners exactly once.
6. **Replay and restore:** allocation, override, issue, consumption and release events have stable identities. Duplicate policy evaluation or regional scheduling cannot create a second reservation or consumption. Restore reconciles each community reference to the one Economy/Storage reservation/transaction and resolves pending operations before new allocation.

The existing two-day protected reserve, three-day operating target, tradeability only above four days, and Critical/Strained/Stable bands in the Community design remain unchanged. They are policy/coverage thresholds, not extra physical stock. No reserve can be counted simultaneously as community protection, site stock surplus and a separate regional aggregate.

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

- **Inventory** owns player-carried physical item instances: carried quantity, custody, weight and live instance condition.
- **Economy/Storage** owns site/settlement stock, stock reservations, site custody, transfer/delivery records and aggregate supply projections. It does not maintain a second copy of a player-carried item quantity or condition.
- A physical item/stack has exactly one authoritative custody location at a time. A site-to-player or site-to-site transfer commits the source debit and destination credit as one atomic logical transaction; Economy/Storage retains the transaction/provenance record without duplicating the physical stock.
- **Production** owns work orders and output claims until output is committed once to the destination Inventory or Economy/Storage stock.
- **Faction/community simulation** owns policy, priorities, membership and support obligations; it may reserve/allocate stock only through Economy/Storage transactions.
- **Regional simulation** owns aggregate regional activity and transfer scheduling, not a second local stock ledger.
- **World/Time** systems own authoritative time and environmental state.

Other systems request validated transactions; they do not directly edit Inventory or Economy/Storage quantities.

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

### 17.6 Food-batch, carried-custody and cross-domain transaction ownership — PROPOSED

Economy/Storage is the sole writer of physical site/settlement stock quantities, storage custody, reservations, transfer/delivery ledger, food-freshness batch identity, elapsed exposure accumulator and spoilage scheduling. Inventory owns player-carried item/stack quantity, custody and non-food item condition; carried food references the Economy-owned freshness batch and does not run a second freshness clock. When food crosses the site/player custody boundary, the transaction changes custody and quantity atomically while preserving one batch identity and one exposure history.

Agriculture/Husbandry owns crop/animal process state and emits one production claim; Crafting/Production owns work-order progress and output claims until commit. The destination owner creates or updates the physical quantity exactly once: Economy/Storage for site stock, Inventory for player-carried custody. Logistics owns journey/shipment progress and custody-transition provenance, not a duplicate cargo quantity. Community/Faction owns policy and support obligation, not stock. Regional Simulation owns aggregate activity and scheduling, not a second local stock ledger.

Each transfer/consumption/spoilage/production event is uniquely identified and idempotent. A save/restore boundary must represent either a pending transaction with its original identity or the committed source/destination state, never both a debit and missing destination, or duplicate stock/freshness. This clarifies current design; it does not change approved food quantities, freshness rates or MVP scope.

### 17.7 Persistent stock, batch and transfer identity reconciliation — PROPOSED

- Physical site stock, player-carried stacks and in-transit cargo are mutually exclusive custody states for each tracked quantity. Aggregate community/resource projections are derived views, not additional stock records.
- Every tracked stock lot/batch has an owner-scoped stable identity and provenance. A transfer uses one stable transaction ID and explicit source, destination, quantity, reservation, custody transition and terminal state (delivered, returned, lost or cancelled). A retry returns the committed result; it cannot debit or credit twice.
- Perishable food has exactly one Economy/Storage-owned freshness batch record and one elapsed-exposure accumulator from its authoritative creation/output commit. The record remains stable across site storage, player custody and tracked transit. Inventory stores physical quantity/custody and a reference only; it does not own or advance freshness.
- Splitting or merging food quantities must preserve traceable batch provenance. A split creates child batch references whose total quantity equals source quantity and whose exposure basis is inherited; a merge is allowed only when compatible freshness/definition provenance can be preserved without loss. Otherwise retain separate batches. No operation may reset age or make quantity appear/disappear.
- Stock record schema, resource/item definition version, catalog/manifest revision, world-generation revision and game build are separate compatibility dimensions. Retired or unresolved required stock/batch references cannot be silently rebound by item name or category.
- FDSU/WDSU remain planning projections over physical food/water quantities, not additional inventory. Reservation and custody changes update the projection once and never create a second physical ledger.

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

## 22. Open design questions and validation register

The following recommendations now bound the design questions; they remain Proposed pending Product Owner review:

- **Exchange medium:** barter and negotiated service exchange are the default. No universal currency is assumed; see §22.1.
- **Price/value visibility:** show exact committed quantities, item condition/quality, delivery terms, obligations and known risks. Do not show a universal numeric market price. A negotiated equivalence is specific to that agreement and may be rejected or renegotiated.
- **Service exchange:** a service trade must resolve to a defined work order with a responsible capable person/team, scope, required inputs, time window, location, completion condition and failure/cancellation terms. A service is not an abstract item and cannot be delivered without actual capability and time.
- **Production release sequencing:** which already-designed production systems ship first is a production planning decision, not a missing economic rule. It must not be used to silently remove or expand full-game design scope.
- **Economic scale/update cadence:** use the already-defined fidelity tiers and event-driven updates; final cadence and budgets are profiling/validation outputs, not invented gameplay currencies or extra meters.

The following remain validation gates rather than unresolved design concepts:
- Validate Item Catalog §9.1.1 identity granularity/provenance against save, loot and trade integration.
- Complete Product Owner review and balance validation of the 50-item catalog and FDSU/WDSU conventions.
- Validate proposed batch freshness and powered cold-storage rules in §9.2; do not add storage classes without evidence.
- Validate deterministic stock resolution and essential-resource fairness across S01/S02/S03; do not add extra free stock.
- Validate the trade and service transaction paths, including reservation, partial delivery, breach, cancellation, replay and save/load integrity.

No answer in this register is approved Canon. Any material change to trade pillars or introduction of universal currency requires explicit Product Owner approval and a DECISIONS.md entry.

### 22.1 Director recommendation — barter and local accounting (PROPOSED)

Barter and negotiated service exchange are the default exchange model for the base game. Do not introduce a universal currency item or globally accepted money system.

Communities may maintain local records of debts, favors, work obligations, agreed reference values or reciprocal services. These records are accounting/relationship data, not physical inventory and not a new universal currency. They do not automatically transfer between communities or guarantee acceptance by another party.

Trade terms remain contextual and may depend on scarcity, trust, urgency, route access, quality, delivery risk and prior fulfillment. Any local accounting convention must resolve to an explicit accepted agreement before goods or services are reserved or transferred. No exchange value may create stock, erase an obligation, or bypass the economy's transaction and custody rules.

A universal currency, standardized city-wide exchange medium or player-facing money economy would materially change the product and therefore requires a separate Product Owner decision and a world rationale. This recommendation does not authorize such a system.

## 23. Change governance

- This is a proposed design reference, not a Canon approval.
- GDD decisions remain authoritative where this document offers additional detail.
- Any new currency, economy pillar, or material change to player-facing trade requires explicit product-owner approval and a DECISIONS.md entry.
- Any MVP scope change requires separate approval.
- Implementation requires technical architecture, persistence contracts, performance budgets, and test evidence.
- Proposed resource distributions must not establish unapproved city geography, faction identities, or historical facts.

---

---

**End of document.**
