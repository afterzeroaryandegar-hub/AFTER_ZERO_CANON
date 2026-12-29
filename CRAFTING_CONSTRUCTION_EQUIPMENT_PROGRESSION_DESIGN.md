# AFTER ZERO — Crafting, Construction & Equipment Progression Design

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Date: 2026-12-29
- Product authority: `GDD.md`, `DECISIONS.md`
- Scope authority: `MVP.md`
- Related references: `ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md`, `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md`, `WORLD_DISTRICT_BIBLE.md`, `CHARACTER_BIBLE.md`

> This document translates approved product principles into a proposed full-game system design. It does not approve a final recipe catalog, exact construction pieces, item statistics, upgrade costs, skill trees, technology tiers, or additional MVP features. Numerical examples are illustrative only.

---

## 1. Purpose and design pillars

Crafting, construction, repair, and equipment progression let the player convert scarce resources, knowledge, labor, and time into practical capability. These systems should reinforce survival, exploration, community resilience, and player agency without becoming a second full-time job.

Pillars:
1. **Practical utility:** every recipe or construction option solves a recognizable problem or creates a meaningful capability.
2. **Readable requirements:** players understand required inputs, tools, location, labor, time, and likely outcome before committing.
3. **Controlled complexity:** moderate depth; avoid hundreds of near-identical recipes, opaque production chains, and specialist workshop micromanagement.
4. **World consistency:** outputs require real inputs and valid processes; no free resource creation.
5. **Meaningful trade-offs:** time, materials, noise, exposure, durability, portability, and risk matter.
6. **Shared capability:** player and communities use coherent rules, adjusted for scale and autonomy.
7. **Persistent consequences:** construction, damage, consumed inputs, work orders, and equipment condition survive save/load.
8. **Performance discipline:** no unnecessary per-frame simulation or expensive physical construction logic.

## 2. Authority and scope

### 2.1 Approved product decisions carried forward

The GDD approves:
- medium-depth, practical crafting and construction;
- making essential tools, equipment, and useful items;
- practical repair and improvement;
- safehouse upgrades and facilities that support production or resource supply;
- clear recipes and understandable chains;
- avoiding hundreds of repetitive recipes and complex specialist workshop management;
- repair, cleanup, rebuilding, and adaptive reuse of suitable existing buildings;
- a mix of existing spaces and addable construction pieces, rather than fixed rooms only or unrestricted freeform building;
- physical feasibility, cost, safety, and site limitations;
- combined structural and human defense;
- main safehouse plus useful secondary bases;
- delegation of construction, repair, gathering, and related work to survivors;
- weight-based inventory rather than a complex grid.

### 2.2 Not approved by this document

The following remain proposed until separately reviewed:
- final recipe and item catalog;
- named workbench/station list;
- exact construction modules and snap rules;
- numerical costs, timings, durability, and performance effects;
- player skill progression structure;
- equipment rarity tiers or technology eras;
- automated factory chains;
- blueprint unlock economy;
- any currency or specialist crafting profession;
- specific upgrade branches or mandatory progression gates.

## 3. System boundaries and ownership

The systems are connected but must not own each other's authoritative state.

| System | Owns |
|---|---|
| Inventory/Economy | Physical items, quantities, condition, reservations, transfers, consumption |
| Crafting | Recipe validation, work orders, input reservations, process state, output request |
| Construction | Site suitability, structure/module state, placement, build/repair jobs |
| Equipment | Equip slots, compatibility, condition, functional modifiers |
| Character | Skills/capabilities, health, injury, availability, location |
| Community/Faction | Work priorities, labor assignment, policies, permissions |
| World/Environment | Site geometry, weather, hazards, local damage context |
| Time | Authoritative simulation time and scheduled completion |
| Persistence | Durable state, versioning, transaction recovery |

Crafting and construction request validated inventory transactions; they must not directly edit stock quantities. Character and community systems provide labor availability but do not fabricate skill, time, or materials. Presentation systems never become authoritative owners.

## 4. Crafting taxonomy

