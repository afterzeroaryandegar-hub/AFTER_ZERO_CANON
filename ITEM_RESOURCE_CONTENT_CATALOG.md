# AFTER ZERO — Item, Resource & Content Catalog

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: `GDD.md`, `DECISIONS.md`, `MVP.md`; relevant system authorities include Economy, Survival/Medical, Combat, Crafting/Construction, Agriculture and Building specifications.
- Purpose: define a versioned, data-driven catalog framework and a first-pass candidate roster for physical items and resource definitions.
- Scope: identity, taxonomy, ownership, stack/weight/condition metadata, item lifecycle, resource provenance, substitutions, content references, MVP subset, validation and governance.
- MVP boundary: this catalog does **not** expand MVP 0.1. Only items required for its approved scavenging, basic inventory, consumption, basic interaction and save/load loop may be implemented.
- All new IDs and catalog entries are proposals. The catalog does not approve new gameplay systems, exact prices, quantities, drop rates, weapon stats, crafting recipes, or new MVP content.

## 1. Purpose and governing rules

AFTER ZERO needs a single stable vocabulary for the physical objects that can be found, carried, consumed, equipped, stored, traded, crafted, repaired or otherwise changed by gameplay systems. A catalog prevents systems from inventing incompatible copies of the same item and gives saves, quests, loot tables, UI, localization and QA a shared identity.

The catalog must support a grounded survival economy without turning inventory into a spreadsheet or creating unnecessary per-object simulation.

### 1.1 Non-negotiable rules

1. Every persistent item definition has a stable ID and explicit definition version.
2. Item identity is separate from localized display name, icon, mesh, sound and other presentation assets.
3. Inventory remains weight/capacity-based, not a physical grid or slot puzzle.
4. Quantities and ownership are changed only through the authoritative inventory/economy transaction boundary.
5. Food/water effects are owned by Survival; weapons and combat effects by Combat; recipes by Crafting; loot placement by Loot/World; storage by Inventory/Storage.
6. A catalog entry does not imply that the item appears in MVP, is guaranteed in a location, or has been balanced.
7. No system may create a substitute item silently when a referenced ID is missing.
8. No random loot, restock or save restore may duplicate consumed or transferred resources.
9. Exact numeric values are not Canon unless approved in the governing source. A separately labeled Proposed authoring baseline may supply provisional mass, stack, freshness and handling metadata for cross-document consistency; balance-sensitive effects, prices, spawn quantities and combat performance remain unset or prototype-tuned.
10. The catalog must remain usable offline and must not require paid APIs or online services.

## 2. Authority, ownership and scope

### 2.1 Authority order

1. Approved product decisions in `DECISIONS.md`.
2. Product-level scope and rules in `GDD.md` and `MVP.md`.
3. Approved technical architecture for current implementation.
4. Proposed specialist specifications, including this catalog.
5. Candidate item records and balancing sheets.

If a proposed item entry conflicts with an approved rule, the approved rule wins. This catalog cannot approve an item class that changes the product's survival, combat, infection or inventory identity.

### 2.2 Authoritative owners

| Data or behavior | Owner | Catalog responsibility |
|---|---|---|
| Definition identity and immutable content metadata | Content Catalog | Defines IDs, versions, categories and references |
| Player carried quantity and custody | Inventory | Supplies item definitions; does not mutate inventory |
| Weight and capacity | Inventory / Character | Supplies weight metadata where applicable |
| Food/water use and need restoration | Survival | Supplies effect references; does not calculate needs |
| Infection treatment | Medical / Infection | Identifies the treatment item role; owns eligibility and timing |
| Weapon handling and damage | Combat | Supplies weapon definition references; combat owns behavior |
| Recipe inputs/outputs | Crafting | Supplies IDs; crafting owns recipe validation and transactions |
| Market stock and trade | Economy | References item IDs and quantity/condition records |
| Loot generation and site depletion | Loot / World | References eligible IDs and deterministic tables |
| Storage | Inventory / Storage | Owns stored quantities and capacity |
| Production and harvest | Agriculture / Food Production | Produces catalogued outputs through transactions |
| Presentation | UI / Art / Audio | Resolves icon, mesh, localized strings and sound references |
| Persistence | Save System | Stores stable IDs, versions and authoritative state |

### 2.3 Physical items versus non-item resources

Not every valuable thing should become an inventory item. Information, access rights, reputation, labor availability, route intelligence, service capacity and faction relationships require their own domain records. They may be exchanged or committed, but should not be represented as arbitrary inventory tokens unless a concrete gameplay action requires a physical document or object. Searchable containers, storage locations and loot sources also have their own container/loot identities; only their physical contents use item IDs.

## 3. ID and version conventions

### 3.1 Proposed ID format

Use lowercase ASCII dotted identifiers with a stable category prefix, matching `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md`:

- `item.food.*`
- `item.water.*`
- `item.medical.*`
- `item.material.*`
- `item.tool.*`
- `item.weapon.*`
- `item.ammo.*`
- `item.gear.*`
- `item.utility.*`
- `item.document.*`
- `item.agriculture.*`
- `item.animal.*`
- `item.part.*`

IDs follow the shared catalog framework: lowercase ASCII, category prefix, stable descriptive token and no localized words or mutable balance values. They must not encode rarity, district or temporary asset names.

### 3.2 Versioning

Each definition includes:
- `item_id`;
- `definition_version`;
- `catalog_revision`;
- `status` (Proposed, Approved, Deprecated);
- `introduced_in_content_revision`;
- optional `replaced_by_item_id` only for explicit migration planning.

A released definition version is immutable. Correcting a typo in localized text does not necessarily require a definition version change; changing behavior, weight, stack rules, effect, compatibility or save semantics does.

### 3.3 ID lifecycle

- Never recycle a retired ID.
- Deprecation prevents new drops/recipes but does not erase saved instances.
- A replacement must declare whether old instances remain usable, convert deterministically, or require a compatibility handler.
- Missing IDs must be surfaced as content compatibility errors, not silently replaced with a random item.
- Save compatibility must be tested against catalog revision and definition version.

