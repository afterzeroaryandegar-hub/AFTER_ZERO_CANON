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
| Inventory | Authoritative physical item/stack instance state: quantities, condition, carried custody and item-level mutations |
| Economy/Storage | Site stock and storage locations, reservations, transfers, spoilage scheduling and transaction ledger; references Inventory-owned item state and must not keep a duplicate condition value |
| Crafting | Recipe validation, work orders, input reservations, process state, output request |
| Construction | Site suitability, structure/module state, placement, build/repair jobs |
| Equipment | Equipped slots/loadout, compatibility, installed-component configuration and functional modifiers derived from Inventory-owned item state; does not own a duplicate item-condition value |
| Character/Progression | Individual skill/proficiency and character-held procedural knowledge |
| Survival/Health | Health, injury, illness and physical-condition state |
| Character/Social | Personal identity, relationships and evidence-backed roster availability/absence |
| World/Building | Site geometry, authored facility/location state and access; reads actor location from its authoritative owner |
| Community/Faction | Work priorities, labor assignment, policies, permissions |
| World/Environment | Weather, environmental hazards and local environmental context/deltas; authored site/building geometry remains World/Building-owned |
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

### 4.1 Bounded recipe-family roster — PROPOSED

The full-game baseline uses nine recipe/work-order families. This is a functional scope boundary, not a promise of hundreds of individual recipes.

| Recipe family | Representative outputs / actions | Required context |
|---|---|---|
| Food preparation | Convert eligible ingredients into a prepared meal | Hand work or food/water processing surface |
| Water treatment | Make a verified safe-water batch from an eligible source | Food/water processing surface and valid inputs |
| Food preservation | Preserve eligible produce/ingredients into a shelf-stable batch | Food/water processing surface; valid preservation inputs |
| General tool repair | Restore a supported hand tool's usable condition | Hand work or general work surface; capability and parts as required |
| Workshop device repair | Clear a supported functional fault on an existing portable utility device | Workshop repair bench; compatible parts and capability |
| Weapon maintenance | Repair/maintain an existing melee/firearm item | Hand work or workshop bench according to the weapon profile; no new weapon manufacture baseline |
| Protective gear repair | Restore a supported clothing/protection item | Hand work or general work surface |
| Basic shelter construction/repair | Build or repair bounded barriers, doors, storage fixtures and simple shelter components | General work surface or valid construction site |
| Soil/compost preparation | Prepare or apply compost/soil amendment for an eligible plot | Agricultural plot; agriculture system owns production and timing |

**Explicit exclusions from the baseline:**
- No crafting of special infection medicine or general medicines.
- No ammunition manufacture, firearm manufacture, attachment/modification tree or weapon tier ladder.
- No complex industrial production chains, chemical processing or electronics fabrication.
- No separate station for each recipe.
- No recipe that creates infinite fuel, food, medicine, metal or other finite resources.
- Representative recipe quantities and work durations are proposed in Section 4.2. Only the explicit alternatives listed in that table are allowed; all other inputs require exact IDs. Balance validation remains Proposed/Needs Validation; do not add unlisted recipes or item IDs.

### 4.2 Representative recipe baseline — PROPOSED

The nine families in Section 4.1 receive one representative baseline recipe each. These values provide a bounded starting point for balancing; they do not authorize additional recipes or items.

| Recipe ID | Definition version | Inputs (reserved before work) | Output / effect | Work time | Station / capability |
|---|---:|---|---|---:|---|
| RCP_FOOD_MEAL_01 | 1 | 1 × 0.5 kg raw-ingredient batch + either 1 × 0.5 L treated-water bottle (only after valid safety commit) OR 1 × 0.5 L safe-water bottle + 0.10 L fuel | 1 × 0.5 kg prepared-meal package | 20 min | station.class.food_water_processing_surface.v1; basic food preparation |
| RCP_WATER_TREAT_01 | 1 | 4 × 0.5 L untreated-water units (2.0 L total) + 0.25 L fuel | 4 × 0.5 L treated-water bottles (2.0 L total), committed only after authoritative treatment/safety validation | 20 min | station.class.food_water_processing_surface.v1; safe heat/treatment capability |
| RCP_FOOD_PRESERVE_01 | 1 | 2 × 0.5 kg fresh-produce batches + 0.25 L fuel | 2 × 0.5 kg preserved-food packages | 45 min | station.class.food_water_processing_surface.v1; preservation capability |
| RCP_TOOL_REPAIR_01 | 1 | 1 × 1.0 kg mechanical-component pack + 0.05 L lubricant (0.10 of the catalogued 0.5 L container) | Restore one condition band on one supported general/cutting/fastening/agricultural tool | 30 min | work_context.hand_work.v1 OR station.class.general_work_surface.v1; repair capability |
| RCP_WORKSHOP_REPAIR_01 | 1 | 1 × 1.0 kg metal-component pack + 1 compatible subsystem pack (mechanical: 1.0 kg OR electrical: 0.5 kg; both only when target profile requires both) | Clear one explicitly repairable functional fault on an existing item.utility.light.portable or item.utility.communication.local whose profile declares the required subsystem; no new device is assembled and no routine durability is added | 60 min | station.class.workshop_repair_bench.v1; mechanical/electrical capability |
| RCP_WEAPON_MAINT_01 | 1 | 1 × 1.0 kg metal-component pack + 0.05 L lubricant (0.10 of the catalogued 0.5 L container) | Restore one condition band on one supported existing weapon; does not create ammunition or a new weapon | 45 min | Melee: work_context.hand_work.v1 OR station.class.general_work_surface.v1; firearm: station.class.workshop_repair_bench.v1 and relevant capability |
| RCP_GEAR_REPAIR_01 | 1 | 1 × 1.0 kg textile bundle + 0.25 kg fasteners (0.50 of the catalogued 0.5 kg pack) | Restore one condition band on one supported head/body protective-gear item whose profile declares textile/fastener repair compatibility | 30 min | work_context.hand_work.v1 OR station.class.general_work_surface.v1; textile repair capability |
| RCP_SHELTER_BUILD_01 | 1 | 2 × 2.0 kg processed-wood bundles + 1 × 0.5 kg fastener pack | Construct one construction.module.def.defense.barrier_segment at a valid site; doors/gates and storage modules use their own module definitions and the module-installation project, not this recipe | 120 min | station.class.general_work_surface.v1 OR work_context.valid_construction_site.v1; general hand-tool capability |
| RCP_COMPOST_PLOT_01 | 1 | 1 × 2.0 kg compost sack | Prepare one standard small plot for the next eligible planting cycle; no item output | 30 min | Eligible agricultural plot; agriculture system owns soil/plot state |

### 4.2.1 Per-recipe definition-field validation — PROPOSED

This crosswalk checks all nine representative recipe definitions in §4.2 against the typed recipe contract in §5. It separates fields already explicit from fields that remain UNKNOWN or intentionally not applicable. It does not authorize additional recipes.

| Recipe ID / v1 | Inputs and reservation | Output / target effect | Duration | Station / tools / capability | Labor, quality, environment and risk fields |
|---|---|---|---:|---|---|
| RCP_FOOD_MEAL_01 | 1 × 0.5 kg raw-ingredient batch + either 1 × 0.5 L treated-water bottle with committed safety result OR 1 × 0.5 L safe-water bottle + 0.10 L fuel | 1 × 0.5 kg prepared-meal package | 20 min | Food/water processing surface; basic food preparation | 1 eligible worker; no skill/knowledge prerequisite; output freshness/safety and context-risk rules follow §4.2.2 |
| RCP_WATER_TREAT_01 | 4 × 0.5 L untreated-water units (2.0 L total) + 0.25 L fuel; reserve before processing | 4 × 0.5 L treated-water bottles (2.0 L total), only after authoritative safety validation | 20 min | Food/water processing surface; safe heat/treatment capability | 1 eligible worker; no skill/knowledge prerequisite; Water authority owns treatment-success validation and output provenance under §4.2.2 |
| RCP_FOOD_PRESERVE_01 | 2 × 0.5 kg fresh-produce batches + 0.25 L fuel | 2 × 0.5 kg preserved-food packages | 45 min | Food/water processing surface; preservation capability | 1 eligible worker; no skill/knowledge prerequisite; accepts Fresh/Use Soon input and emits shelf-stable output under §4.2.2 |
| RCP_TOOL_REPAIR_01 | 1 × 1.0 kg mechanical-component pack + 0.05 L lubricant; one supported target item | Restore at most one condition band on one supported general/cutting/fastening/agricultural tool | 30 min | Hand work or general work surface; repair capability | 1 eligible worker; no skill/knowledge prerequisite; target condition/tool rules and one-band restoration follow §4.2.2 |
| RCP_WORKSHOP_REPAIR_01 | 1 × 1.0 kg metal-component pack + 1 compatible subsystem pack (mechanical: 1.0 kg OR electrical: 0.5 kg; both only when target profile requires both) | Clear one explicitly repairable diagnosed fault on an existing portable light or local communication device | 60 min | Workshop repair bench; mechanical/electrical capability | 1 eligible worker; no skill/knowledge prerequisite; target fault compatibility and exactly-one fault-clear result follow §4.2.2 |
| RCP_WEAPON_MAINT_01 | 1 × 1.0 kg metal-component pack + 0.05 L lubricant; one supported existing weapon | Restore at most one condition band; no new weapon/ammunition | 45 min | Melee: hand/general work; firearm: workshop bench and relevant capability | 1 eligible worker; no skill/knowledge prerequisite; weapon target profile, tool condition and one-band restoration follow §4.2.2 |
| RCP_GEAR_REPAIR_01 | 1 × 1.0 kg textile bundle + 0.25 kg fasteners; one compatible head/body protective item | Restore at most one condition band | 30 min | Hand work or general work surface; textile repair capability | 1 eligible worker; no skill/knowledge prerequisite; target profile must declare textile/fastener compatibility; one-band restoration follows §4.2.2 |
| RCP_SHELTER_BUILD_01 | 2 × 2.0 kg processed-wood bundles + 1 × 0.5 kg fastener pack; reserve before irreversible work | Install one construction.module.def.defense.barrier_segment at a valid site | 120 min | General work surface or valid construction site; general hand-tool capability | 1 eligible worker; no skill/knowledge prerequisite; site-specific risks come from World/Environment; module profile governs placement and initial integrity under §4.2.2 |
| RCP_COMPOST_PLOT_01 | 1 × 2.0 kg compost sack; reserve before application | No item output; set one eligible standard plot to prepared-for-next-cycle state | 30 min | site.class.agricultural_plot.standard.v1; Agriculture owns soil/plot state | 1 eligible worker; no skill/knowledge prerequisite; Agriculture validates plot compatibility and commits prepared state under §4.2.2 |