Organize recipes by player-facing purpose, not by an unnecessarily granular industrial taxonomy.

Proposed families:
- survival essentials: basic water handling, food preparation, simple utility items;
- tools and field equipment: practical tools, carrying aids, repair implements;
- protective equipment: clothing improvements and protective components;
- weapon maintenance and limited assembly: repairs, compatible components, basic modifications;
- medical support: simple non-specialist supplies where medically and narratively appropriate;
- shelter and infrastructure: barriers, doors, storage, lighting, utilities;
- workshop and production support: benches, fixtures, processing aids;
- community support: shared equipment and essential facility components.

This is a taxonomy, not a commitment to implement every family in the first release.

## 5. Recipe data contract

Every recipe should use a stable identifier and explicit, testable inputs.

Recommended fields:
- `recipe_id` — stable unique identifier;
- display name and localization key;
- category and tags;
- output item/module and quantity;
- input resources, quantities, and accepted substitutes;
- required tool tags and minimum tool condition;
- required station or valid work location;
- required skill/capability band, if applicable;
- base work duration;
- labor count or labor effort;
- environmental/site requirements;
- quality/condition outcome rules;
- interruption and cancellation policy;
- unlock/knowledge condition, if any;
- noise, heat, exposure, or other risk tags;
- version and compatibility metadata.

Do not require a station for trivial hand-crafted actions unless it improves clarity or balance. Do not require a skill gate where tool and material constraints already create sufficient choice.

### 5.1 Recipe validation

Before starting, validate:
1. recipe exists and is enabled in the current content version;
2. output is valid and has destination capacity;
3. all inputs are available and not reserved elsewhere;
4. substitutes are explicitly permitted;
5. required tools exist, are compatible, and meet condition thresholds;
6. station and location are accessible;
7. labor is available and capable;
8. site and environmental constraints are satisfied;
9. the player or delegated authority may initiate the work.

The UI should show missing requirements and distinguish hard blockers from efficiency penalties.

## 6. Crafting workflow and work orders

Proposed work-order lifecycle:
1. Draft
2. Validated
3. Inputs Reserved
4. Queued
5. In Progress
6. Paused
7. Ready to Commit
8. Completed
9. Cancelled
10. Failed / Invalidated

A work order records recipe version, owner, location, inputs, reservations, labor assignment, start time, progress basis, interruptions, output destination, and final transaction IDs.

### 6.1 Atomic input/output handling

- Reserve inputs before work begins.
- Reserved materials cannot be sold, consumed by another recipe, or assigned to another job.
- Consume inputs according to a defined policy: at start for simple instantaneous actions, or in explicit stages for longer processes.
- Output is not available until the work order successfully commits it to inventory/storage.
- If a job is cancelled, return unconsumed inputs; consumed inputs remain consumed unless the recipe defines recoverable partial output.
- Every completion event is idempotent.

### 6.2 Time and interruption

Work duration should represent meaningful effort, not force the player to watch a progress bar. Work can continue in the background only where the game rules allow it and a capable worker/location remains valid. Interruptions may pause, delay, damage, or invalidate a job according to explicit rules.

Never complete work twice because of save/load, region activation, or repeated event delivery.

## 7. Workstations and facilities

Workstations should be introduced only when they create a meaningful spatial or capability constraint.

Proposed station classes:
- hand work / no dedicated station;
- general work surface;
- repair area;
- mechanical or fabrication station;
- medical support area;
- food and water processing area;
- agricultural support;
- power/utility installation.

These are functional classes, not approved final names or a mandatory list.

Each station definition may specify:
- supported recipe tags;
- capacity / concurrent job limit;
- required installation footprint;
- input/output storage access;
- power, water, or environmental requirements;
- condition and maintenance;
- access permissions;
- noise and hazard profile;
- upgrade/repair options.

Avoid a separate station for every recipe. Prefer a small number of versatile stations with clear capability boundaries.

### 7.1 Recommended first-release facility set — Proposed