## 4. Item definition schema

### 4.1 Proposed common fields

```text
ItemDefinition
  item_id
  definition_version
  catalog_revision
  status
  category
  subcategory
  display_name_key
  description_key
  icon_asset_id
  world_visual_asset_id
  audio_profile_id
  tags[]
  base_weight
  stack_policy
  max_stack
  condition_policy
  condition_profile_id
  use_profile_id
  equipment_profile_id
  recipe_tags[]
  trade_tags[]
  loot_tags[]
  storage_tags[]
  persistence_policy
  source_provenance_policy
  content_tier
```

Fields that do not apply should be omitted or explicitly marked not applicable; do not add meaningless defaults to every item.

### 4.2 Optional domain profiles

A definition may reference one or more profiles:
- consumable effect;
- hydration/food safety;
- medical treatment;
- weapon handling;
- ammunition compatibility;
- protective equipment;
- tool capability;
- repairability;
- perishability;
- contamination;
- crafting/processing;
- quest or narrative usage.

The profile owns domain behavior. The common item record should not become a universal behavior script.

### 4.3 Stack and condition policies

Stack policies may be:
- non-stackable;
- count-stackable;
- condition-homogeneous stack;
- batch/provenance tracked.

Condition policies may be:
- none;
- discrete condition bands;
- per-instance condition;
- batch condition.

Only items whose condition materially changes gameplay should track it. Avoid condition decay on trivial objects.

### 4.4 Weight and carrying

- Physical carry weight is the primary inventory burden.
- Weight must be authored consistently in a single project unit.
- Do not add hidden volume, grid size, arbitrary slot cost or item-specific backpack rules unless separately approved.
- Equipped items may still contribute to carried weight unless a later approved rule states otherwise.
- UI may group items for readability without changing storage semantics.

Proposed starting mass and stack values are listed in section 16.4 for cross-system authoring. They are not approved balance values; final carry-capacity thresholds and overload penalties remain prototype/UX parameters. Do not describe the metadata table as empty or unset.

## 5. Taxonomy

### 5.1 Food and drink

Food and drink items provide nourishment or hydration, may have safety/quality states, and can participate in preparation, storage, spoilage and trade.

Candidate subcategories:
- packaged meals;
- preserved food;
- fresh ingredients;
- prepared meals;
- snacks;
- safe drinking water;
- untreated water;
- processed water;
- beverages with no special effect.

Food safety is not inferred from the display name alone. The authoritative item/resource state and the player's knowledge determine what the UI can disclose.

### 5.2 Medical

Candidate subcategories:
- basic first-aid supplies;
- dressings and wound care;
- general medicine;
- diagnostic/medical tools;
- specialist treatment;
- infection-specific special medicine.

General medicine must never be treated as a cure for Zombie Infection. The infection-specific item remains separate and is governed by the approved infection rules. Item names, visuals and descriptions must not imply a cure beyond their actual system effect.

### 5.3 Materials and components

Candidate subcategories:
- timber and processed wood;
- ferrous and non-ferrous metal;
- fasteners;
- fabric and leather;
- glass and ceramics;
- plastics and polymers;
- electrical components;
- mechanical components;
- fuel and lubricants;
- construction materials;
- salvage bundles.

Raw material and processed component IDs must remain distinct when their processing state matters to recipes, repair or trade.

### 5.4 Tools

Candidate subcategories:
- hand tools;
- cutting tools;
- fastening tools;
- repair tools;
- utility tools;
- medical tools;
- agricultural tools;
- diagnostic tools.

A tool can have a work capability profile and may also be usable as an improvised weapon only when the Combat catalog explicitly defines that role. Tool ownership does not imply weapon effectiveness.

### 5.5 Weapons and ammunition

Weapon definitions belong to the Combat system's content taxonomy. This catalog provides shared identity, weight, condition and inventory references.

Candidate families include:
- improvised melee;
- household/tool-based melee;
- purpose-built melee;
- selected firearms;
- compatible ammunition;
- defensive equipment.

The final weapon roster, damage, reach, attack timing, ammunition types, noise and handling values remain separate balance/content deliverables. Avoid many near-identical ammunition variants.

### 5.6 Protective gear and clothing

Candidate subcategories:
- everyday clothing;
- weather protection;
- gloves and footwear;
- head protection;
- protective equipment;
- carrying equipment.

Clothing appearance and gameplay protection are separate references. Cosmetic clothing must not accidentally grant armor or exposure benefits.

### 5.7 Utility and access objects

Candidate subcategories:
- batteries;
- light sources;
- communication devices where offline local use is defined;
- keys and access cards;
- fuses and repair components;
- containers;
- fuel containers;
- quest-critical physical documents.

Keys and access objects must reference a stable lock/access profile or target identity. They must not be represented by ambiguous free-text names.

### 5.8 Documents and information objects

Physical notes, maps, manuals and records may be inventory items if the player can carry, transfer or lose them. The information they unlock should be represented as a separate knowledge/quest fact so that dropping the paper does not necessarily erase learned knowledge unless the narrative explicitly requires that behavior.

## 6. Candidate first-pass catalog

The following IDs are proposed naming candidates, not a final item roster. They establish a controlled vocabulary for subsequent content authoring. No unapproved values, prices, drop rates or locations are implied.

### 6.1 MVP candidate subset

| Candidate ID | Role | MVP status |
|---|---|---|
| `item.food.basic.ration` | Basic food item; carries the approved basic-food restoration rule | Candidate for MVP only if used by its approved survival acceptance flow |
| `item.water.safe.drink` | Safe drinking water; carries the approved safe-water restoration rule | Candidate for MVP only if used by its approved survival acceptance flow |
| `item.medical.general` | General medicine; not an infection cure | Outside MVP unless required by approved acceptance |
| `item.medical.special.infection` | Special medicine governed by approved infection treatment rules | Outside MVP; infection system is excluded from MVP |
| `item.tool.basic.utility` | Generic basic utility tool reference | Candidate only if a current MVP interaction requires it |
| `item.weapon.mvp.basic` | One basic combat item/weapon definition | Only the minimum combat method needed by MVP; exact item choice remains a content decision |
| `item.material.common.salvage` | Generic salvage resource | Candidate only if the approved MVP loop needs a material pickup |