**Shared schema resolution**
- Stable recipe ID and definition_version 1 are present for all nine entries. Status remains PROPOSED.
- Inputs, quantities/alternatives, output/effect, base duration, station/work-location and primary capability are explicit in §4.2. The nine-record Proposed JSON export represents typed requirement groups and discriminated output forms. Every physical quantity is normalized to the standard package/batch unit in ITEM_RESOURCE_CONTENT_CATALOG.md §6.12; fractional quantities are expressed as a fraction of that exact standard unit or as a measured litre value, never as an undefined generic 'unit'. Canonical item/module/station/target references remain subject to owner-roster reconciliation.
- No recipe currently declares a mandatory skill or knowledge prerequisite. This is intentional N/A under the §5 schema; no hidden skill gate may be inferred. Any future prerequisite must declare an exact domain/knowledge ID and version.
- Labor count, tool-condition rules, deterministic localization keys, icon/audio dispositions and quality/safety ownership are defined in §4.2.2 and the typed export. Recipe-specific environmental/risk tags are explicitly N/A in the baseline; contextual risk is derived from the validated site/work context. Actual translated strings and asset files remain unassigned production content, not missing recipe behavior.
- Work-order lifecycle, input reservation/consumption, cancellation, interruption, destination-capacity validation, exactly-once output/effect and persistence references are shared contracts in §§5.1–6.1 and 19. They are not duplicated as recipe-specific state.
- Vehicle repair is explicitly outside these nine generic recipes and remains owned by the Vehicle system. No tenth recipe is implied.

### 4.2.2 Recipe metadata defaults and unresolved-field policy — PROPOSED

The following common defaults complete the design-level fields for the nine §4.2 recipe definitions without adding recipes, item IDs or mandatory specialist progression gates.

**Common metadata**
- All nine recipes use definition_version = 1 and status = PROPOSED.
- Deterministic localization keys: loc.recipe.<recipe_id>.name and loc.recipe.<recipe_id>.description.
- Proposed icon reference key: asset.icon.recipe.<recipe_id>.v1. The reference remains UNASSIGNED_NOT_SHIP until an approved source file and import record exist. audio_profile_id is N/A unless a recipe-specific sound is required; work-order audio should otherwise be emitted from the authoritative action event.
- Recipe family/category tags are assigned from §4.1. Exact item IDs and quantities remain the compatibility authority; tags cannot replace exact input/output references.
- No recipe in the current nine declares a skill or knowledge prerequisite. This is intentional N/A, not an omitted hidden gate. Capability, station, worker readiness, physical condition, access and material checks remain required through §5.1 and §6.3.

**Labor and tool-condition defaults**
- Each recipe uses one eligible worker/actor per work order. The player counts as that worker. A delegated job requires one available survivor who independently passes the full task-readiness gate.
- The baseline does not apply parallel-worker speedup. Adding multi-worker acceleration requires a separate balance proposal; it must not shorten the authored work duration silently.
- A recipe's declared physical tool/capability must be present and compatible. If the required tool has a four-band condition profile, Serviceable and Worn are valid; Damaged remains usable with the existing +25% work-duration modifier; Unusable is a hard blocker. No current recipe adds a special Serviceable-only requirement.
- A station-provided capability does not imply a carried tool item unless the recipe explicitly names one. Do not charge or wear an unlisted tool.
- The exact physical tool item requirement for each recipe is shown below. "No separate tool item" means the required capability is supplied by the station/action context, not that the recipe may bypass its station or readiness gates.

| Recipe ID | Category tag | Physical tool item | Tool condition | Labor |
|---|---|---|---|---|
| RCP_FOOD_MEAL_01 | recipe.family.food_preparation | None separately specified; processing-surface capability | N/A | 1 eligible worker |
| RCP_WATER_TREAT_01 | recipe.family.water_treatment | None separately specified; safe heat/treatment capability | N/A | 1 eligible worker |
| RCP_FOOD_PRESERVE_01 | recipe.family.food_preservation | None separately specified; preservation-surface capability | N/A | 1 eligible worker |
| RCP_TOOL_REPAIR_01 | recipe.family.general_tool_repair | item.tool.hand.general | Not Unusable; Damaged adds +25% duration | 1 eligible worker |
| RCP_WORKSHOP_REPAIR_01 | recipe.family.workshop_device_repair | No separate carried tool named; compatible workshop bench and subsystem capability | N/A | 1 eligible worker |
| RCP_WEAPON_MAINT_01 | recipe.family.weapon_maintenance | item.tool.hand.general for melee hand-work; workshop capability for firearms | Not Unusable; Damaged adds +25% duration where the hand tool is required | 1 eligible worker |
| RCP_GEAR_REPAIR_01 | recipe.family.protective_gear_repair | item.tool.hand.general | Not Unusable; Damaged adds +25% duration | 1 eligible worker |
| RCP_SHELTER_BUILD_01 | recipe.family.basic_shelter_construction | item.tool.hand.general | Not Unusable; Damaged adds +25% duration | 1 eligible worker |
| RCP_COMPOST_PLOT_01 | recipe.family.soil_compost_preparation | None separately specified; eligible plot/action capability | N/A | 1 eligible worker |

**Output quality and risk**
- No recipe adds an independent quality bonus or random grade roll. Food and water safety remain owned by Survival/Water; item freshness by Economy/Storage; repair condition by Inventory; plot readiness by Agriculture; construction placement by World/Building.
- RCP_FOOD_MEAL_01 commits a prepared-meal batch only when the ingredient is not Spoiled/Unsafe and the selected water input has valid safe provenance. The new batch starts Fresh and follows the existing proposed prepared-meal window (24 hours Fresh + 24 hours Use Soon) from Economy §9.2; ingredient and water provenance are retained.
- RCP_WATER_TREAT_01 emits treated-water output only after the authoritative Water system confirms the treatment result safe. The output retains source and treatment provenance and uses the same +40 Thirst effect as packaged safe water; a failed/unknown safety result produces no treated output.
- RCP_FOOD_PRESERVE_01 accepts only Fresh or Use Soon produce, rejects Spoiled/Unsafe input, and commits the existing shelf-stable preserved-food definition. It does not create additional food quantity or a separate nutrition/quality bonus.
- RCP_TOOL_REPAIR_01, RCP_WEAPON_MAINT_01 and RCP_GEAR_REPAIR_01 restore at most one target condition band per successful work order. RCP_WORKSHOP_REPAIR_01 clears one explicitly compatible diagnosed fault and does not add routine durability or charge.
- RCP_SHELTER_BUILD_01 creates the exact construction module instance defined by its module profile; initial integrity, host compatibility and placement state are owned by Construction/World, not a recipe quality roll.
- RCP_COMPOST_PLOT_01 changes only the eligible plot's prepared-for-next-cycle state; it does not directly multiply yield or create an item output.
- Recipe-level risk/noise/heat/exposure tags are N/A in the baseline. Actual risk is derived from the validated site, weather, visibility, station and work context under §16 and the owning Environment/AI systems; it is not a fixed penalty attached to every recipe.
- Destination capacity, exact input reservation/consumption, cancellation, interruption, exactly-once completion and persistence remain governed by §§4.2, 5.1 and 6.1.

These defaults are Proposed design completion for the nine representative records, not approved Canon. Exact output-quality transitions and any recipe-specific risk events remain explicit domain-owner decisions.

**Quantity conventions:**
- Item units follow ITEM_RESOURCE_CONTENT_CATALOG.md Section 6.12. Fractional units are allowed for bulk consumables such as fuel, lubricant and fasteners; the player UI presents a sensible measured quantity rather than hidden decimal noise.
- For the water-treatment recipe, the item catalog's standard water unit is one 0.5 L bottle/batch and the standard fuel unit is one litre. The station's declared 2.0 L per 20-minute batch therefore requires four 0.5 L untreated-water units and emits four 0.5 L treated-water bottles; the 0.25 fuel-unit input is 0.25 L. This resolves the recipe-to-station capacity mismatch without changing the station's declared throughput.
- No implicit material substitution is allowed. The only baseline alternatives are packaged safe water versus field-treated water after its authoritative safety validation in RCP_FOOD_MEAL_01, and mechanical versus electrical subsystem packs in RCP_WORKSHOP_REPAIR_01 when the target profile permits them.
- Work time is in-game time and advances only while the work order is valid and its required worker/location/station conditions remain satisfied.
- Repair restores one condition band at most per completed work order. It cannot restore an Inoperable item unless the item profile explicitly permits that repair.
- Recipe outputs are existing catalogued items or condition/world-state changes. No recipe creates a new item identity outside the 50-item roster.
- Meal preparation and preservation do not create net food quantity. Water treatment preserves source quantity. Compost preparation changes plot readiness, not crop yield directly.
- Water consumed by a recipe is reserved from physical stock before work begins and is unavailable for drinking or another job while reserved. If that stock contributes to a community WDSU projection, the reserved quantity is excluded from accessible/unreserved WDSU exactly once; recipe completion consumes it, while valid cancellation releases only unconsumed water.
- A 0.5 L safe/treated bottle represents 0.25 WDSU only while it remains available as safe drinking water. Its use as a recipe input removes that drinking-water equivalent from the community projection; it does not create or destroy physical water outside the declared recipe transaction.
- Survival §3.8 owns per-item Hunger/Thirst values. Basic ration and safe-water anchors are approved; other food restoration values are Proposed and require balance validation.

**Transaction and interruption rules:**
- Validate recipe, target, inputs, station, capability, destination and permissions before reserving anything.
- Reserve all inputs at job start. For timed recipes, consume inputs when the first irreversible processing step begins; otherwise keep them reserved.
- Cancellation before irreversible processing releases all inputs. Cancellation after processing returns only inputs not yet consumed; consumed inputs are not refunded.
- If the station/site is destroyed or becomes invalid, pause or invalidate the work order and apply the same consumed/unconsumed rule; do not generate free partial output.
- A completed work order commits output/effect exactly once. Save/load, duplicate event delivery or region activation cannot duplicate output or repair benefit.
- If a worker becomes unavailable, work pauses unless the recipe explicitly supports safe unattended processing. No phantom labor is assigned.

**Explicit exclusions remain:** no medicine or special infection medicine crafting; no ammunition/firearm manufacturing; no weapon attachments; no industrial-scale food/material production; no infinite fuel, food or component loops.


### 4.2.3 Proposed functional tag arrays for the nine representative recipes — PROPOSED