Keep the default release to four practical facility types:
1. **Hand work:** no station; simple field actions and basic assembly.
2. **General workbench:** common tool repair, simple equipment repair and a limited set of fabrication recipes.
3. **Food preparation point:** cooking, safe-water handling and basic preservation where the relevant food system supports it.
4. **Medical treatment area:** treatment capacity owned by the health system; it is not a general crafting station.

Construction happens at the validated site and does not require a separate workstation. Agriculture happens at eligible plots and does not require a dedicated farm building. A specialized mechanical/fabrication station is deferred unless the vehicle/repair prototype demonstrates a distinct need.

### 7.2 Compact default recipe shortlist — Proposed

The first full-game content set should begin with these eight practical recipes/procedures. They are not a mandate to build a large crafting tree.

| Recipe ID | Result | Exact proposed inputs | Work time | Work location |
|---|---|---|---:|---|
| `recipe.water.boil_small_batch` | `item.water.safe.drink` × 2 L | `item.water.untreated` × 2 L + `item.material.fuel` × 0.25 L; `item.tool.cooking.vessel` required, reserved and returned, not consumed | 30 min | Food preparation point or valid field heat source |
| `recipe.food.simple_meal` | `item.food.prepared.meal` × 1 (+40 Hunger, Proposed; item profile authority) | 1 `food_group.fresh_ingredient` unit (0.25 kg nominal) + 1 `food_group.staple` unit (0.50 kg) + `item.material.fuel` × 0.25 L; `item.tool.cooking.vessel` required, reserved and returned, not consumed | 25 min | Food preparation point |
| `recipe.shelter.window_barricade` | 1 secured window opening | `item.material.wood.processed` × 3 + `item.material.fastener` × 6 | 60 min | Hand work at target opening |
| `recipe.shelter.door_reinforcement` | 1 reinforced door | `item.material.wood.processed` × 4 + `item.material.metal.component` × 1 + `item.material.fastener` × 8 | 120 min | Hand work at target door |
| `recipe.storage.simple_crate` | 1 basic storage crate | `item.material.wood.processed` × 5 + `item.material.fastener` × 8 | 60 min | General workbench |
| `recipe.repair.clothing_patch` | Restore 15 condition points to compatible clothing, capped at its maximum | `item.material.fabric` × 1 + `item.material.fastener` × 1; `item.tool.fastening` required and not consumed | 30 min | General workbench or valid field work surface |
| `recipe.repair.hand_tool` | Restore 15 condition points to a compatible hand tool, capped at its maximum | `item.material.metal.component` × 1 + `item.material.fastener` × 1; `item.tool.hand.tool.set` required and not consumed | 90 min | General workbench |
| `recipe.utility.rain_collector` | 1 small rainwater collector module with 20 L storage | `item.material.wood.processed` × 3 + `item.material.container.rigid` × 1 (installed/consumed as a structural component) + `item.material.fabric.sheet` × 2 + `item.material.fastener` × 8 | 120 min | Valid construction site |

**Hard exclusions from the initial recipe set:** player-crafted firearms, ammunition manufacture, specialist infection medicine, advanced pharmaceuticals, explosives, complex electronics, vehicle engine rebuilding, automated factories and large-scale industrial chains. Weapon maintenance and ordinary equipment repair remain separate bounded procedures.

**Shared quantity rules:** one material “unit” is the catalog's smallest practical stack unit; liquids use explicit volume (liters), and the exact mass/volume metadata belongs to the item catalog. A reusable vessel/tool is reserved for the job and returned in the same condition unless an explicit failure event damages it. Fuel is consumed only when the process begins; if interrupted after work starts, elapsed work is retained and inputs already consumed are not silently refunded. The rain collector has a proposed 20 L storage capacity and produces no water by itself; during valid rainfall it collects only untreated water into its own bounded storage. Collected water is recorded as `item.water.untreated` with the collector as its single storage/custody owner; it is not duplicated into player inventory or a global stock pool. Transfer into a carried container is an atomic custody transaction. The water must pass a valid treatment process before it receives the safe-drinking-water profile. The installed rigid container is part of the structure and is recoverable only through an explicit dismantling transaction.