Searchable containers are not inventory items. Use `container.def.searchable` for the archetype and `container.inst.<world_id>.<stable_placement_key>` for each world instance; the contents are separate physical item stacks owned by Inventory/Storage.

The IDs `item.tool.basic.utility`, `item.weapon.mvp.basic` and `item.material.common.salvage` are MVP-only generic placeholders; they are not additional full-game roster items and must be replaced by a concrete authored definition before a runtime item instance is created. `item.tool.lock.access` is a deferred capability placeholder and is not an approved lockpicking feature. `item.agriculture.seed.generic`, `item.food.harvest.produce`, `item.animal.feed.generic` and `item.animal.product.raw` are category/fallback references only, not physical stacks or recipe inputs where a specific crop/feed/product ID exists.

MVP implementation must use the smallest set of actual items needed to satisfy `MVP.md`. A candidate row does not itself authorize implementation.

### 6.2 Survival and medical candidate entries

| Candidate ID | Intended role | Guardrail |
|---|---|---|
| `item.food.packaged.meal` | Packaged food | Use approved basic-food restoration only where that exact item is designated as the basic food |
| `item.food.preserved` | Preserved food | Spoilage and preparation only if meaningful and implemented |
| `item.food.fresh.ingredient` | Ingredient for later processing | Not directly consumable unless an explicit use profile exists |
| `item.food.staple.basic` | Dry staple recipe input, 0.50 kg per unit | Not directly consumable in the default baseline |
| `item.food.prepared.meal` | Completed simple-meal output | Uses the Proposed prepared-meal profile; one consumption transaction only |
| `item.water.untreated` | Water with unresolved or unsafe status | Never silently treated as safe |
| `item.medical.dressing` | Wound dressing | Injury system owns treatment effect |
| `item.medical.general` | General medicine | Never cures Zombie Infection |
| `item.medical.special.infection` | Special infection treatment | Only the approved special medicine rules may consume it; each world Seed must place at least one reachable guaranteed source among eligible medical/emergency caches |
| `item.tool.medical.kit` | Reusable, condition-based medical tool kit; never consumed | Medical supplies such as dressings/medicine are separate consumed item IDs |

### 6.3 Materials and repair candidate entries

| Candidate ID | Intended role | Typical owner |
|---|---|---|
| `item.material.wood.raw` | Raw wood | Economy / Crafting |
| `item.material.wood.processed` | Processed wood | Crafting |
| `item.material.metal.scrap` | Mixed metal salvage | Economy |
| `item.material.metal.component` | Processed metal component | Crafting |
| `item.material.fastener` | Nails, screws or equivalent grouped fastener resource | Crafting |
| `item.material.fabric` | Reusable fabric material | Economy / Crafting |
| `item.material.fabric.sheet` | Distinct sheet material for rain-collector construction | Crafting; not interchangeable with fabric units |
| `item.material.container.rigid` | Rigid 20 L container installed in rain collector | Structural component; consumed on installation and recovered only by dismantling |
| `item.material.leather` | Leather material | Economy / Crafting |
| `item.material.glass` | Glass material | Economy / Crafting |
| `item.material.electrical` | Electrical component | Crafting / Repair |
| `item.material.mechanical` | Mechanical component | Crafting / Repair |
| `item.material.fuel` | Fuel resource | Economy / Vehicle |
| `item.material.lubricant` | Maintenance lubricant | Vehicle / Repair |

These are resource categories, not a claim that every category must be a distinct stack or appear in every district.

### 6.4 Tools, gear and utility candidate entries

| Candidate ID | Intended role | Guardrail |
|---|---|---|
| `item.tool.hand.tool.set` | General repair capability | Exact capability profile remains proposed |
| `item.tool.cooking.vessel` | Reusable cooking/water-treatment vessel | Required by applicable recipes; reserved and returned, not consumed |
| `item.tool.cutting` | Cutting work | Do not infer weapon stats from tool function |
| `item.tool.fastening` | Fastening/assembly work | Recipe compatibility is explicit |
| `item.tool.lock.access` | Access tool if the design later supports it | Does not authorize lockpicking as a feature |
| `item.gear.clothing.base.outfit` | Ordinary complete base outfit | One equipped physical item; cosmetic variants share one gameplay profile |
| `item.gear.weather.layer` | Clothing/weather protection | Exposure effect requires a defined profile |
| `item.gear.protective.head` | Head protection | Combat protection requires explicit profile |
| `item.gear.carry.pack` | Carrying equipment | Must preserve weight-based inventory model |
| `item.utility.battery` | Power resource | Usage and charge model remain proposed |
| `item.utility.light.source` | Portable light | Battery drain only if meaningful and tested |
| `item.utility.key` | Physical access key | Must reference explicit lock/access identity |
| `item.document.field.note` | Physical information item | Knowledge unlock is separate from item custody |

### 6.5 Combat and ammunition candidate entries

| Candidate ID | Intended role | Guardrail |
|---|---|---|
| `item.weapon.melee.club.improvised` | Common improvised blunt weapon | Low durability; no specialist upgrade tree |
| `item.weapon.melee.crowbar` | Dual-purpose utility melee | Tool and combat wear share one authoritative condition |
| `item.weapon.melee.hatchet` | Compact edged/utility melee | Distinct role; not a family of cosmetic variants |
| `item.weapon.melee.knife.kitchen` | Emergency close-range melee | Very short reach and high contact risk |
| `item.weapon.firearm.handgun.compact` | Portable emergency firearm | Uses the handgun ammunition family |
| `item.weapon.firearm.shotgun.pump` | Close-range firearm | Uses shotgun shells; high noise and deliberate reload |
| `item.weapon.firearm.carbine.semi_auto` | Mid-range firearm | Uses the carbine ammunition family; ammunition remains scarce |
| `item.ammo.handgun` | Handgun cartridges | One shared compatibility family; no caliber variants in the initial roster |
| `item.ammo.shotgun.shell` | Shotgun shells | One shared compatibility family |
| `item.ammo.carbine` | Carbine cartridges | One shared compatibility family |