This section assigns typed functional tags to the existing nine representative recipe definitions. It adds no recipe, item, tool, station or capability. Exact item IDs, quantities, target compatibility, worker readiness and station validation remain mandatory even when tags match.

**Recipe tag semantics**
- Recipe tags support discovery, UI filtering, authoring validation and broad compatibility prechecks. They never replace exact input/output item IDs, recipe_id/version, target instance identity, station class, required capability, or domain-owner validation.
- Input tags may reuse the exact Item Catalog vocabulary (for example tag.recipe.input.safe_water, tag.recipe.input.untreated_water, tag.recipe.input.fresh_produce, tag.recipe.input.raw_ingredient and tag.material.*). Reuse does not permit material substitution.
- Each recipe record has unique, lexicographically sorted functional_tags. Tags are metadata; no hidden skill prerequisite, free output, extra capacity, quality bonus or risk modifier is created.
- All tags remain Proposed until Crafting and each referenced domain owner confirms the consumer semantics and the machine-exported recipe records pass static/runtime validation.

| Recipe ID / v1 | Proposed functional_tags array | Authoritative consumer / target boundary |
|---|---|---|
| RCP_FOOD_MEAL_01 | tag.material.fuel; tag.recipe.capability.food_processing; tag.recipe.family.food_preparation; tag.recipe.input.raw_ingredient; tag.recipe.input.safe_water; tag.recipe.output.prepared_meal | Crafting discovers food preparation; Survival/Water validates safe-water provenance; Economy/Storage commits the meal batch and freshness. |
| RCP_WATER_TREAT_01 | tag.material.fuel; tag.recipe.capability.water_treatment; tag.recipe.family.water_treatment; tag.recipe.input.untreated_water; tag.recipe.output.treated_water | Crafting validates work surface and treatment capability; Water authority validates safety; Economy/Storage commits the source-matched batch. |
| RCP_FOOD_PRESERVE_01 | tag.material.fuel; tag.recipe.capability.food_processing; tag.recipe.family.food_preservation; tag.recipe.input.fresh_produce; tag.recipe.output.preserved_food | Crafting validates preservation process; Economy/Storage owns freshness/provenance and output custody. |
| RCP_TOOL_REPAIR_01 | tag.material.lubricant; tag.material.mechanical; tag.recipe.capability.general_repair; tag.recipe.family.general_tool_repair; tag.recipe.output.condition_band; tag.recipe.target.tool | Crafting validates exact supported tool item/condition; Inventory owns the target condition update. |
| RCP_WORKSHOP_REPAIR_01 | tag.material.electrical; tag.material.mechanical; tag.material.metal.component; tag.recipe.capability.workshop_repair; tag.recipe.family.workshop_device_repair; tag.recipe.output.diagnosed_fault_clear; tag.recipe.target.portable_utility_device | Crafting validates one exact diagnosed fault on a supported portable light/local communication device; Utility owns functional state. |
| RCP_WEAPON_MAINT_01 | tag.material.lubricant; tag.material.metal.component; tag.recipe.capability.weapon_maintenance; tag.recipe.family.weapon_maintenance; tag.recipe.output.condition_band; tag.recipe.target.weapon | Crafting validates recipe/station and Inventory condition; Combat retains weapon identity and behavior. |
| RCP_GEAR_REPAIR_01 | tag.material.fastener; tag.material.textile; tag.recipe.capability.textile_repair; tag.recipe.family.protective_gear_repair; tag.recipe.output.condition_band; tag.recipe.target.protective_gear | Crafting validates exact supported protective-gear item and textile/fastener compatibility; Inventory owns condition; Combat owns protection behavior. |
| RCP_SHELTER_BUILD_01 | tag.material.fastener; tag.material.wood.processed; tag.recipe.capability.basic_construction; tag.recipe.family.basic_shelter_construction; tag.recipe.output.module_instance; tag.recipe.target.construction_module | Crafting/Construction validates exact barrier-segment module, site/anchor, inputs and one-time module-instance claim; Building owns structural state. |
| RCP_COMPOST_PLOT_01 | tag.agriculture.soil_amendment; tag.recipe.capability.soil_preparation; tag.recipe.family.soil_compost_preparation; tag.recipe.output.plot_prepared_state; tag.recipe.target.agricultural_plot | Agriculture validates exact plot identity and commits prepared-for-next-cycle state; no item output or yield multiplier. |

**Canonical recipe-tag vocabulary — Proposed**
- Families: tag.recipe.family.food_preparation; tag.recipe.family.water_treatment; tag.recipe.family.food_preservation; tag.recipe.family.general_tool_repair; tag.recipe.family.workshop_device_repair; tag.recipe.family.weapon_maintenance; tag.recipe.family.protective_gear_repair; tag.recipe.family.basic_shelter_construction; tag.recipe.family.soil_compost_preparation.
- Capabilities: tag.recipe.capability.food_processing; tag.recipe.capability.water_treatment; tag.recipe.capability.general_repair; tag.recipe.capability.workshop_repair; tag.recipe.capability.weapon_maintenance; tag.recipe.capability.textile_repair; tag.recipe.capability.basic_construction; tag.recipe.capability.soil_preparation.
- Targets: tag.recipe.target.tool; tag.recipe.target.portable_utility_device; tag.recipe.target.weapon; tag.recipe.target.protective_gear; tag.recipe.target.construction_module; tag.recipe.target.agricultural_plot.
- Outputs: tag.recipe.output.prepared_meal; tag.recipe.output.treated_water; tag.recipe.output.preserved_food; tag.recipe.output.condition_band; tag.recipe.output.diagnosed_fault_clear; tag.recipe.output.module_instance; tag.recipe.output.plot_prepared_state.

**Acceptance and exclusions**
- Each of the nine recipe IDs must appear exactly once in the matrix. Every functional tag must be declared in this section or reused from the Item Catalog's canonical §6.15.1 vocabulary; no undeclared tag is valid.
- A recipe tag does not grant a tool, station, material, knowledge, skill, worker, site permission, target eligibility or output capacity. The exact recipe schema and §5.1 readiness/transaction gates remain authoritative.
- Vehicle repair remains Vehicle-owned and receives no generic recipe tag or tenth recipe. No ammunition manufacturing, medicine crafting, weapon manufacturing or additional construction recipe is introduced.
- The matrix is Proposed. Typed export, consumer-owner confirmation, static tag/reference validation and runtime compatibility/idempotency tests remain required.


### 4.2.4 Proposed typed input/output export contract

The companion `recipe_catalog_full_game_v1.proposed.json` export now represents all nine representative recipes with:
- `input_requirements[]` groups using explicit `REQUIRED`, `ALL`, `ONE_OF_BRANCHES` or `TARGET_PROFILE_DECLARED_SET` modes;
- per-item positive numeric quantities normalized to catalogued units: 0.5 kg food batches/packages, 0.5 L water bottles/batches, litres of fuel, 0.5 L lubricant containers, standard component packs/bundles, 0.5 kg fastener packs and 2 kg compost sacks;
- source-authored branch conditions and target-profile-driven subsystem selection only; no implicit substitutes;
- `output_spec` discriminated as `ITEM_BATCH`, `TARGET_EFFECT`, `MODULE_INSTANCE` or `TARGET_STATE_TRANSITION`, separating item output from a repair target or plot/module state change;
- unchanged source expressions and item-reference arrays for traceability.

**Normalized unit contract:**

| Item definition | One catalogued unit | Recipe quantity convention |
|---|---|---|
| `item.food.raw.ingredient`, `item.food.fresh.produce` | 0.50 kg batch | Whole batch units |
| `item.food.prepared.meal`, `item.food.preserved` | 0.50 kg package | Whole package units |
| `item.water.untreated`, `item.water.treated`, `item.water.safe.drink` | 0.50 L bottle/batch | Whole bottle/batch units |
| `item.material.fuel` | 1.00 L | Measured litres; fractional litre quantities allowed |
| `item.material.lubricant` | 0.50 L container | Fractional container units; 0.10 container = 0.05 L |
| `item.material.mechanical`, `item.material.metal.component` | 1.00 kg pack | Whole pack units |
| `item.material.electrical` | 0.50 kg pack | Whole pack units |
| `item.material.textile` | 1.00 kg bundle | Whole bundle units |
| `item.material.fastener` | 0.50 kg pack | Fractional pack units; 0.50 pack = 0.25 kg |
| `item.material.wood.processed` | 2.00 kg bundle | Whole bundle units |
| `item.agriculture.compost` | 2.00 kg sack | Whole sack units |

These units inherit the Proposed standard units in Item Catalog §6.12. They do not make the recipes Canon-approved or prove balance. Fractions are permitted only where this table explicitly allows them; no generic unit is interchangeable across item definitions.

**Validation boundary:** the focused checker now verifies typed input/output structure, positive quantities, unit presence, exact input/output item-reference parity, target-item references and the barrier module reference. Read-only structural validation has passed against the current JSON. The Python checker has not been run against a local checkout; transaction, reservation, save/restore, balance, station-instance and runtime behavior remain unvalidated.

**Acceptance rule:** a recipe row is content-complete only when every required §5 field is populated or explicitly N/A with rationale, all item/module/tool/station/capability references resolve to stable IDs and versions, all quantities use the standardized units, and its output/target transaction passes static and runtime idempotency tests. This crosswalk exposes the current nine-row field gaps; it does not close W4.2 by itself.


### 4.3 Vehicle repair ownership exception

Vehicle repair is a specialized action owned by VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md Section 8. It uses the same shared item IDs and atomic reservation/commit rules, but its time, condition gain, fault compatibility and recovery requirements are vehicle-specific. The generic RCP_TOOL_REPAIR_01, RCP_WORKSHOP_REPAIR_01 and other portable-item recipes do **not** repair vehicles and must not be applied to vehicle condition. Vehicle repair does not create new vehicle-part item IDs.


### 4.4 Condition profile and repair compatibility

- General/cutting/fastening/agricultural tools use RCP_TOOL_REPAIR_01; one completed order restores one condition band.
- Existing weapons use RCP_WEAPON_MAINT_01; firearm repair requires the workshop bench and relevant capability, melee repair may use hand/general work.
- Head/body protective gear uses RCP_GEAR_REPAIR_01 only when its item profile declares textile/fastener compatibility. Ordinary clothing, footwear and gloves have no baseline wear and are not repair targets in this recipe. A gear item without a valid repair profile does not silently consume generic materials; it remains non-repairable in the baseline until an explicit supported profile exists.
- Vehicle repair is excluded from all generic recipes and follows its own system-specific repair actions.
- Repair restores one band at most and resets that item's current-band wear counter. It cannot repair an item marked Unusable unless the item profile explicitly allows the selected repair method.