**Repair rule:** the proposed 15-point restoration is a single repair action, not a guaranteed full restoration. A tool/clothing item below the minimum repairable condition requires a recovery or replacement route, not repeated free patching.

Recipe quantities, work durations and condition gains are balancing parameters. Every recipe must still declare exact inputs, substitutes, tool condition, output capacity, interruption behavior and transaction rules in its data record before implementation.

## 8. Repair, maintenance, and condition

### 8.1 Repair principles

Repair restores function or condition only when appropriate materials, tools, skill, and time are available. Repair may be partial, temporary, or imperfect. It must not become a universal reset button.

A repair action should declare:
- target item and current condition;
- compatible repair method;
- materials and tool requirements;
- expected condition gain or restored function;
- risks, limitations, and possible failure;
- work duration and labor capability.

### 8.2 Condition bands

Proposed UI bands:
- Pristine
- Good
- Worn
- Damaged
- Critical
- Broken

These are descriptive states; exact thresholds and whether all item classes use all bands remain open. Avoid condition simulation for objects whose degradation has no meaningful gameplay consequence.

### 8.3 Maintenance versus repair

Maintenance prevents or slows degradation; repair restores lost capability. Keep the distinction clear:
- maintenance may require fewer materials but recur;
- repair may be more expensive and restore only part of condition;
- neglected equipment may become unreliable or unusable;
- a broken item may require recovery, replacement, or specialist capability.

### 8.4 No arbitrary degradation

Condition loss must have a cause such as use, impact, weather exposure, poor storage, contamination, or a defined event. Do not reduce condition merely to create chores or force repetitive repair.

## 9. Equipment architecture

### 9.1 Equipment categories

Equipment can include:
- weapons and defensive tools;
- hand tools and repair equipment;
- clothing and protective gear;
- backpacks and carrying equipment;
- medical and survival equipment;
- communication and navigation equipment;
- utility devices and light sources.

Each category needs only the properties that affect gameplay.

### 9.2 Equipment definition

Recommended fields:
- stable `equipment_id`;
- category, tags, and compatibility;
- weight;
- condition and degradation profile;
- functional attributes;
- permitted attachments/modifications;
- repair requirements;
- equip/use constraints;
- visual/audio identity references;
- localization and UI metadata;
- content version.

### 9.3 Equipment comparison

Comparison should emphasize practical outcomes:
- weight and carry impact;
- reliability/condition;
- effective use case;
- noise or exposure;
- protection or capability;
- maintenance burden;
- compatibility.

Avoid presenting many tiny numerical differences that players cannot perceive.

### 9.4 Compatibility

Attachments, parts, and upgrades must declare valid host categories and constraints. The system must reject invalid combinations and preserve installed components through save/load. Removing a component should return it only if the defined removal process allows recovery.

## 10. Equipment progression

Progression should expand options and reliability, not create an endless vertical-stat treadmill.

Potential progression vectors:
- better access to tools and materials;
- improved repair capability through skill or equipment;
- additional compatible modifications;
- improved carrying comfort/capacity within balanced limits;
- better protection or environmental suitability;
- access to specialized work locations;
- improved community production and maintenance capability.

No final skill tree, rarity ladder, or technology tier is established here.

### 10.1 Horizontal before vertical

Prefer meaningful alternatives over a strict sequence of universally stronger equipment. A lighter item, quieter tool, more durable item, or easier-to-repair option may each be preferable in different situations.

### 10.2 Knowledge and unlocks

Recipe knowledge may come from discovery, manuals, trusted instruction, recovered plans, or practical experimentation. Knowledge must be represented separately from physical resources. Finding a manual does not create materials or guarantee that the player has tools and capability to execute it.

Do not gate essential survival functions behind arbitrary collectible blueprints.

### 10.3 Skill effects

If skills influence crafting or repair, use bounded and legible effects such as:
- access to a limited set of specialist procedures;
- improved reliability or quality within a capped range;
- reduced waste only where plausible;
- improved diagnosis or repair options.