These are first-release candidate definitions derived from the compact combat roster. They do not establish weapon statistics, real-world brands, exact ammunition counts or loot probabilities.

### 6.6 Agriculture and animal-product candidates

| Candidate ID | Intended role | Guardrail |
|---|---|---|
| `item.agriculture.seed.generic` | Generic seed category/fallback reference | Use crop-specific IDs below for potato, cabbage, carrot and dry bean; does not replace their distinct planting inputs |
| `item.agriculture.compost` | Soil amendment | Production and effects remain proposed |
| `item.agriculture.feed.poultry` | Dry poultry feed, 1 kg unit | Optional poultry-group input; feed demand is owned by Agriculture |
| `item.agriculture.feed.hay` | Hay/feed, 1 kg unit | Optional goat-group input; feed demand is owned by Agriculture |
| `item.food.harvest.produce` | Generic harvested-produce category/fallback reference | Use crop-specific harvest IDs below for the selected default crop roster |
| `item.animal.feed.generic` | Feed resource | Does not approve animal roster |
| `item.animal.product.raw` | Generic animal-derived resource | Safety and processing are explicit |

The compact proposed crop set and optional livestock candidates are selected in the Agriculture specification. The generic rows above remain category/fallback references, not physical runtime items or valid recipe inputs when a specific ID exists; use the crop-specific candidate entries below when a recipe, seed or harvest must distinguish a crop. Exact yields, planting windows, feed quantities and production rates remain prototype tuning data.

**Crop-specific candidate entries — Proposed**

| Candidate ID | Intended role | Guardrail |
|---|---|---|
| `item.agriculture.seed.potato` | Potato planting input | Valid only for an eligible potato plot/recipe |
| `item.agriculture.seed.cabbage` | Cabbage planting input | Valid only for an eligible cabbage plot/recipe |
| `item.agriculture.seed.carrot` | Carrot planting input | Valid only for an eligible carrot plot/recipe |
| `item.agriculture.seed.dry_bean` | Dry-bean planting input | Valid only for an eligible bean plot/recipe |
| `item.food.crop.potato` | Harvested potato | Food profile owned by the survival/food system |
| `item.food.crop.cabbage` | Harvested cabbage | Food profile owned by the survival/food system |
| `item.food.crop.carrot` | Harvested carrot | Food profile owned by the survival/food system |
| `item.food.crop.dry_bean` | Harvested dry bean | Requires the approved preparation/cooking state where applicable |
| `item.food.animal.egg` | Eggs from optional poultry | Only exists where a valid animal group produces it |
| `item.food.animal.milk` | Milk from optional goats | Requires safe handling/storage and valid production |
| `item.food.animal.meat` | Meat from optional livestock | Requires valid slaughter/processing and food-safety handling |



## 7. Consumable effect profiles

A consumable definition references a profile owned by the relevant gameplay system. The item catalog does not directly mutate hunger, thirst, health, infection or fatigue.

### 7.1 Food

The canonical `item.food.basic.ration` uses the approved basic-food profile of +35 Hunger. The following additional values are Proposed starting profiles, not approved Canon:

| Item ID | Direct Hunger effect | Use rule |
|---|---:|---|
| `item.food.basic.ration` | +35 | Direct consumption; approved anchor |
| `item.food.packaged.meal` | +35 | Direct consumption; sealed package |
| `item.food.preserved` | +25 | Direct consumption; portion size is smaller |
| `item.food.prepared.meal` | +40 | Direct consumption; output of a completed cooking recipe |
| `item.food.fresh.ingredient` | 0 | Recipe input only |
| `item.food.staple.basic` | 0 | Recipe input only |
| `item.food.crop.potato` | 0 | Fresh-ingredient recipe input; measured in kg |
| `item.food.crop.cabbage` | 0 | Fresh-ingredient recipe input; measured by head/weight |
| `item.food.crop.carrot` | 0 | Fresh-ingredient recipe input; measured in kg |
| `item.food.crop.dry_bean` | 0 | Staple recipe input; must be cooked |
| `item.food.animal.egg` | 0 | Fresh-ingredient recipe input; raw consumption is not supported |
| `item.food.animal.milk` | 0 | Fresh-ingredient recipe input; raw consumption is not supported |
| `item.food.animal.meat` | 0 | Fresh-ingredient recipe input; raw consumption is not supported |

**Recipe substitution groups:** the simple-meal recipe accepts 0.25 kg from the `fresh_ingredient` group and 0.50 kg from the `staple` group. The fresh group includes the generic fresh ingredient, potato, cabbage, carrot, egg, milk and meat IDs; the staple group includes the generic staple and dry-bean IDs. The recipe consumes the exact measured quantity from the selected source stack and produces one `item.food.prepared.meal`. A single recipe transaction cannot use one item to satisfy both groups.

Food batches must pass the owning Economy/Storage batch-quality check before consumption or preparation; Inventory holds the stack and custody reference but does not maintain a second freshness or safety clock. Food-group conversion is explicit: one `fresh_ingredient` recipe unit is 0.25 kg nominal (four eggs at 0.06 kg each count as one unit within a 0.01 kg tolerance; milk uses 0.25 L; bulk crops/meat use 0.25 kg). One `staple` unit is 0.50 kg (including 0.50 kg dry beans). Measured bulk food/liquid stacks support 0.05 kg/L quantity increments; discrete items such as eggs remain whole-count only. Freshness, contamination and safety are separate fields. Cooking can make a valid raw ingredient safe for consumption, but it does not remove arbitrary chemical contamination or make a spoiled/invalid batch safe. At the end of the authored freshness window, quality degrades; beyond the hard-spoilage limit the item is unusable. Do not add an automatic food-poisoning disease in this baseline. No item may stack multiple nourishment effects from one consumption transaction.

### 7.1.1 Food restoration profiles — Proposed

Use the existing Hunger 0–100 model only; do not add calories, protein, vitamins, food-poisoning meters or a separate nutrition simulation.