## 5. Recipe data contract

Every recipe should use a stable identifier and explicit, testable inputs.

Recommended fields:
- `recipe_id` — stable unique identifier;
- `definition_version` — positive integer scoped to `recipe_id`; immutable once referenced by a supported save. This is distinct from the recipe-record schema version, catalog/manifest revision, save-schema version and game build;
- display name and localization key;
- category and tags;
- output item/module and quantity;
- input resources, quantities, and accepted substitutes;
- required tool tags and minimum tool condition;
- required station or valid work location;
- required skill-domain ID and minimum proficiency band, if applicable; the domain ID and band are validated by Character/Progression. Internal competencies do not create separate sub-skill gates by default;
- required knowledge ID plus exact definition version, if applicable; knowledge prerequisites are recipient-held records, not merely a community report or physical manual;
- explicit unlock condition referencing the required knowledge definition/version, if any;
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
7. labor is available; any declared skill/knowledge prerequisite is checked against the named worker through Character/Progression, while physical condition, availability, access and tools are validated by their authoritative owners;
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

A work order records a stable `work_order_id`; the exact `recipe_id` plus `definition_version`; its domain-record schema version where applicable; owner, location, typed input/source references, reservations, labor assignment, start time, progress basis, interruptions, output destination, output-claim references and final transaction IDs. A recipe definition version is not interchangeable with a work-order record schema version or the catalog/manifest revision. Required skill-domain/knowledge references and the labor-assignment identity must be explicit when a recipe actually requires them; do not infer a hidden specialist check from the recipe name.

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

### 6.3 Worker capability and task-readiness gate — PROPOSED

Before input reservation and work start, the work-order owner must validate every assigned worker against the requirements declared by that recipe/job. Revalidate when work resumes, a worker is replaced, the location/facility changes, or a material prerequisite changes.

The readiness check consumes authoritative read-only results from the owning systems:
- Character/Progression: required skill/proficiency and character-held procedural knowledge, when explicitly required.
- Survival/Health: current injury, illness, fatigue and physical ability relevant to the task.
- Character/Social and Community/Faction: identity, location, availability, workload, assigned duties and willingness/authority where applicable.
- Inventory: required tools, custody and condition; Economy/Storage: material availability and reservations.
- Building/World: valid facility/site, supported capability and access; Time: valid work window and duration.

All required gates must pass. If a required check fails or cannot be resolved, the work order remains Draft/Blocked or Paused as appropriate; do not consume inputs or create output. The UI/reason record should identify the blocker and its owning system without exposing unexplained numeric modifiers.

If a worker becomes unavailable during execution, pause or invalidate according to the job's interruption policy. A replacement worker must independently pass the complete readiness check. Work-order progress remains with the work order only where its recipe/process explicitly permits handoff; the replacement does not inherit the former worker's skill, knowledge or learning progress.

Character skill and physical condition are separate inputs. Apply each effect once; do not double-count injury/fatigue as a second skill penalty. Do not require specialist checks for a basic recipe unless its definition explicitly declares that requirement. Never consume rare inputs through an undisclosed hidden skill check.

These are Proposed full-game gates. Exact skill thresholds, condition limits, handoff policy and numeric balance remain OPEN for recipe-level validation; MVP 0.1 unchanged.
## 7. Workstations and facilities

Workstations should be introduced only when they create a meaningful spatial or capability constraint.

The bounded full-game proposal uses three actual crafting workstation classes:
1. **General work surface** — simple assembly, basic tool/gear repair and low-complexity construction components.
2. **Workshop repair bench** — mechanical/electrical fault repair and higher-capability maintenance of supported existing utility devices.
3. **Food/water processing surface** — meal preparation, safe-water treatment and food preservation.

Hand work without a dedicated station remains valid for simple actions. A medical treatment location is a service location, not a crafting workstation. Agricultural plots and animal enclosures are production sites, not crafting stations. Power/utility installations are construction targets, not separate workstations.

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

### 7.1 Stable workstation and production-site class IDs — PROPOSED

The three workstation classes already defined in §7 receive stable versioned class IDs. These are facility/type references, not new carried items, building archetypes, construction modules or guaranteed placed stations.

| Stable class ID | Display/class | Supported recipe families | Required state and owner |
|---|---|---|---|
| station.class.general_work_surface.v1 | General work surface | General tool repair, melee weapon maintenance, protective gear repair, basic shelter components where a surface is used | World/Building owns exact placed station instance, access, capacity and condition; Crafting validates supported recipe tags |
| station.class.workshop_repair_bench.v1 | Workshop repair bench | Portable utility mechanical/electrical fault repair; firearm maintenance | Same; mechanical/electrical capability and input/output access must be authored on the placed instance |
| station.class.food_water_processing_surface.v1 | Food/water processing surface | Meal preparation, water treatment, food preservation | Same; water/food safety and stock remain owned by their respective domain systems |
| site.class.agricultural_plot.standard.v1 | Standard agricultural plot | Compost/soil preparation and Agriculture-owned crop actions | Agriculture owns plot/crop state; World/Building owns placement, access and physical suitability |

**Context aliases**
- work_context.hand_work.v1 is a valid non-station context for simple recipes explicitly allowing hand work; it is not a placed station and provides no additional capability by itself.
- work_context.valid_construction_site.v1 is a validated site context for a construction recipe; it does not replace placement, host, clearance, access or module-capacity checks.
- A class ID resolves to a concrete placed instance and revision before work starts. A class ID alone is not proof that a station exists, is accessible, has capacity or is operational.
- Station IDs are independent from building archetype IDs, building-local anchor keys, construction module IDs, recipe IDs and item IDs. No additional building archetype or construction module is created.

**Recipe-to-context resolution**

| Recipe ID | Accepted station/site class or context |
|---|---|
| RCP_FOOD_MEAL_01 | station.class.food_water_processing_surface.v1 |
| RCP_WATER_TREAT_01 | station.class.food_water_processing_surface.v1 |
| RCP_FOOD_PRESERVE_01 | station.class.food_water_processing_surface.v1 |
| RCP_TOOL_REPAIR_01 | work_context.hand_work.v1 OR station.class.general_work_surface.v1 |
| RCP_WORKSHOP_REPAIR_01 | station.class.workshop_repair_bench.v1 |
| RCP_WEAPON_MAINT_01 | Melee: work_context.hand_work.v1 OR station.class.general_work_surface.v1; firearm: station.class.workshop_repair_bench.v1 |
| RCP_GEAR_REPAIR_01 | work_context.hand_work.v1 OR station.class.general_work_surface.v1 |
| RCP_SHELTER_BUILD_01 | work_context.valid_construction_site.v1 OR station.class.general_work_surface.v1, plus all construction placement checks |
| RCP_COMPOST_PLOT_01 | site.class.agricultural_plot.standard.v1 |

These class IDs are Proposed authoring references. Exact placed instances, host/local keys, capacities, geometry, condition and production validation remain open.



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

Crafting does not define a separate condition scale. It consumes the authoritative condition model of the target entity:

- **Portable physical items:** use the four discrete per-instance bands defined in `ITEM_RESOURCE_CONTENT_CATALOG.md` §8.2: Serviceable → Worn → Damaged → Unusable. The Item Catalog owns the wear thresholds and shared item-condition profile.
- **Vehicle entities:** use the separate 0–100 condition index and five bands defined in `VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md` §7.2. Vehicle repair is specialized and is not routed through generic portable-item repair recipes.
- **Other world objects / structures:** use only the owning system's explicitly defined condition model. Do not inherit the portable-item or vehicle scale by default.

Crafting validates the target's existing condition profile and repair compatibility; it does not create a parallel durability value, a generic six-band scale, or new condition thresholds. Avoid condition simulation for objects whose degradation has no meaningful gameplay consequence.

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
- stable equipment definition identity resolved through the owning item catalog `item_id` for carried/equippable equipment; an optional `equipment_profile_id` identifies behavior metadata only and must not create a second physical item identity. A separate equipment ID is permitted only for a non-inventory world device with an explicitly declared owner and catalog.
- category, tags, and compatibility;
- weight;
- condition/degradation profile as static definition metadata; the live condition of each physical item instance is stored and mutated only by Inventory;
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

### 11.2.1 Bounded construction project-definition families — PROPOSED

A project definition describes the kind of construction job; a construction_project_id identifies one accepted project instance; a work_order_id identifies the labor/execution record. They are separate identities.

| Proposed project definition ID | Job family | Scope boundary |
|---|---|---|
| construction.project.def.site.clearance | Site cleanup/clearance | Remove bounded clutter/obstructions; does not create a new building or recover untracked stock. |
| construction.project.def.structure.repair | Structural repair | Repair a supported existing building/structure; does not restore a destroyed/retired identity automatically. |
| construction.project.def.module.installation | Module installation | Place one approved module definition at a valid authored anchor/site; output claim commits once. |
| construction.project.def.access.control | Access-control work | Install/repair an approved gate, barrier or access component against an existing portal/site. |
| construction.project.def.outpost.establishment | Outpost establishment | Prepare a valid existing site with a bounded set of modules; not a new building archetype or miniature settlement simulator. |

These five project definitions are job templates, not mandatory progression tiers. A project may be unavailable when its site, owner permission, labor, materials or prerequisite capability does not exist.

### 11.2.2 Bounded functional construction-module roster — PROPOSED

The initial full-game proposal is limited to twelve functional module definitions. They are addable capability components for an existing approved building or valid site, not additional building archetypes. Exact geometry, footprint, capacities, costs, labor, build times and durability remain balance/content-validation deliverables and are not implied by the IDs.