Avoid random failure on a basic recipe the player has validly unlocked and prepared for. Avoid hidden skill checks that consume rare inputs without clear warning.

## 11. Construction model

### 11.1 Hybrid construction

The approved direction combines:
- repair, cleanup, and adaptive reuse of existing buildings and rooms;
- addable structures or modules;
- bounded placement within physical and site constraints.

It is neither a fixed-room-only system nor unrestricted freeform construction.

### 11.2 Construction classes

Proposed classes:
- cleanup and clearance;
- structural repair;
- access control (doors, gates, barriers);
- defensive additions (fences, reinforced openings, observation points);
- storage and organization;
- utility and lighting;
- work and production facilities;
- shelter and living capacity;
- limited external structures and site improvements.

Exact piece catalog and geometry are later content/design tasks.

### 11.3 Site suitability

Before construction, validate:
- buildable/usable area;
- structural integrity and support;
- collision and navigation clearance;
- access and egress;
- required connections to existing structure;
- hazard exposure;
- ownership/access permission;
- material delivery and work access;
- defensive and environmental consequences.

The system should explain why placement is invalid rather than silently rejecting it.

### 11.4 Placement rules

Placement should be predictable and readable:
- use bounded sockets, anchors, surfaces, or placement zones where appropriate;
- validate overlap and navigation;
- prevent blocking essential exits or critical interactions;
- preserve clear walkable paths;
- provide a preview of footprint and meaningful effects;
- support cancel/undo before material commitment;
- commit materials only after final validation.

Freeform precision should not be pursued if it creates control friction or excessive collision complexity.

### 11.5 Building integrity

Represent only meaningful structural states, for example:
- sound;
- worn;
- damaged;
- unsafe;
- unusable.

Structural integrity should affect permitted upgrades, safety, access, and vulnerability. Avoid simulating every wall component independently unless a specific gameplay feature requires it.

## 12. Safehouse development

The main safehouse is the community's central support location. Its development should be legible through functional capabilities rather than an overwhelming list of decorative upgrades.

Potential capability groups:
- safe occupancy and rest;
- storage and inventory access;
- treatment support;
- repair and crafting;
- food/water handling;
- communication and planning;
- defensive readiness;
- community work coordination.

An upgrade should state:
- capability gained or improved;
- materials and labor required;
- installation time;
- site and prerequisite requirements;
- ongoing operating/maintenance cost, if any;
- limitations and risks;
- whether it affects capacity, quality, reliability, or access.

Do not add an upgrade merely to increase a number. It should change a real decision or reduce a meaningful constraint.

## 13. Secondary bases and outposts

Secondary bases are specialized support points, not miniature copies of the main safehouse by default.

Potential roles:
- temporary rest and recovery;
- limited resource storage;
- expedition staging;
- local observation or warning;
- small group shelter;
- route support.

Each site should have a clearly bounded capability profile and upkeep burden. The player should not be forced to visit every base constantly. Remote bases can use simplified state updates consistent with regional simulation.

## 14. Defensive construction

Defense combines structures and people, as approved by the GDD.

Structural options may include barriers, fences, reinforced doors, controlled entrances, visibility improvements, and defensible positions. Human defense depends on available survivors, capability, equipment, health, assignment, morale/legitimacy where relevant, and threat conditions.

Defense evaluation should consider:
- approach routes and access points;
- structural condition;
- line of sight and visibility;
- noise and attraction risk;
- number and capability of defenders;
- available equipment and ammunition;
- escape routes and fallback spaces;
- attack scale and duration.

Do not guarantee safety from a single upgrade. Strong defenses reduce or redirect risk; they do not make the base invulnerable. Avoid turning defense into continuous tactical command of every survivor.

## 15. Survivor labor and delegated work

The player can assign tasks or priorities while survivors retain bounded autonomy.

A delegated job should define:
- objective and site;
- task type;
- required materials and tools;
- required skill/capability;
- worker availability and health;
- priority and deadline where applicable;
- risk tolerance;
- completion criteria;
- interruption and reporting behavior.