| Food ID / portion | Hunger restoration | Direct-use condition |
|---|---:|---|
| `item.food.basic.ration` — 1 ration | +35 | Approved profile; consume once per ration |
| `item.food.packaged.meal` — 1 meal | +35 | Sealed/valid batch; consume once |
| `item.food.preserved` — 1 portion | +25 | Valid sealed/opened batch; consume once |
| `item.food.prepared.meal` — 1 meal | +40 | Valid prepared batch; consume once |
| `item.food.fresh.ingredient` — 0.25 kg unit | +10 | Only when the batch is explicitly marked ready-to-eat and safe; otherwise preparation required |
| `item.food.crop.potato`, `item.food.crop.cabbage`, `item.food.crop.carrot` — each 0.25 kg edible portion | +10 | Washed/ready-to-eat safety state required; otherwise use a valid preparation recipe |

**Recipe compatibility groups:** `food_group.fresh_ingredient` and `food_group.staple` are catalog-owned input profiles, not physical inventory items or persistent stock IDs. Each physical food item declares which profile it may satisfy and its valid portion conversion. Crafting recipes consume the profile quantity through the actual source item stacks; they never create or consume a virtual food-group item.

**Ingredient conversion and preparation**
- One fresh-ingredient unit is 0.25 kg nominal. Four eggs (0.24 kg within the existing 0.01 kg tolerance), 0.25 L milk, or 0.25 kg edible crop/meat count as one unit for recipe conversion.
- One staple unit is 0.50 kg nominal, including 0.50 kg dry beans. Staple and dry-bean units are recipe inputs, not direct-use food items in the default baseline.
- Raw meat, raw milk, eggs requiring preparation, and dry beans are not directly consumable. A valid cooking/preparation transaction may make a non-spoiled, valid raw batch safe; it cannot make a spoiled or chemically contaminated batch safe.
- The existing simple-meal recipe consumes one fresh-ingredient unit, one staple unit and 0.25 L fuel to produce one prepared meal (+40 Hunger, Proposed). Ingredient substitutions must preserve the same unit conversions; no free output or duplicated nourishment.
- Bulk produce and animal products may be split only at the 0.25 kg/L conversion quantum; eggs remain whole-count. Remaining fractions stay in the source stack.
- Freshness and safety are separate. An item may be fresh but unsafe, or safe but spoiled. Only the owning Economy/Storage batch record may authorize consumption/preparation.
- No food profile restores Health directly, cures illness or changes infection. No food effect grants Thirst unless a future beverage item explicitly declares it; safe water remains the approved +40 Thirst / 1 L profile.

All values other than the approved ration profile are Proposed starting values. Tune only through repeatable survival/economy tests while preserving the simple one-bar Hunger model.

### 7.2 Water

The canonical `item.water.safe.drink` uses the approved safe-water profile of +40 Thirst per 1 L unit. Untreated or contaminated water must not inherit that profile. The UI must communicate safety only when the character has legitimate knowledge. One successful 1 L consumption transaction applies the profile once and removes exactly 1 L.

### 7.3 Medicine

- General medicine may support approved general recovery rules.
- General medicine must never treat Zombie Infection.
- Special infection medicine must follow the approved Active/Critical timing and eligibility rules.
- A failed treatment transaction must not consume the item.
- A treatment must not consume the same item twice due to duplicate input, repeated interaction or save restoration.

### 7.4 Single-use transaction

Consumable use should follow:
1. Validate item identity, quantity and custody.
2. Validate actor state and use preconditions.
3. Ask the owning system to calculate the effect.
4. Commit consumption and effect atomically.
5. Emit a result event for UI/audio/telemetry.
6. Persist the authoritative result.

If the effect cannot be committed, the item remains available.

## 8. Condition, quality and perishability

### 8.1 Use only when meaningful

Condition is appropriate for items where degradation changes a decision: weapons, selected tools, vehicles' components, protective gear or perishable food. Do not add durability to every household object.

### 8.2 Condition models

Possible models:
- no condition;
- discrete bands (e.g. serviceable, worn, damaged, unusable);
- per-instance condition;
- batch-level quality/condition.

The chosen model must be consistent within an item family and justified by gameplay value.

### 8.3 Food quality and safety

Quality, freshness and safety are different concepts. An item can be old but safe, fresh but contaminated, or safe but nutritionally poor. Only implement distinctions that create clear decisions and can be communicated fairly.

### 8.4 Perishability

Perishability requires:
- a defined time basis;
- storage modifiers;
- valid offline time progression;
- deterministic save/restore;
- no surprise loss while the game is closed unless the approved offline-time model explicitly permits it.

The full spoilage model is not approved by this catalog.

## 9. Resource provenance and lifecycle

A resource may move through:
- authored world placement;
- deterministic loot generation;
- scavenging pickup;
- player inventory;
- storage;
- transfer or trade;
- consumption;
- processing/crafting;
- repair/construction commitment;
- production/harvest;
- loss or disposal where explicitly defined.

### 9.1 Provenance policy

Use provenance for high-value, progression-critical, perishable or batch-tracked resources. Common low-value items may use simple quantities. Provenance should explain origin and prevent duplication, not create excessive bookkeeping.

### 9.2 No free restocking

A depleted site must not refill merely because the player exits, re-enters, reloads or advances time. Renewable resources require capacity, time, environment and access constraints from their owning systems.

### 9.3 Atomic transfer

Pickup, drop, trade, storage, crafting input, output and consumption must be transactional. A failed transaction must not lose the source item or duplicate the destination item.

## 10. Substitution and compatibility

Substitution is allowed only when an owning recipe or system explicitly declares accepted alternatives.

- A substitute must satisfy the intended functional role.
- Weight, quantity, condition and quality must be considered by the owner.
- The system must show the player what is being consumed.
- A substitute must not bypass infection medicine, weapon/ammunition compatibility, water safety or quest-critical requirements.
- Substitution lists are versioned and tested.

Do not infer substitution from similar names or visual appearance.

## 11. Loot and district integration