| Proposed module definition ID | Construction class | Capability / authoritative owner boundary |
|---|---|---|
| construction.module.def.shelter.sleeping_area | Shelter/living capacity | Adds a bounded sleeping-area capability. Building/World owns slot capacity and stable slot IDs; Community owns person-to-slot assignment. |
| construction.module.def.storage.shelving | Storage/organization | Adds physical storage capacity. Economy/Storage owns site stock, reservations and stock ledger; no duplicate Inventory ledger. |
| construction.module.def.utility.water_storage | Utility | Adds a bounded water-storage capability. Economy/Storage owns quantity and batch; water safety remains with its declared water/health authority. |
| construction.module.def.utility.water_treatment | Utility | Provides the safe-treatment capability for a supported water-treatment process; requires a separate valid food/water processing work surface, inputs and output claim. No automatic conversion of untreated stock. |
| construction.module.def.medical.treatment_station | Work/service facility | Enables only the treatment capabilities supported by a qualified caregiver and Survival/Health rules; it does not create a doctor or cure infection outside the approved treatment rules. |
| construction.module.def.workshop.workbench | Work/production facility | Enables compatible repair/crafting recipes; Crafting owns recipe/work-order execution and output claims. |
| construction.module.def.food.processing_station | Food production | Provides the food/water processing work surface for supported meal/preservation jobs; RCP_WATER_TREAT_01 additionally requires the separate water-treatment capability. Agriculture owns process state and Economy/Storage owns resulting batch/freshness. |
| construction.module.def.agriculture.garden_plot | Food production | Adds a persistent plot; Agriculture owns plot identity, crop cycle and harvest provenance. |
| construction.module.def.husbandry.poultry_pen | Animal care | Supports the proposed poultry group only; Husbandry owns group state and egg output. No breeding or slaughter loop. |
| construction.module.def.defense.barrier_segment | Access/defense | Adds a bounded physical barrier; World/Building owns structural state. It reduces or redirects risk but never grants invulnerability. |
| construction.module.def.defense.reinforced_gate | Access control | Adds a reinforced access-control component to an existing portal; Building/Access owns the portal/door state and identity. |
| construction.module.def.defense.observation_point | Defense/observation | Provides a defined sightline/observation capability; does not create a security faction, guaranteed patrol or separate security building. |

**Non-goals:** no freeform voxel construction, arbitrary multi-floor player-built buildings, power-grid simulator, automated turret tree, modular weapon factory, large settlement-city builder, animal breeding/slaughter chain or mandatory construction grind. A module cannot create a 19th building archetype, extra district, new community or unsupported survival meter.

### 11.2.3 Construction identity and placement limits — PROPOSED

- Each project references one of the five project definitions above with exact definition_version, plus the required site/world instance and any selected module definition/version.
- Each placed module has one world-scoped module_instance_id and one stable authored placement/anchor key. Repeated copies share a definition but never an instance ID.
- A module definition does not itself grant capacity or effect; its valid host/site, prerequisites, owner permission, materials, labor and supported capability must all validate.
- Relocation, repair, damage, decommission and destruction preserve provenance and do not recycle the old instance ID. If relocation is supported, the same logical module retains its identity and records a new location; if destroyed, a replacement is a new instance.
- A missing required module definition or anchor fails closed before material mutation. Optional visual variants may be skipped under a deterministic presentation fallback.
- All IDs and module choices in this subsection remain Proposed. No save schema, migration, MVP construction feature or final geometry is approved.

### 11.2.4 Construction module content-readiness gate — PROPOSED DESIGN PROFILES AUTHORED

The twelve module IDs remain the bounded functional roster. This gate distinguishes a complete **module definition** from a **placed world instance**; neither state implies approval or implementation.

A module definition must specify:
- stable module ID and definition version;
- functional capability and owner-system effect;
- nominal footprint and capacity/effect unit;
- installation inputs using existing Item Catalog IDs and standardized units;
- one-worker installation duration and initial integrity;
- candidate host/anchor requirement and compatibility constraints;
- operating inputs, permissions and prerequisites;
- diagnosed repair profile, decommission and salvage disposition;
- output-claim, material-consumption and cancellation/interruption ownership.

**Current design evidence:** Crafting §11.2.8 now provides proposed installation profiles for all twelve modules, including nominal footprint, capability/capacity, material inputs, one-worker duration, initial integrity and host requirement. Crafting §11.2.10 provides one diagnosed repair profile/fault set per module. Building Catalog §§18.9–18.12 and Crafting §11.2.9 provide the proposed host, stable local-key, graph/portal and module-binding contracts. The machine-readable construction-module and building-graph/anchor exports preserve those definitions.

**Remaining distinction:** exact placed transforms, final geometry, collision/clearance measurements, authored site-instance IDs and blockout evidence are level-production artifacts. They are not to be fabricated in the GDD or represented as completed merely because a nominal profile or candidate anchor exists. The design contract must say what is required and which owner supplies it; physical evidence is a later production gate.

**Husbandry host compatibility — Proposed resolution, no module expansion:** `construction.module.def.husbandry.poultry_pen` remains poultry-only. Agriculture §8.3.1 defines the initial goat host as an explicitly authored, goat-compatible enclosure zone inside a placed `building.def.outskirts.small_farmstead`. Building Catalog §10.8 specifies `fixture.husbandry.goat_enclosure` as a stable building-local host key, with capacity for one standard goat group and required containment/shelter/access. World/Building owns that host zone; Agriculture owns the animal group and production state. This uses the existing farmstead archetype and adds no thirteenth module, barn or compound. If no compatible zone is authored, a goat group cannot be assigned. Exact placed geometry remains a level-production concern. A future player-built goat enclosure would require a separate reviewed scope proposal.

These definitions remain Proposed and do not alter the twelve-module roster or MVP 0.1. Product-level module behavior and installation profiles are authored; exact physical placement evidence remains separate from GDD design coverage.

### 11.2.5 Module-by-module content-definition register — PROPOSED

This register reports the current design-definition state for the unchanged twelve-module roster. It supersedes the earlier "all fields OPEN" readiness snapshot; the current detailed installation values live in §11.2.8, repair profiles in §11.2.10 and host/anchor candidate bindings in §11.2.9.

| Module definition | Proposed definition profile | Host / placement contract | Remaining non-GDD evidence |
|---|---|---|---|
| `construction.module.def.shelter.sleeping_area` | §11.2.8: +2 authored sleeping slots, nominal footprint, materials, duration, integrity; §11.2.10 repair profile | Existing eligible residential/shelter room; Building/World authors slot IDs; Community assigns occupants | Exact placed room/anchor geometry and measured clearance |
| `construction.module.def.storage.shelving` | §11.2.8: +40 kg storage capacity, category/access boundary, materials, duration, integrity; §11.2.10 repair profile | Existing storage room/site; Economy/Storage owns usable capacity and stock | Exact placed storage instance and validated access/clearance |
| `construction.module.def.utility.water_storage` | §11.2.8: +200 L contained capacity, source/access boundary, materials, duration, integrity; §11.2.10 repair profile | Eligible utility/farmstead/shelter anchor with a valid source; adds capacity, never water | Exact placed tank/source connection and containment geometry |
| `construction.module.def.utility.water_treatment` | §11.2.8: one treatment position, installation profile; recipe throughput is 2.0 L / 20 min; §11.2.10 repair profile | Valid untreated-water source plus separate processing work surface and treatment capability | Exact placed host/anchor and source connection |
| `construction.module.def.medical.treatment_station` | §11.2.8: one concurrent treatment-job position, materials, duration, integrity; §11.2.10 repair profile | Existing treatment room; caregiver, supplies and Treatment Coordinator remain mandatory | Exact placed fixture and service-area clearance |
| `construction.module.def.workshop.workbench` | §11.2.8: one concurrent compatible work order, capability tags, materials, duration, integrity; §11.2.10 repair profile | Existing workshop/garage worksite with tool access and output clearance | Exact placed bench instance and work envelope |
| `construction.module.def.food.processing_station` | §11.2.8: one concurrent supported processing job, materials, duration, integrity; §11.2.10 repair profile | Existing kitchen/processing surface; recipe and safe-water requirements remain external | Exact placed surface, source and output-clearance evidence |
| `construction.module.def.agriculture.garden_plot` | §11.2.8: one standard plot, farmstead cap of two plot-equivalents, materials, duration, integrity; §11.2.10 repair profile | Suitable outdoor soil/site anchor; Agriculture owns plot/crop cycle | Exact placed plot geometry and soil/site evidence |
| `construction.module.def.husbandry.poultry_pen` | §11.2.8: one poultry group (4–6 birds), materials, duration, integrity; §11.2.10 repair profile | Farmstead poultry anchor; poultry-only | Exact placed containment geometry and care/access clearance |
| `construction.module.def.defense.barrier_segment` | §11.2.8: one perimeter segment, materials, duration, integrity; §11.2.10 repair profile | Host-polymorphic authored perimeter/structural segment; cannot obstruct required egress | Exact selected host segment and measured route/egress clearance |
| `construction.module.def.defense.reinforced_gate` | §11.2.8: reinforces an existing compatible portal, materials, duration, integrity; §11.2.10 repair profile | Attaches to an existing Portal; never creates a new portal | Exact selected portal instance and measured opening/egress clearance |
| `construction.module.def.defense.observation_point` | §11.2.8: one authored observation position, materials, duration, integrity; §11.2.10 repair profile | Authored stable site/anchor with a real sightline and safe access | Exact placed viewpoint and sightline/egress evidence |

**Cross-module invariants:** no module creates a building archetype, community, staff member, resource stock or unsupported service. Capacity is a capability limit, not a grant of stock or occupants. Installation, operation, repair and decommission are distinct owner transactions. Exact placed geometry and measurements remain outside this design-definition register.

### 11.2.6 Module-to-building host candidate crosswalk — PROPOSED

> **Current-source note:** This section preserves the earlier broad candidate-host map for traceability. The more specific proposed host/local-key/graph/portal bindings in §11.2.9 and the versioned building-graph/module-anchor export are the current design references. A candidate remains non-instantiated until an authored world placement exists; this section does not establish coordinates or physical geometry.

This is a candidate compatibility map against the finite 18-archetype roster, not a placement authorization. A candidate host is valid only after its actual level brief authors a compatible room/portal/fixture anchor and the module's own prerequisites pass. Archetypes not listed below have no implied module compatibility.