The scheduler should select eligible workers based on capability, location, workload, health, and community priorities. It must not assign the same worker or stock to conflicting jobs.

### 15.1 Player oversight

The interface should answer:
- What is being built/repaired?
- Who is responsible?
- What is blocking progress?
- Which materials are reserved or missing?
- When is completion expected?
- What changed or interrupted the job?

Do not require the player to direct every work step.

### 15.2 Failure and interruption

Jobs may be delayed or interrupted by missing inputs, worker injury, threat, site damage, weather, or priority changes. Outcomes must be causal and reported. Avoid arbitrary failure rolls when the job's inputs and conditions were valid.

## 16. Noise, exposure, and operational risk

Crafting and construction can create sound, light, heat, visible activity, or temporary vulnerability. These risks should be proportional and communicated.

Examples:
- loud fabrication may attract nearby infected;
- exterior work may expose workers to threats or weather;
- lighting may improve visibility but reveal activity;
- heavy work may require a cleared and stable site.

Do not make every action dangerous. Risk should arise from meaningful context, not random punishment.

## 17. Economy integration

All material costs and outputs must use the authoritative economy model:
- recipe inputs are reserved and consumed through inventory transactions;
- construction materials are committed to a project, not duplicated in a second construction inventory;
- dismantling returns only defined recoverable materials;
- damaged outputs retain condition;
- production and repair consume labor and time;
- storage capacity and delivery constraints apply;
- project cancellation reconciles unconsumed, consumed, and recoverable inputs.

Recycling is not perfect recovery. Salvage yields depend on material, condition, tools, method, and time.

## 18. UI and interaction

### 18.1 Crafting interface

Show:
- recipe purpose and output;
- required and available inputs;
- missing inputs and valid substitutes;
- required tools/station;
- labor/skill requirements;
- time and relevant risks;
- output destination and capacity;
- expected condition/quality where applicable.

### 18.2 Construction interface

Show:
- placement preview and footprint;
- site validity;
- material and labor cost;
- structural/navigation conflicts;
- expected functional change;
- build time and operational risk;
- cancellation and material commitment point.

### 18.3 Equipment interface

Show:
- equipped state and compatibility;
- weight;
- condition;
- meaningful performance differences;
- installed modifications;
- repair requirements.

Keep screens concise and support keyboard/mouse and controller navigation. Avoid excessive nested menus.

## 19. Persistence and technical integrity

Persist:
- stable recipe and equipment IDs;
- recipe/content version used by active work orders;
- work-order state and reservations;
- construction site/module identity and placement;
- structural condition and completed upgrades;
- equipment condition and installed components;
- worker assignment and job ownership where relevant;
- transaction/event IDs and timestamps.

Integrity requirements:
- stable identity; no duplicate construction module after reload;
- atomic resource reservation and consumption;
- idempotent job completion;
- no duplicate output after region activation or save/load;
- deterministic recovery of interrupted jobs;
- explicit handling of missing/obsolete recipe definitions;
- fail closed rather than silently inventing an output;
- compatibility/migration policy defined before any schema change.

This document does not authorize a save schema change or implementation against existing persistence code.

## 20. Balancing principles

Balance against:
- time to obtain inputs versus value of output;
- weight and portability;
- repair cost versus replacement;
- upgrade benefit versus upkeep;
- construction footprint versus defensive or service gain;
- labor opportunity cost;
- noise/exposure risk;
- availability of alternative approaches;
- community scale and management burden.

Avoid:
- one optimal weapon/tool for every situation;
- mandatory repair loops;
- exponential material costs;
- endless upgrade ladders;
- upgrades that make survival pressure irrelevant;
- recipes that exist only to consume inventory space;
- progression gates that force a single playstyle.

## 21. QA and validation matrix