Loot tables reference catalog IDs and remain owned by the Loot/World system. The item catalog does not assign a guaranteed location or drop rate.

District tendencies from `WORLD_DISTRICT_BIBLE.md` and the Economy specification may guide candidate pools:
- residential: household supplies, food, clothing, tools and personal goods;
- commercial: packaged goods, consumer items, specialist retail stock and storage;
- industrial: materials, components, tools and maintenance supplies;
- medical: medical supplies and equipment;
- military/security: specialized equipment only where justified by authored history;
- outskirts: natural/production resources and transport-related opportunities.

These are tendencies, not universal guarantees. Every progression-critical resource must have a fair and testable availability strategy across valid world seeds.

## 12. Economy and trade integration

- Item IDs are shared across player inventory, community storage, trade and production.
- Price and value are market data, not immutable item identity.
- An item may have different local trade value based on scarcity, demand, access and condition.
- No currency or universal price scale is approved by this document.
- Trade transfers custody and quantity atomically.
- Community stocks must not be duplicated between local inventory and regional aggregate simulation.
- Service, labor and information exchanges should use their own fulfillment contracts rather than fake item stacks.

## 13. Crafting, repair and production integration

Recipes reference stable input and output IDs, quantities, accepted substitutes and output profiles. The crafting system validates and commits all inputs/outputs.

- Materials reserved for a work order cannot be sold, consumed elsewhere or reserved twice.
- Output is not available before successful completion.
- Failed or cancelled work orders follow the Crafting specification's refund/commit rules.
- Dismantling returns only explicitly recoverable materials.
- Repair consumes real materials and does not duplicate the target item.
- Agriculture and animal production create catalogued outputs through the same inventory/storage transaction boundary.

## 14. Persistence and content compatibility

### 14.1 Persist instances, not duplicated definitions

A save stores item identity/version and only mutable instance state:
- item ID and definition version;
- quantity;
- condition/quality when applicable;
- provenance/batch identity when required;
- custody/container reference;
- reserved state when a work order requires it.

Static display names, icons, meshes and catalog descriptions are resolved from content definitions and are not copied into every save instance.

### 14.2 Proposed ItemInstance record

```text
ItemInstance
  item_instance_id
  item_id
  definition_version
  quantity
  condition_state
  quality_state
  provenance_reference
  custody_reference
  reservation_reference
```

A simple count-stack may not need a unique instance ID. The persistence schema must use the smallest representation that preserves identity, transaction integrity and compatibility.

### 14.3 Restore validation

1. Validate save envelope and catalog revision.
2. Resolve item ID and definition version.
3. Validate quantity, stack policy and applicable state fields.
4. Resolve custody/container and reservation references.
5. Restore authoritative inventory/storage records.
6. Reconcile work orders, trade and treatment references.
7. Report unresolved content safely without silently substituting another item.

Repeated restore must not duplicate quantity, reapply consumable effects or complete a transaction twice.

### 14.4 Migration

No migration strategy is implemented by this document. Any ID rename, definition removal, stack-policy change or effect-profile change requires a migration proposal with:
- old/new ID and version;
- deterministic mapping;
- quantity/condition preservation rule;
- failure behavior;
- test fixtures and rollback strategy.

## 15. Localization and presentation

Each item definition uses localization keys, not embedded player-facing strings. Presentation references may include:
- display name;
- short name;
- description;
- use prompt;
- condition label;
- category label;
- accessibility description.

Icons and meshes are not identity. An asset may be replaced without changing the item ID if gameplay meaning and save compatibility remain unchanged.

Localized text must support variable length, RTL layouts and font fallback. Do not encode language into item IDs or asset identity.

## 16. Catalog validation and QA

### 16.1 Static validation

Every catalog build should verify:
- unique IDs;
- valid definition versions;
- valid localization keys;
- valid icon/mesh/audio references;
- valid profile references;
- non-negative weights and quantities;
- stack policy consistency;
- condition policy/profile consistency;
- recipe references resolve;
- weapon/ammunition compatibility resolves;
- loot tables reference eligible catalog entries;
- deprecated IDs are not newly emitted;
- MVP-tagged entries are allowed by `MVP.md`.

### 16.2 Runtime transaction tests

- pickup and drop round-trip preserves quantity;
- repeated pickup request cannot duplicate an item;
- interrupted consumption does not consume the item;
- successful consumption applies one effect and removes one valid quantity;
- storage transfer is atomic;
- trade transfer is atomic;
- crafting reservation prevents double spending;
- cancelled work order follows its declared refund rule;
- save/load preserves IDs, versions, quantity and condition;
- missing ID fails safely;
- deprecated ID follows its migration policy;
- repeated restore does not duplicate inventory.

### 16.3 Content fairness tests

- progression-critical resources are reachable in valid seeds;
- special infection medicine opportunity follows the Survival specification;
- district tendencies do not become guaranteed loot promises;
- no site restocks without an explicit regeneration rule;
- no crafting chain creates net resources unintentionally;
- no item effect bypasses an approved survival/infection rule.

## 16.4 Proposed full-game item data baseline (not Canon)

The following is the first coherent authoring baseline for the selected full-game content envelope. It fills the initial mass, unit, stack and condition metadata gap without authorizing MVP implementation. All masses are kilograms; liquid quantities are measured in liters and their mass is shown only for carry-weight calculation. A stack may contain only one compatible condition/quality batch.