| Module | Candidate building/site hosts | Evidence / current limit |
|---|---|---|
| `shelter.sleeping_area` | `building.def.residential.community_shelter`; possibly `building.def.residential.small_apartment_block` | Community shelter is the strongest role fit; apartment block is roster-only candidate. Neither has an authored module anchor/capacity profile yet. |
| `storage.shelving` | `building.def.industrial.warehouse_storage`, `building.def.industrial.main_workshop`, `building.def.outskirts.small_farmstead` | Warehouse/workshop/farmstead are functional candidates; exact storage-room fixture keys, category capacity and access remain un-authored. |
| `utility.water_storage` | `building.def.industrial.municipal_utility`, `building.def.outskirts.small_farmstead`, `building.def.residential.community_shelter` | Candidate only where a valid physical source, access and safe structural anchor exist. The module adds capacity, never water. |
| `utility.water_treatment` | `building.def.industrial.municipal_utility`; conditionally `building.def.outskirts.small_farmstead` | Municipal utility is the primary candidate. Farmstead requires an explicitly authored processing surface and valid source/quality. RCP_WATER_TREAT_01 is a process recipe, not install permission. |
| `medical.treatment_station` | `building.def.medical.small_center` | Strong role match and existing clinic brief with treatment-room grammar; exact fixture anchor, staffing and service capacity remain open. |
| `workshop.workbench` | `building.def.industrial.main_workshop`, `building.def.industrial.garage_vehicle_repair` | Main workshop has an existing level brief; garage/vehicle-repair is roster-only and needs its own host/anchor brief. |
| `food.processing_station` | `building.def.outskirts.small_farmstead`; conditionally `building.def.residential.community_shelter` | Farmstead brief provides a kitchen candidate; community shelter requires an authored communal food-processing surface. Neither implies installation or guaranteed inputs. |
| `agriculture.garden_plot` | `building.def.outskirts.small_farmstead` | Farmstead brief §10.8 proposes primary/secondary garden fixture anchors; one standard plot per module instance, maximum two plot-equivalents in this archetype. |
| `husbandry.poultry_pen` | `building.def.outskirts.small_farmstead` | Farmstead brief §10.8 proposes a poultry-pen anchor; one standard poultry group only. Exact containment/footprint/install profile remains open. |
| `defense.barrier_segment` | Any existing site with an explicitly authored valid perimeter/structural anchor | No building archetype is automatically compatible. Structural support, pathing and access impact must validate. |
| `defense.reinforced_gate` | Any existing building/site with a compatible authored portal | Must attach to an existing portal identity; cannot create a new building entrance or duplicate portal/door state. |
| `defense.observation_point` | `building.def.security.small_watch_post`; proposed anchor `fixture.observation.primary` in Building Catalog §10.6 | The retained legacy checkpoint brief now maps only to the optional Tier C watch-post archetype. The anchor is usable only with validated sightline and safe access; the module is not pre-installed. No patrol/security faction is created. |

**Host eligibility rule:** if an archetype has no listed candidate host, or its required level brief/anchor is absent, module placement is unavailable there. A room label, building name, visual resemblance or nearby open ground is not proof of compatibility. Candidate mappings remain Proposed until the level designer supplies the actual host instance, local key, geometry, capacity and navigation/egress validation.

### 11.2.7 Module prerequisites and operating-dependency crosswalk — PROPOSED

This section separates **installation** from **operation**. The operating inputs below do not define construction cost, install time or labor. Proposed module-specific installation profiles for all twelve definitions are provided in §11.2.8; the operating inputs below remain separately owned and must not be mistaken for installation costs.

| Module / host feature | Required operating dependencies | Output boundary / no-free-effect rule |
|---|---|---|
| `shelter.sleeping_area` | Valid building room/anchor; Building/World-authored slot capacity; Community permission and assignment | Adds only the declared sleeping-area/slot capability; Building/World authors the slot IDs and capacity. Does not create occupants, community membership or supply stock. |
| `storage.shelving` | Valid storage host, access permissions and declared category/capacity profile | Adds only storage capacity/organization. Does not create items, stock or extra inventory. |
| `utility.water_storage` | Valid authored source or delivered/captured-water transaction; compatible site anchor; Economy/Storage reservation/custody | Adds capacity only. It never creates or replenishes water and does not make water potable. |
| `utility.water_treatment` | Valid untreated-water stock, a separate food/water processing work surface, fuel and authoritative treatment/safety validation | Provides the safe-treatment capability required by RCP_WATER_TREAT_01; it is not itself the work surface. The recipe uses 4 untreated 0.5 L units (2.0 L total) + 0.25 L fuel → 4 treated 0.5 L bottles (2.0 L total) in 20 in-game minutes. No water is created and quality validation cannot be bypassed. |
| `medical.treatment_station` | Valid treatment location, qualified caregiver, Treatment Coordinator job, eligible patient/consent, required medical supplies and Survival/Health rules | Enables supported treatment capacity only. Does not create a doctor, medicine, diagnosis, guaranteed recovery or infection cure. |
| `workshop.workbench` | Compatible recipe/version, declared tool capability, materials, qualified labor, valid work order and output capacity | Enables only declared repair/crafting jobs. It does not create tools, parts, labor or outputs without committed inputs. |
| `food.processing_station` | Valid food/water processing work surface, supported recipe, safe/validated water where required, fuel/material inputs, qualified labor, valid work order and output capacity | Provides the work surface for RCP_FOOD_MEAL_01 and RCP_FOOD_PRESERVE_01. It can host RCP_WATER_TREAT_01 only when the separate `utility.water_treatment` safe-treatment capability is also present. Processing preserves or transforms declared inputs; it creates no net food/water. |
| `agriculture.garden_plot` | One seed batch per planting cycle; suitable season/site; scheduled labor; 250 L irrigation per active plot per rolling 7 in-game days before the defined rainfall offset; optional compost preparation via RCP_COMPOST_PLOT_01 | One module instance represents one standard plot. Crop output follows the bounded crop/cycle table and commits once through Agriculture/Economy; no seed return or yield beyond the defined maximum. |
| `husbandry.poultry_pen` | One standard poultry group (4–6 birds); 1 × 2 kg feed sack per valid 7-day interval; 2 L clean animal-care water/day; shelter/protection and one routine group-care task/day | Produces 3–5 six-egg cartons per valid 7-day interval only while ready; no breeding, slaughter, hidden replacement or output without critical inputs. |
| `defense.barrier_segment` | Valid structural/perimeter anchor; site permission and navigation/egress validation | Installation profile is defined in §11.2.8 (2 processed-wood bundles + 1 fastener pack; 120 in-game minutes). Reduces/redirects risk only; never grants invulnerability. |
| `defense.reinforced_gate` | Existing compatible portal, access authority, clear opening/egress and structural support | Changes the existing portal's access-control capability; does not create a new portal, duplicate door identity or create a security faction. Installation profile is defined in §11.2.8; exact placed portal/viewpoint geometry remains a level-production gate. |
| `defense.observation_point` | Existing validated sightline anchor, safe access/egress and a real observer/knowledge source if staffed observation is claimed | Provides only the authored sightline/observation capability. It does not create patrols, guards, faction intelligence or global omniscience. Its proposed installation profile is defined in §11.2.8; exact placed viewpoint/sightline evidence remains a level-production gate. |

**Adjacent farmstead host, not a module:** the goat group uses the authored `fixture.husbandry.goat_enclosure` proposed in Building Catalog §10.8. It supports one standard goat group (two goats) only when the host exists and validates. Operation requires 2 × 2 kg feed sacks per valid 7-day interval, 8 L clean animal-care water/day, routine group care and the existing shelter/access requirements; output is 3–5 one-litre milk containers per valid 7-day interval only while production-ready. This host feature is not a thirteenth module and has no invented installation recipe.

**Conservation rule:** module installation, operating consumption, service capacity and produced output are separate owner transactions. No module may silently create stock, occupants, labor, water, food, treatment outcomes, route access or security staffing. All quantities and claims remain Proposed and require balance/runtime validation.

### 11.2.8 Proposed module installation profiles — PROPOSED / NOT APPROVED

This is a first quantitative content pass for the twelve existing module definitions. It fills the previously missing installation fields without creating a thirteenth module or changing any building archetype. All values are candidate balance data for blockout and economy review, not Canon or implementation-ready values.

**Shared measurement contract**
- Footprints are nominal clear-space dimensions in metres, not a claim that every candidate host has that space. The level brief must author an exact local anchor and verify collision, navigation, access and egress.
- Material quantities are Economy/Storage site-stock units using existing Item Catalog IDs: processed-wood bundles, metal-component units, fastener packs and textile units. They are not new item IDs and are not free construction outputs.
- Work duration is in-game minutes for one qualified worker under normal safe conditions. No extra-worker speed bonus is assumed until the work-order system defines and tests one.
- Module integrity is a proposed 0–100 owner value with shared bands: Sound 80–100; Worn 50–79; Damaged 25–49; Unsafe 1–24; Unusable 0. It is not a second building-integrity writer. World/Building owns structural integrity; module owner owns module-specific integrity only.
- Decommission salvage is available only when a valid dismantle work order completes and the module is not destroyed: recover 50% of processed-wood bundles and metal-component units (round down), 0% of fasteners/textile; at Damaged or worse, recover 25% of wood/metal (round down); at Unusable, recover nothing. Salvage is a new output transaction, never an automatic refund.
- Installation commits materials only after host, anchor, access, capacity and work-order validation. Cancellation before work begins releases reservations; after work begins, consumed labor/material treatment follows the declared work-order recovery policy.

| Module ID | Nominal footprint | Proposed capacity / capability | Proposed installation inputs | One-worker duration | Initial integrity | Host / anchor requirement |
|---|---:|---|---|---:|---:|---|
| construction.module.def.shelter.sleeping_area | 2.0 × 2.0 m | +2 authored sleeping slots; Building/World creates the two slot IDs and Community assigns people | 4 processed-wood bundles + 1 textile unit + 1 fastener pack | 240 min | 80 | Existing eligible residential/shelter room; exact room-local anchor and egress path |
| construction.module.def.storage.shelving | 2.0 × 1.0 m | +40 kg declared storage capacity; category/access limits remain Economy-owned | 2 processed-wood bundles + 1 fastener pack | 90 min | 70 | Existing storage room/site; capacity and access profile authored before placement |
| construction.module.def.utility.water_storage | 2.0 × 2.0 m | +200 L contained capacity; no water creation or quality change | 4 processed-wood bundles + 2 metal-component units + 2 fastener packs | 300 min | 80 | Valid utility/farmstead/shelter anchor with source access, containment and structural support |
| construction.module.def.utility.water_treatment | 2.0 × 1.5 m | One treatment work position; supports RCP_WATER_TREAT_01 only at its declared 2 L / 20 min batch | 2 processed-wood bundles + 3 metal-component units + 2 fastener packs | 300 min | 75 | Valid untreated-water source and separate supported processing worksite; quality authority remains external |
| construction.module.def.medical.treatment_station | 2.0 × 1.5 m | One concurrent treatment-job position; no staff or outcome creation | 2 processed-wood bundles + 3 metal-component units + 2 textile units + 2 fastener packs | 240 min | 75 | Existing medical/treatment room; qualified caregiver, supplies and Treatment Coordinator remain mandatory |
| construction.module.def.workshop.workbench | 2.0 × 1.0 m | One concurrent compatible work order; capability tags declared by Crafting | 3 processed-wood bundles + 2 metal-component units + 2 fastener packs | 180 min | 80 | Existing workshop/garage worksite with valid tool access and output clearance |
| construction.module.def.food.processing_station | 2.0 × 2.0 m | One concurrent supported food/water processing job; no extra throughput beyond recipe contract | 3 processed-wood bundles + 2 metal-component units + 2 fastener packs | 240 min | 75 | Existing kitchen/processing surface; safe water, recipe inputs and destination capacity validate |
| construction.module.def.agriculture.garden_plot | 2.0 × 2.0 m | One standard crop plot; farmstead cap remains two plot-equivalents | 2 raw-wood bundles + 1 fastener pack | 90 min | 50 | Suitable outdoor soil/site anchor; planting, irrigation and crop cycle remain Agriculture-owned |
| construction.module.def.husbandry.poultry_pen | 3.0 × 2.0 m | One poultry group of 4–6 birds; poultry only | 3 processed-wood bundles + 1 textile unit + 2 fastener packs | 240 min | 65 | Farmstead poultry anchor with containment, shelter, access and care clearance |
| construction.module.def.defense.barrier_segment | 2.0 × 0.5 m | One perimeter segment; risk reduction/route shaping only | 2 processed-wood bundles + 1 fastener pack | 120 min | 70 | Valid structural/perimeter anchor; preserve a required walkable/egress route |
| construction.module.def.defense.reinforced_gate | 2.0 × 1.0 m | One existing portal receives reinforced access-control capability; no new portal | 3 processed-wood bundles + 2 metal-component units + 3 fastener packs | 240 min | 85 | One existing compatible portal with clearance, support and access authority |
| construction.module.def.defense.observation_point | 2.0 × 2.0 m | One safe observation position; sightline is authored by the level brief; no automatic observer/patrol | 4 processed-wood bundles + 2 metal-component units + 2 fastener packs | 240 min | 75 | Authored stable site/anchor with validated sightline, safe access and egress |