| Area | Required validation |
|---|---|
| Recipe identity | Stable IDs and valid version resolution |
| Inputs | No missing, duplicated, or negative input quantities |
| Reservations | Reserved inputs unavailable to conflicting actions |
| Completion | Output committed exactly once |
| Cancellation | Unconsumed inputs reconciled correctly |
| Interruption | Work pauses/resumes without lost or duplicated progress |
| Repair | Condition gain respects method, materials, tools, and caps |
| Durability | Condition loss has a valid cause |
| Compatibility | Invalid equipment/modification combinations rejected |
| Construction | Placement respects geometry, access, and structural constraints |
| Navigation | New structures do not trap actors or block critical routes |
| Defense | Structures and human capability both affect outcomes |
| Delegation | No double assignment of workers, tools, or stock |
| Economy | Material costs and salvage reconcile with authoritative stock |
| Save/load | Work orders and constructed state restore exactly once |
| Performance | No unnecessary per-frame job or construction simulation |
| UX | Costs, blockers, risks, and outcomes are understandable |

### 21.1 Required scenario tests

1. A recipe reserves its inputs; another system cannot consume or sell those reserved materials.
2. A crafting job is saved mid-process, loaded, and completed once.
3. A cancelled project returns only unconsumed inputs.
4. A repair action cannot exceed the item's valid condition cap.
5. A damaged tool cannot satisfy a station requirement below its minimum condition.
6. An invalid attachment is rejected without consuming the component.
7. A construction preview blocks an exit and is rejected with a clear reason.
8. A valid module is built, saved, loaded, and remains in the same authoritative location.
9. A construction job is interrupted by a threat; inputs, labor, and progress reconcile.
10. A dismantled structure returns only its defined recoverable materials.
11. A survivor cannot be assigned to two simultaneous incompatible jobs.
12. A defensive upgrade improves a bounded defensive capability but does not grant invulnerability.
13. A secondary base retains its limited role and does not duplicate main-base inventory.
14. A region switches simulation fidelity without duplicating work orders or outputs.

## 22. MVP 0.1 boundary

**This design does not expand or modify the approved MVP.**

MVP 0.1 remains the small vertical slice defined in `MVP.md`: a limited neighborhood, one safehouse, basic scavenging and inventory, limited items, food/water consumption, a single zombie archetype, core threat-response choices, survival needs, and reliable save/load.

The following remain explicitly outside MVP 0.1:
- full crafting catalog and recipe progression;
- construction and modular base building;
- safehouse upgrade tree;
- secondary bases and outposts;
- delegated survivor construction/repair;
- advanced equipment modification and progression;
- production chains and specialist workstations;
- full structural damage and defensive construction simulation;
- community-scale work scheduling.

Only the narrowest implementation necessary to support already-approved MVP interactions may be considered, and it must not be treated as authorization for the full systems above.

## 23. Open design questions

The default-scenario production recommendations are now bounded:
- Eight practical recipe/procedure candidates are listed in section 7.2.
- Four facility types are defined in section 7.1; no dedicated station is required for every recipe.
- Equipment condition uses descriptive bands and only applies where degradation changes function or safety.
- Construction uses validated, bounded placement with reusable modules; it is not unrestricted freeform building.
- Safehouse capabilities are organized around rest, storage, treatment, repair/crafting, food/water, communication, defense and work coordination.
- The six player-facing skill domains are defined in `PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md`.

Remaining work is prototype and content-data validation:
- Set exact recipe quantities, durations, tool thresholds and durability effects from playtests.
- Validate work-order interruption, reservation release, cancellation and save/load.
- Confirm which construction modules create meaningful choices without blocking exits or navigation.
- Measure delegated work and off-screen production cost on target hardware.

Do not expand the recipe count or add a new production station unless a distinct tested gameplay need justifies it. These recommendations do not expand MVP 0.1.

## 24. Change governance

- This document is a proposed production-design reference, not Canon approval.
- `GDD.md`, `DECISIONS.md`, and `MVP.md` remain authoritative.
- Any change to approved construction freedom, crafting depth, player progression, or MVP scope requires explicit product-owner approval.
- Detailed recipe lists, module catalogs, equipment data, and balance tables should be separate versioned deliverables.
- Technical implementation requires architecture review, persistence contracts, performance profiling, and test evidence.
- No save schema, migration, or existing project implementation is changed by this document.

---

**End of document.**