| Item ID | Physical unit / baseline mass | Max stack | Condition / storage rule |
|---|---:|---:|---|
| `item.food.basic.ration` | 1 ration / 0.45 kg | 10 | sealed; 180 days unopened |
| `item.food.packaged.meal` | 1 meal / 0.45 kg | 10 | sealed; 180 days unopened |
| `item.food.preserved` | 1 portion / 0.30 kg | 20 | 90 days sealed; 3 days opened ambient or 7 days in cool storage |
| `item.food.fresh.ingredient` | 1 unit / 0.25 kg | 20 | freshness batch; 5 days ambient, 10 days cool |
| `item.food.staple.basic` | 1 unit / 0.50 kg | 20 | dry sealed staple; 180 days |
| `item.food.prepared.meal` | 1 meal / 0.50 kg | 10 | freshness batch; 1 day ambient, 3 days cool |
| `item.water.safe.drink` | 1 L / 1.00 kg | 10 L | sealed safe water; no spoilage clock while sealed |
| `item.water.untreated` | 1 L / 1.00 kg | 10 L | safety state unresolved/unsafe; contamination profile required |
| `item.medical.dressing` | 1 dressing / 0.05 kg | 20 | dry; no condition unless contaminated |
| `item.medical.general` | 1 dose / 0.10 kg | 10 | batch expiry/handling; never cures infection |
| `item.medical.special.infection` | 1 dose / 0.05 kg | 1 | unique consumable; expiry disabled unless authored evidence requires it |
| `item.tool.medical.kit` | 1 kit / 1.50 kg | 1 | reusable condition 0–100 |
| `item.material.wood.raw` | 1 bundle / 1.00 kg | 20 | no condition |
| `item.material.wood.processed` | 1 board unit / 0.75 kg | 20 | no condition |
| `item.material.metal.scrap` | 1 salvage unit / 0.50 kg | 20 | no condition |
| `item.material.metal.component` | 1 component / 0.40 kg | 20 | no condition |
| `item.material.fastener` | 1 fastener / 0.02 kg | 100 | no condition |
| `item.material.fabric` | 1 fabric unit / 0.20 kg | 20 | no condition |
| `item.material.fabric.sheet` | 1 sheet unit / 0.50 kg | 10 | no condition; distinct recipe input |
| `item.material.container.rigid` | 1 rigid container / 1.50 kg; 20 L nominal capacity | 1 | structural component; consumed when installed, recoverable only through explicit dismantling |
| `item.material.leather` | 1 unit / 0.25 kg | 20 | no condition |
| `item.material.glass` | 1 pane unit / 0.50 kg | 10 | no condition |
| `item.material.electrical` | 1 component / 0.15 kg | 20 | no condition |
| `item.material.mechanical` | 1 component / 0.35 kg | 20 | no condition |
| `item.material.fuel` | 1 L reference unit / 0.75 kg per L | 20 L | single shared vehicle/crafting fuel class; finite stock; fractional quantity supported in 0.05 L increments |
| `item.material.lubricant` | 0.25 L / 0.23 kg | 8 units | sealed; condition not tracked |
| `item.tool.hand.tool.set` | 1 set / 3.00 kg | 1 | reusable condition 0–100 |
| `item.tool.cooking.vessel` | 1 vessel / 1.20 kg | 1 | reusable condition 0–100; valid for food/water preparation |
| `item.tool.cutting` | 1 tool / 0.90 kg | 1 | reusable condition 0–100 |
| `item.tool.fastening` | 1 tool / 0.60 kg | 1 | reusable condition 0–100 |
| `item.gear.clothing.base.outfit` | 1 complete base outfit / 1.50 kg | 1 | condition 100; ordinary shirt, trousers, footwear and basic underlayer as one equipped physical item; no armor/exposure bonus |
| `item.gear.weather.layer` | 1 garment / 0.70 kg | 1 | condition 0–100; exposure profile explicit |
| `item.gear.protective.head` | 1 item / 1.20 kg | 1 | condition 0–100; protection profile explicit |
| `item.gear.carry.pack` | 1 pack / 1.00 kg | 1 | condition 0–100; Proposed +10 kg carry capacity while condition >0; Inventory owner applies bonus |
| `item.utility.battery` | 1 battery / 0.25 kg | 10 | charge state only if a supported device consumes it |
| `item.utility.light.source` | 1 light / 0.40 kg | 1 | default hand-crank model; reusable condition 0–100; battery use only for explicitly defined variants |
| `item.utility.key` | 1 key / 0.02 kg | 1 | persistent access identity; non-stackable |
| `item.document.field.note` | 1 document / 0.05 kg | 10 | custody separate from learned knowledge |
| `item.weapon.melee.club.improvised` | 1 weapon / 1.20 kg | 1 | condition 0–100 |
| `item.weapon.melee.crowbar` | 1 weapon/tool / 2.50 kg | 1 | shared tool/combat condition 0–100 |
| `item.weapon.melee.hatchet` | 1 weapon/tool / 1.10 kg | 1 | shared tool/combat condition 0–100 |
| `item.weapon.melee.knife.kitchen` | 1 weapon / 0.30 kg | 1 | condition 0–100 |
| `item.weapon.firearm.handgun.compact` | 1 weapon / 0.85 kg | 1 | condition 0–100 |
| `item.weapon.firearm.shotgun.pump` | 1 weapon / 3.40 kg | 1 | condition 0–100 |
| `item.weapon.firearm.carbine.semi_auto` | 1 weapon / 3.20 kg | 1 | condition 0–100 |
| `item.ammo.handgun` | 1 cartridge / 0.012 kg | 50 | compatible family only |
| `item.ammo.shotgun.shell` | 1 shell / 0.045 kg | 25 | compatible family only |
| `item.ammo.carbine` | 1 cartridge / 0.012 kg | 60 | compatible family only |
| `item.agriculture.seed.potato` | 1 planting unit / 0.10 kg | 10 | dry sealed batch |
| `item.agriculture.seed.cabbage` | 1 planting unit / 0.02 kg | 10 | dry sealed batch |
| `item.agriculture.seed.carrot` | 1 planting unit / 0.02 kg | 10 | dry sealed batch |
| `item.agriculture.seed.dry_bean` | 1 planting unit / 0.10 kg | 10 | dry sealed batch |
| `item.agriculture.feed.poultry` | 1 kg feed unit / 1.00 kg | 20 | dry sealed; 90 days protected storage |
| `item.agriculture.feed.hay` | 1 kg hay unit / 1.00 kg | 20 | dry stored; 180 days protected storage |
| `item.agriculture.compost` | 1 bag / 5.00 kg | 4 | no condition |
| `item.food.crop.potato` | 1 kg harvest unit / 1.00 kg | 20 | freshness batch; 14 days cool, 5 days warm/ambient |
| `item.food.crop.cabbage` | 1 head / 0.80 kg | 10 | freshness batch; 10 days cool, 4 days warm/ambient |
| `item.food.crop.carrot` | 1 kg harvest unit / 1.00 kg | 20 | freshness batch; 21 days cool, 7 days warm/ambient |
| `item.food.crop.dry_bean` | 1 kg dry harvest unit / 1.00 kg | 20 | dry sealed; 180 days |
| `item.food.animal.egg` | 1 egg / 0.06 kg | 24 | freshness batch; 14 days cool, 5 days warm/ambient |
| `item.food.animal.milk` | 1 L / 1.03 kg | 5 L | raw milk; 2 days cool, 6 hours warm/ambient; must be processed before safe-use profile |
| `item.food.animal.meat` | 1 kg / 1.00 kg | 10 | raw meat; 3 days cool, 1 day warm/ambient; safety profile required |