**Repair and maintenance baseline**
- Module integrity is reduced only by a named causal event (impact, weather exposure where supported, structural stress or explicit wear rule); it does not decay per frame or through an unbounded global timer.
- At integrity 49 or below, the UI marks the module Damaged and exposes a repair assessment. At 24 or below, the module is Unsafe and its capability is suspended unless the owner explicitly defines a safe degraded mode. At 0, it is Unusable and provides no capacity/effect.
- Repair uses a module-specific diagnosed fault and a Crafting work order; the proposed fault set, repair inputs and work duration for each of the twelve modules are defined in §11.2.10. A repair can commit only when its declared target fault and required inputs are present; no generic percentage-of-installation-cost rule is inferred.
- No recurring upkeep is charged by default. A module receives an operating input only where its owner system already defines one (for example water treatment, irrigation, animal feed/care). Installation and operation remain separate.

**Cross-domain constraints**
- The +2 sleeping slots are authored by World/Building and assigned by Community; no module may exceed the 28-slot proposed community planning envelope without a separate reviewed capacity decision.
- Storage capacity is a capacity limit, not a stock grant. Water storage capacity is empty until a valid Economy/Storage source transfer fills it.
- Water-treatment capability does not guarantee clean water; each output must pass the water-safety authority and the existing recipe transaction.
- Treatment station and workbench capacity are concurrent job positions, not additional staff, skill or guaranteed completion.
- Garden and poultry modules do not alter the existing crop yield, animal output, water/feed, 8 FDSU local stock cap or 2-day human-safe-water reserve.
- Barrier/gate/observation modules cannot create invulnerability, block required exits, create a security faction, spawn guards or reveal information beyond a real observer's sightline.

**Open validation:** level blockout must validate every exact host anchor and footprint; Economy must test material availability and salvage rounding; Community/Health/Crafting/Agriculture must validate the capacity/effect boundaries; simulation must test damage/repair/decommission and no-duplicate output. The values above remain Proposed until those reviews and Product Owner disposition. This table is a content baseline, not proof of balance or runtime implementation.

### 11.2.9 Module host and local-anchor resolution — PROPOSED

BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md §§18.9 and 18.12 are the controlling candidate host/local-anchor and room/portal graph-binding registries for all twelve modules; §18.11 supplies the referenced semantic graph IDs and local room/portal keys. The module definition must reference the exact host building definition/version, placed building instance, local anchor key and module definition/version. The farmstead garden/poultry/goat anchors in Building Catalog §10.8 remain authoritative and are not duplicated or renamed.

The placement resolver must validate the tuple before material reservation:
1. Host archetype is in the module's §18.9 candidate set and the exact building instance exists in the current world.
2. The building definition/version exposes the required local key in the exact graph revision; the module-to-room/portal/site binding resolves under Building Catalog §18.12 and the declared anchor kind/room/site context.
3. The anchor is not occupied by an incompatible module/fixture and has the module's full nominal footprint plus authored clearance.
4. Collision, navigation, structural support, portal/access and safe egress checks pass.
5. The owner capability and all operating prerequisites are valid for the proposed installation state.
6. The site permission and construction work order are accepted by their authoritative owners.

A candidate host is not automatically eligible. If the key, host version, geometry, capacity or required clearance is absent, placement is blocked before any stock reservation or labor commitment. The resolver must return a stable rejection reason (wrong host, missing key, occupied anchor, insufficient footprint, collision, navigation/egress, structural support, permission, missing capability or unavailable input); it must not silently snap to a nearby anchor or substitute another building.

The host tuple includes the exact building definition/version, building instance, graph ID/version, room/portal/site local key, fixture anchor and module definition/version. The tuple and placement result are persisted by Construction/Building with a stable module_instance_id and transaction reference. World/Building remains authoritative for building identity and structural deltas; Construction/Building owns module placement/operational state; Economy/Storage owns consumed material stock; Inventory owns any physically carried material. A module relocation is an explicit transaction, not a transform edit that loses provenance.

**Boundary:** this closes the semantic host/anchor resolver contract only. The actual anchors and geometry still require per-building level briefs, blockout, collision/navigation and save/restore validation. All values remain Proposed and full-game only.

### 11.2.10 Module-specific diagnosed repair profiles — PROPOSED

This table closes the design-level repair-definition gap for the twelve existing construction modules. These are module-maintenance work-order profiles, not additional physical item definitions, building archetypes, generic recipe rows or automatic repair actions. Each profile is versioned and bound to one module definition; only the exact diagnosed fault may be repaired.

**Shared repair contract**
- A module repair order requires a stable module_instance_id, exact module definition/version, one supported fault_id, a successful diagnosis record, a valid host/anchor state, one eligible worker, a compatible repair capability/station, reserved inputs and a valid output/repair claim.
- Each successful order restores at most one module-integrity band: Unusable → Unsafe, Unsafe → Damaged, Damaged → Worn, or Worn → Sound. It never jumps multiple bands, raises integrity above 100, repairs a destroyed module, or changes the host building's structural integrity.
- Repair is blocked when the fault is unknown, not listed for the module, not currently present, structurally unsupported, or requires replacement of the entire module. A fault-clear event and integrity update commit atomically and exactly once.
- Materials and time below are Proposed baseline values, in existing Item Catalog units. No new item ID is introduced. Materials are consumed only at the first irreversible repair step; cancellation before that step releases all reservations, while cancellation afterward follows the shared work-order consumed/unconsumed rule.
- One qualified worker performs the listed duration. A required carried hand tool follows the shared condition rule: Serviceable/Worn allowed, Damaged adds +25% duration, Unusable blocks. A station-provided capability does not imply a carried tool.
- Repair does not restore operating inputs, water/food stock, treatment supplies, animal groups, crop cycles, staff, occupants or service output. Operating systems resume only after their own readiness checks pass.
- Module repair is distinct from RCP_TOOL_REPAIR_01, RCP_WORKSHOP_REPAIR_01 and RCP_SHELTER_BUILD_01. Those generic recipes do not repair construction-module instances. Vehicle repair remains exclusively Vehicle-owned.

| Module definition | Stable repair-profile ID / version | Diagnosed fault IDs (bounded examples) | Repair inputs (existing Item Catalog IDs) | Work duration | Required capability / context | Repair result and exclusion |
|---|---|---|---|---:|---|---|
| construction.module.def.shelter.sleeping_area | construction.module.repair.def.shelter.sleeping_area.v1 | fault.module.sleeping_area.frame_joint; fault.module.sleeping_area.bed_support | 1 processed-wood bundle + 1 fastener pack | 90 min | General hand-work; item.tool.hand.general | Restores one integrity band and clears one selected frame/support fault; does not create or reassign sleeping slots. |
| construction.module.def.storage.shelving | construction.module.repair.def.storage.shelving.v1 | fault.module.shelving.anchor_joint; fault.module.shelving.load_bearing | 1 processed-wood bundle + 1 fastener pack | 60 min | General hand-work; item.tool.hand.general | Restores one band and clears one selected joint/load-bearing fault; capacity remains at the authored cap and stock is unchanged. |
| construction.module.def.utility.water_storage | construction.module.repair.def.utility.water_storage.v1 | fault.module.water_storage.container_leak; fault.module.water_storage.support_frame | 1 processed-wood bundle + 1 metal-component pack + 1 fastener pack | 120 min | Workshop repair bench; mechanical capability | Restores one band and clears one leak/frame fault; does not create water or certify potability. |
| construction.module.def.utility.water_treatment | construction.module.repair.def.utility.water_treatment.v1 | fault.module.water_treatment.housing; fault.module.water_treatment.mechanical_feed | 1 metal-component pack + 1 mechanical-component pack | 120 min | Workshop repair bench; mechanical capability | Restores one band and clears one housing/feed fault; treatment remains disabled until Water authority validates safety capability. |
| construction.module.def.medical.treatment_station | construction.module.repair.def.medical.treatment_station.v1 | fault.module.medical_station.fixture_mount; fault.module.medical_station.surface_integrity | 1 processed-wood bundle + 1 textile bundle + 1 fastener pack | 90 min | General hand-work; item.tool.hand.general | Restores one band and clears one fixture/surface fault; does not create sterile status, staff, medicine or treatment eligibility. |
| construction.module.def.workshop.workbench | construction.module.repair.def.workshop.workbench.v1 | fault.module.workbench.frame_warp; fault.module.workbench.clamp_mount | 1 processed-wood bundle + 1 metal-component pack + 1 fastener pack | 120 min | Workshop repair bench; mechanical capability | Restores one band and clears one frame/clamp fault; compatible recipe tags and concurrent capacity remain unchanged. |
| construction.module.def.food.processing_station | construction.module.repair.def.food.processing_station.v1 | fault.module.food_station.surface_damage; fault.module.food_station.drive_mount | 1 processed-wood bundle + 1 metal-component pack + 1 fastener pack | 120 min | Workshop repair bench; mechanical capability | Restores one band and clears one surface/drive-mount fault; no food/water is processed by repair and safe-water validation remains mandatory. |
| construction.module.def.agriculture.garden_plot | construction.module.repair.def.agriculture.garden_plot.v1 | fault.module.garden_plot.bed_frame; fault.module.garden_plot.edge_containment | 1 raw-wood bundle + 1 fastener pack | 60 min | General hand-work; item.tool.hand.general | Restores one band and clears one bed/edge fault; does not prepare soil, plant seeds, irrigate or change yield. |
| construction.module.def.husbandry.poultry_pen | construction.module.repair.def.husbandry.poultry_pen.v1 | fault.module.poultry_pen.fence_break; fault.module.poultry_pen.shelter_joint | 1 processed-wood bundle + 1 textile bundle + 1 fastener pack | 90 min | General hand-work; item.tool.hand.general | Restores one band and clears one containment/shelter fault; animals remain subject to Husbandry safety and care checks; no animal is spawned or restored. |
| construction.module.def.defense.barrier_segment | construction.module.repair.def.defense.barrier_segment.v1 | fault.module.barrier_segment.post_joint; fault.module.barrier_segment.panel_break | 1 processed-wood bundle + 1 fastener pack | 60 min | General hand-work; item.tool.hand.general | Restores one band and clears one post/panel fault; does not grant invulnerability or close a required route. |
| construction.module.def.defense.reinforced_gate | construction.module.repair.def.defense.reinforced_gate.v1 | fault.module.reinforced_gate.hinge_mount; fault.module.reinforced_gate.latch_mechanism | 1 metal-component pack + 1 mechanical-component pack + 1 fastener pack | 120 min | Workshop repair bench; mechanical capability | Restores one band and clears one hinge/latch fault on the same existing portal; does not create a portal or change access authority. |
| construction.module.def.defense.observation_point | construction.module.repair.def.defense.observation_point.v1 | fault.module.observation_point.platform_joint; fault.module.observation_point.access_rail | 1 processed-wood bundle + 1 metal-component pack + 1 fastener pack | 120 min | General hand-work; item.tool.hand.general | Restores one band and clears one platform/rail fault; sightline remains authored and no observer/patrol/intelligence is created. |

**Fault identity and persistence**
- fault_id is a stable typed identifier scoped to the module-repair fault namespace; it is not a physical inventory item or a free-form diagnosis string.
- Diagnosis records capture module_instance_id, module definition/version, fault_id, source event/evidence reference, diagnosis world-time, diagnosing actor/system and status. A repair order references the exact diagnosis record and cannot target a different fault by label similarity.
- One active repair order per module instance is allowed in this baseline. Concurrent or queued multi-fault repair requires a separately reviewed scheduling rule; it cannot double-reserve inputs or apply two integrity-band gains to one completion.
- Successful completion writes one repair transaction ID, consumes the declared inputs once, clears only the diagnosed fault, updates module integrity once and preserves the module instance/host identity. Duplicate completion or save/restore replay is idempotent.
- If the host building is destroyed, anchor becomes invalid, access/egress is blocked, or the module is removed, repair is rejected or paused under the shared work-order interruption contract. Repair cannot resurrect a destroyed host or orphaned module.
- The repair-profile ID/version, supported fault IDs, input references, duration, required capability and transaction reference are part of the module's persistent content identity. No new save-schema version or migration is implied by this Proposed content contract.

**Validation and approval gates**
- Static validation: all 12 module definitions map to exactly one repair-profile ID/version; every fault ID is unique; every material/tool/station reference resolves; quantities use the catalog unit contract; no generic recipe is incorrectly assigned as module repair.
- Scenario validation: each fault can be diagnosed, repaired once, replayed idempotently, interrupted before/after irreversible work, and blocked under invalid host/anchor, missing inputs, Unusable tool, destroyed host and duplicate work-order conditions.
- Domain review: Building/World validates host structure and access; Economy validates material quantities and reservation/salvage; Crafting validates work-order behavior; each capability owner validates that repair does not create service state or resources.
- All IDs, costs, times and fault examples remain Proposed pending Product Owner review and balance/implementation tests. The section closes the design-level module repair-profile definition gap only; it does not claim placed geometry, diagnosis UI, repair assets, runtime behavior or approved balance.

### 11.2.11 Proposed machine-readable construction-module export

The companion `construction_module_catalog_full_game_v1.proposed.json` contains exactly the twelve module definitions from §11.2.2 and carries the per-entry installation profile from §11.2.8 plus the versioned repair profile from §11.2.10.

Each record includes module ID/version/status, source construction class, nominal footprint in metres, source capability expression, typed capacity descriptor, installation material references/quantities/source units, one-worker installation duration, initial module integrity, host/anchor requirement, one repair-profile ID/version, bounded fault IDs, repair material references/quantities/source units, repair duration, required capability/context and repair result/exclusion.

**Evidence and quantity boundary**
- Footprints are Proposed clear-space targets only; no placed transforms, exact local anchors, collision/navigation, access/egress or target-hardware geometry are implied.
- Capacity descriptors retain the source owner semantics (slots, kg, L, work positions, groups, plots, segments, portals or observation positions). They do not create people, stock, throughput, plots, animals, portals or observers.
- Material units preserve the source table wording. They are not converted to physical mass/volume or interchangeable stack counts.
- Integrity, installation/repair duration, capacity and material costs remain Proposed balance/content data; salvage and repair behavior remain governed by §§11.2.8–11.2.10.
- The focused checker validates the twelve IDs, source construction classes, repair-profile/fault identity, positive footprint/capacity/duration fields and item references/quantities. Read-only comparison against the current JSON found all 12 records aligned with their source roster, installation table and repair table. The Python checker has not been run on a local checkout.

This export is a typed content handoff, not approval or runtime implementation. No thirteenth module, new item, new building archetype or MVP feature is added.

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

### 11.6 Construction project and module identity — PROPOSED

This section defines logical persistence identity for full-game construction; it does not freeze serialized field names, approve an ID namespace, or expand MVP 0.1.

- Each active construction effort has a stable world-scoped `construction_project_id`. It identifies one project lifecycle and is not derived from a site label, scene path, array index or display name.
- A project references the exact site/world instance and the authored project/module definition ID plus positive `definition_version` used when the project was accepted. That authored definition version is distinct from the construction-project record schema version, content catalog/manifest revision, save schema version and game build.
- Each placed result has a stable world-scoped `module_instance_id` and an exact module definition ID/version. Repeated modules may share a definition but never an instance identity. A module's identity survives save/load, relocation where supported, damage, repair and presentation rebuild; a destroyed/retired instance ID is not reassigned.
- Construction owns project lifecycle, placement validation and placed-module structural state. World/Building owns authoritative world/building identity and authored anchors; Economy/Storage owns site stock, material reservations and transfers; Inventory owns player-carried material custody; Crafting/Production owns work-order lifecycle and production output claims. These references coordinate one operation and do not create duplicate material quantities or module state.
- Required project/module references include the world/site owner, exact definition ID/version, required anchor/local-key tuple, accepted material reservation/consumption transaction and any required structural dependency. Missing or incompatible required references fail validation before mutation; never substitute a visually similar module or a different anchor.
- Optional references (for example a presentation variant, optional descriptive label, nonessential narrative hook or cosmetic attachment) may be skipped only under an explicit deterministic fallback. Their absence must not invalidate a structurally committed module or reopen its material transaction.
- A production output claim remains scoped to its owning work order/project and output entry/stage. It proves the committed output and provenance; it is not physical stock. The destination owner records the physical result once. Replaying a committed claim returns the same result and cannot place a second module or recreate consumed materials.
- Restore validates project and module identities, required site/anchor/definition references, material transaction and output-claim links before enabling construction work. It rebuilds derived placement/collision/navigation presentation from the authoritative module instance; it does not replay completed placement or material consumption.

Exact field types, nullability, record schema and retirement/compatibility mappings require a later typed-schema and validator pass. All rules here remain Proposed.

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
- equipped loadout and installed-component configuration; live item condition remains in the Inventory-owned item instance state;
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

### 19.1 Recipe, work-order, construction and module-repair writer boundary — PROPOSED

Crafting/Production owns immutable recipe definitions and versions, typed input requirements, output/effect specifications, work-order identity, progress, reservation references, completion/cancellation state and the single-use output claim until commit. Inventory or Economy/Storage remains the source owner of each physical input quantity/custody; Crafting cannot copy or directly mutate a second stock ledger. The destination owner creates the output quantity once after the validated completion transaction.

Construction/Building owns construction-project identity, placed module instance identity, host/anchor reference, placement/operational/integrity/diagnosis/repair state and repair transaction identity. Building Content owns authored building/graph/room/portal/fixture definitions and candidate module-host bindings. Crafting/Construction owns immutable module and module-repair profile definitions, their versions, and the bounded repair-fault vocabulary; these are content references, not mutable placed-module state. World/Building owns the resulting building structural damage/destruction deltas.

A repair transaction validates the exact module instance, definition/version, repair profile/version, diagnosis and fault ID, required tools/material reservations and current integrity band before commit. It changes the existing module instance once; it cannot create a replacement module, duplicate a repair outcome or directly edit raw stock. Save/restore preserves either the pending transaction with its original ID or its committed result. These clauses clarify ownership only and do not authorize a save-schema change or MVP scope expansion.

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

- Validate the proposed 50-item equipment/resource catalog and nine representative recipe families against loadouts and resource fairness.
- Validate the hand-work/general-work-surface/workshop-bench/food-processing boundaries; the proposed station roster is three actual workstation classes plus valid hand work.
- Tune recipe input/output quantities and durations through representative scenario balance; do not expand the recipe families without a clear gameplay need.
- Validate the selected condition-tracking categories, wear thresholds and repair profiles against representative loadouts; the current category ownership is defined in ITEM_RESOURCE_CONTENT_CATALOG.md §8.2.
- How many upgrade choices create meaningful decisions without excessive complexity?
- What is the final bounded construction placement model?
- Which safehouse capabilities are core, optional, or mutually exclusive?
- How much skill influence is desirable?
- Which construction and repair jobs can continue off-screen?
- What are the tested costs, times, and durability values?
- Which systems belong to the first full release versus later updates?

No proposed answer in this document is an approved product decision.

## 24. Change governance

- This document is a proposed production-design reference, not Canon approval.
- `GDD.md`, `DECISIONS.md`, and `MVP.md` remain authoritative.
- Any change to approved construction freedom, crafting depth, player progression, or MVP scope requires explicit product-owner approval.
- Detailed recipe lists, module catalogs, equipment data, and balance tables should be separate versioned deliverables.
- Technical implementation requires architecture review, persistence contracts, performance profiling, and test evidence.
- No save schema, migration, or existing project implementation is changed by this document.

---

**End of document.**