**Catalog rules for this baseline**
- The values above are Proposed authoring defaults, not approved balance or real-world simulation claims. Adjust only through a versioned content change and a recorded reason.
- “Cool” storage means a sustained 0–10°C, dry and protected location; it may be a functioning refrigerator or a naturally cool room only when the Storage/Environment owner verifies the actual temperature. It is not a hidden refrigerator. “Ambient” is 10–30°C in a dry, shaded location; above 30°C uses the authored hot-exposure spoilage modifier. Below 0°C is a separate frozen state and does not automatically preserve every item.
- Spoilage changes freshness/quality first. It must not silently turn every expired item into instant poison; food safety is a separate explicit state.
- Unopened sealed shelf-life, opened shelf-life and contaminated status are separate fields. The economy/storage owner runs the only spoilage clock.
- Liquids use liters for recipe quantities; inventory weight uses the listed mass conversion. Do not count both liters and kilograms as two separate carried quantities. Fuel and other process liquids may use fractional quantities in 0.05 L increments even though 1 L is the reference unit; stack limits remain volume-based and mass is derived from the stored volume. Player-facing fuel quantity may be rounded to 0.1 L, but transaction records retain the exact 0.05 L quantum.
- Stack limits are per homogeneous batch. Different freshness, contamination or condition states split stacks.
- The generic agriculture/animal fallback IDs are category references, not recipe inputs where a crop- or product-specific ID exists.
- Recipe references are normalized as follows: simple meal uses `item.food.fresh.ingredient` + `item.food.staple.basic` and produces `item.food.prepared.meal`; boiling uses `item.water.untreated` and produces the single canonical safe-drinking-water ID `item.water.safe.drink`; rain collector construction uses `item.material.fabric.sheet` plus one installed `item.material.container.rigid` structural component. Do not create a separate treated-water output ID. Reusable cooking vessel is a required tool profile, not a consumed input. The rigid container is consumed into the structure and may be recovered only through explicit dismantling.

## 17. MVP 0.1 boundary

MVP item implementation is restricted to what is required by `MVP.md`:
- basic scavenging and inventory;
- the minimal items needed for the approved food/water survival loop;
- the minimal item(s) needed for an approved combat/defense interaction;
- searchable container contents;
- consumption and persistence required to complete and restore the vertical slice.

The catalog does not add:
- a full weapon roster;
- a full medical/infection item economy;
- special infection medicine implementation;
- advanced condition/perishability;
- crafting, construction or repair catalogs;
- agriculture or animal products;
- vehicle parts, fuel logistics or maintenance;
- faction trade inventories or community production;
- broad loot tables or procedural economy.

If an item is not needed for an MVP acceptance criterion, defer it. A candidate catalog row is not implementation authorization.

## 18. Required follow-up data deliverables

The shared item schema, stable ID vocabulary and Proposed physical metadata baseline are now recorded in this document. Domain specifications already define the selected recipe, crop/animal, weapon/ammunition and vehicle crosswalks. The remaining data sheets are narrower production artifacts, not missing foundational system design:

1. **MVP-only roster:** derive the exact subset from `MVP.md` and its acceptance scenarios; do not copy the full-game catalog into MVP.
2. **Per-instance world placement:** author deterministic container contents, batch ages, freshness/safety state and custody for each scenario and authored location.
3. **Loot tables:** provide finite, seed-validated district/location pools with explicit quantities, weights, provenance and progression-critical availability.
4. **Localization/assets:** assign per-string keys and map approved item definitions to icons, models, audio and UI descriptions.
5. **Released catalog package:** when a build is ready, freeze a versioned data export with owner, revision, approval status, source authority and validation evidence.

The eight non-instantiable placeholder/category references must remain non-spawnable. No implementation may instantiate them as physical objects while a concrete item ID exists.

## 19. Remaining catalog production and validation work

- Keep all proposed full-game IDs and metadata Proposed until the relevant approval process promotes them.
- Verify the Proposed mass, stack, freshness, condition and food-use profiles in repeatable inventory/economy prototypes; do not re-author these values as if they were still absent.
- Derive and validate the minimal MVP item subset independently against `MVP.md`.
- Author deterministic per-location loot tables and test critical-resource fairness across valid seeds.
- Assign final localization keys and asset references when the content/asset pipeline is ready.
- Review save compatibility before any released catalog revision; never rename or reuse a persistent ID.
- Record any changed quantity, substitution, condition or quality rule with its affected recipes, quests, storage, trade, persistence and tests.

These are bounded production tasks. Product Owner escalation is required only where a choice changes approved game identity, inventory model, survival/infection rules, combat direction or MVP scope. The catalog design contract itself is not blocked on final meshes, translations, loot placement or prototype tuning.

## 20. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain authoritative.
- Domain systems own their effects and transactions; this catalog owns identity and shared metadata only.
- All entries remain Proposed until approved through the project's governance process.
- A catalog change must include affected recipes, loot tables, quests, saves, localization, art and tests.
- No ID may be silently renamed or reused.
- This document does not modify code, save schemas or existing implementation.
- No catalog entry is considered implemented, balanced or validated merely because it appears here.

---

**End of document.**
