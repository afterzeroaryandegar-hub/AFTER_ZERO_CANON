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
9. Exact numeric values remain unset unless already approved in the governing source.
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
| Site/settlement storage and shared stock | Economy / Storage | Owns physical site-stock quantities, storage locations/capacity, reservations and stock ledger; Inventory owns only player-carried and individually tracked in-transit item/stack custody |
| Production and harvest | Agriculture / Food Production | Produces catalogued outputs through transactions |
| Presentation | UI / Art / Audio | Resolves icon, mesh, localized strings and sound references |
| Persistence | Save System | Stores stable IDs, versions and authoritative state |

### 2.3 Physical items versus non-item resources

Not every valuable thing should become an inventory item. Information, access rights, reputation, labor availability, route intelligence, service capacity and faction relationships require their own domain records. They may be exchanged or committed, but should not be represented as arbitrary inventory tokens unless a concrete gameplay action requires a physical document or object.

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
- A replacement declaration (`replaced_by_item_id`) is planning metadata only; it is not an automatic alias, redirect or permission to convert saved instances.
- If a released/saved item definition is deprecated, the exact old ID/version remains resolvable for existing instances while new authoring/drop/recipe policy may disallow new references.
- Retirement requires an explicit compatibility disposition under `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md`: retain old definition for restore, apply a separately approved exact deterministic mapping, or preserve the affected record unresolved. Never silently convert quantity, condition, provenance or quest-linked identity.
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

Proposed unit weights and stack limits are defined in Section 6.12; they remain subject to loadout validation and are not Canon-approved.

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

Sections 6.2–6.5 preserve legacy candidate vocabulary for traceability only; those candidate strings are not active item definitions and must not be used by implementation. Section 6.1 is the current MVP subset and uses active IDs only. The only active item IDs are the 50 definitions in §6.6, with legacy candidates dispositioned in §6.9. No unapproved prices, drop rates or locations are implied.

### 6.1 MVP item subset

| Active item ID / object | Role | MVP status |
|---|---|---|
| `item.food.basic.ration` | Basic food; +35 Hunger | Required survival consumable |
| `item.water.safe.drink` | Factory-sealed safe water; +40 Thirst | Required survival consumable |
| `item.weapon.melee.improvised` | Existing full-game improvised melee role | Not required by the current MVP item loop; use only if the accepted basic combat method explicitly needs a physical weapon. No new MVP-only weapon ID. |
| Searchable container | World object that owns a finite loot/inventory interaction | Required world interaction; not a carried item ID |

General medicine, special infection medicine, crafting materials, repair tools and full-game equipment are outside the current MVP item subset. A basic defense/shove/escape action does not require a new item identity. MVP implementation must use only the minimum set above and the current MVP acceptance scope; this table does not authorize expansion of MVP.

### 6.2 Survival and medical candidate entries

| Candidate ID | Intended role | Guardrail |
|---|---|---|
| `item.food.packaged.meal` | Packaged food | Use approved basic-food restoration only where that exact item is designated as the basic food |
| `item.food.preserved` | Preserved food | Spoilage and preparation only if meaningful and implemented |
| `item.food.fresh.ingredient` | Ingredient for later processing | Not directly consumable unless an explicit use profile exists |
| `item.water.untreated` | Water with unresolved or unsafe status | Never silently treated as safe |
| `item.water.treated` | Processed water | Safety profile must be authoritative |
| `item.medical.dressing` | Wound dressing | Injury system owns treatment effect |
| `item.medical.general` | General medicine | Never cures Zombie Infection |
| `item.medical.special.infection` | Special infection treatment | Only the approved special medicine rules may consume it |
| `item.tool.medical.kit` | Reusable or consumable medical tool kit, depending on approved profile | Avoid duplicate charges for tool and consumed supplies |

### 6.3 Materials and repair candidate entries

| Candidate ID | Intended role | Typical owner |
|---|---|---|
| `item.material.wood.raw` | Raw wood | Economy / Crafting |
| `item.material.wood.processed` | Processed wood | Crafting |
| `item.material.metal.scrap` | Mixed metal salvage | Economy |
| `item.material.metal.component` | Processed metal component | Crafting |
| `item.material.fastener` | Nails, screws or equivalent grouped fastener resource | Crafting |
| `item.material.fabric` | Reusable fabric material | Economy / Crafting |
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
| `item.tool.cutting` | Cutting work | Do not infer weapon stats from tool function |
| `item.tool.fastening` | Fastening/assembly work | Recipe compatibility is explicit |
| `item.tool.lock.access` | Access tool if the design later supports it | Does not authorize lockpicking as a feature |
| `item.gear.weather.layer` | Clothing/weather protection | Exposure effect requires a defined profile |
| `item.gear.protective.head` | Head protection | Combat protection requires explicit profile |
| `item.gear.carry.pack` | Carrying equipment | Must preserve weight-based inventory model |
| `item.utility.battery` | Power resource | Usage and charge model remain proposed |
| `item.utility.light.source` | Portable light | Battery drain only if meaningful and tested |
| `item.utility.key` | Physical access key | Must reference explicit lock/access identity |
| `item.document.field.note` | Physical information item | Knowledge unlock is separate from item custody |

### 6.5 Agriculture and animal-product candidates

| Candidate ID | Intended role | Guardrail |
|---|---|---|
| `item.agriculture.seed.generic` | Generic seed resource for early catalog structure | Does not approve crop species |
| `item.agriculture.compost` | Soil amendment | Production and effects remain proposed |
| `item.food.harvest.produce` | Harvested produce category | Species and yields remain open |
| `item.animal.feed.generic` | Feed resource | Does not approve animal roster |
| `item.animal.product.raw` | Generic animal-derived resource | Safety and processing are explicit |

Species, exact food types, crop yields, feed requirements and animal outputs remain subject to the Agriculture specification and future content approval.

### 6.6 Bounded full-game item/resource roster — PROPOSED

This is the selected compact full-game content roster for design review. It replaces the open-ended candidate subcategory lists as the active planning target. It defines functional item/resource identities, not brands, visual variants, prices, drop rates or final balance. Proposed unit weights and stack limits are specified in Section 6.12. All entries remain PROPOSED until the final Product Owner review.

**Roster policy:**
- One definition represents a meaningful gameplay function. Cosmetic skins, packaging, material color and minor quality differences are variants or instance metadata, not new item IDs.
- Food and resource stocks use batch/group states where practical; no per-unit expiry countdown or unnecessary individual simulation.
- A resource may be a carried item, a site/settlement stock, a service or a knowledge/access record. Do not force non-physical services into inventory.
- Only items with a meaningful use, trade, repair, crafting, protection or narrative role belong in the active roster.
- Special infection medicine is a distinct item and follows the Survival system's exact infection rules; general medicine never cures Zombie Infection.
- The roster is not an MVP scope change. MVP uses only the approved subset in MVP.md.

#### A. Food and drink — 8 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.food.basic.ration | Basic food ration | Uses the approved basic-food restoration value (+35 Hunger). |
| item.food.preserved | Preserved food | +30 Hunger per 0.5 kg unit (Proposed); shelf-stable. |
| item.food.fresh.produce | Fresh produce | +25 Hunger per 0.5 kg batch (Proposed); batch quality: Fresh / Use Soon / Spoiled-Unsafe. |
| item.food.raw.ingredient | Raw cooking ingredient | Recipe input only in the baseline; not directly consumable. |
| item.food.prepared.meal | Prepared meal | +40 Hunger per 0.5 kg package (Proposed); ready-to-eat and perishable. |
| item.water.safe.drink | Packaged safe drinking water | Factory-sealed 0.5 L bottle; +40 Thirst. No treatment job required. |
| item.water.untreated | Untreated water | Requires authoritative safety/contamination state; never silently treated as safe. |
| item.water.treated | Field-treated water | 0.5 L bottle; +40 Thirst only after a valid treatment process. Same hydration effect as packaged safe water, with distinct production provenance. |

#### B. Medical and care — 4 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.medical.dressing | Wound dressing | Supports only the wound-care effects defined by the injury system. |
| item.medical.general | General medicine | Supports General Illness recovery; doubles recovery speed per approved Survival rule; never cures Zombie Infection. |
| item.medical.special.infection | Special infection medicine | Only the approved Zombie Infection state machine may consume it. |
| item.tool.medical.kit | Reusable medical tool kit | A tool/capability item; supplies consumed during treatment remain separate. |

#### C. Materials, components and maintenance — 11 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.material.wood.raw | Raw wood | Requires processing where a recipe demands processed wood. |
| item.material.wood.processed | Processed wood | Separate from raw wood only where recipes/building uses require it. |
| item.material.metal.scrap | Mixed metal salvage | A grouped salvage resource, not many metal grades. |
| item.material.metal.component | Processed metal component | Used only by compatible repair/crafting recipes. |
| item.material.fastener | Grouped fasteners | Nails/screws are one functional family unless a real compatibility difference exists. |
| item.material.textile | Fabric/leather material | Textile and leather variants are metadata/subtypes unless a recipe needs distinct behavior. |
| item.material.glass | Glass material | Include only where repair/crafting has a meaningful use. |
| item.material.electrical | Electrical component | The consuming device/repair profile and exact item_id reference identify supported use; no item-tag matcher is implied. |
| item.material.mechanical | Mechanical component | The consuming repair profile and exact item_id reference identify supported mechanical use; no item-tag matcher is implied. |
| item.material.fuel | General fuel stock | All three baseline vehicle archetypes share one vehicle-fuel family; other devices declare compatibility in their own profiles. No grade split in the vehicle baseline. |
| item.material.lubricant | Maintenance lubricant | Used only by equipment/vehicle maintenance profiles that require it. |

#### D. Tools and field equipment — 4 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.tool.hand.general | General hand-tool set | Supports a bounded range of repair/utility work; Crafting resolves capability limits by exact item_id and owner-defined work context. |
| item.tool.cutting | Cutting tool | Work function does not automatically grant weapon stats. |
| item.tool.fastening | Fastening/assembly tool | Used only by recipes that declare the capability. |
| item.tool.agriculture | Basic agricultural tool set | Supports small-scale cultivation; no specialized tool for every crop. |

#### E. Weapons and compatible ammunition — 7 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.weapon.melee.improvised | Improvised melee weapon | Low reliability/condition profile; early defensive option, not a best-in-slot weapon. |
| item.weapon.melee.utility | Dual-purpose utility melee tool | Work wear and combat wear affect the same item condition. |
| item.weapon.melee.purpose | Purpose-built melee weapon | Better-defined handling, still limited by reach, noise, action commitment/recovery cost and condition; no separate Stamina resource. |
| item.weapon.firearm.compact | Compact firearm family | One compact role; no brand/model catalog at design stage. |
| item.weapon.firearm.long | Long firearm family | One long-gun role; distinct handling/noise/carry trade-offs. |
| item.ammo.compact | Compatible compact-firearm ammunition | Generic family; exact cartridge compatibility is declared by weapon data, not implied. |
| item.ammo.long | Compatible long-firearm ammunition | Generic family; no many near-identical ammo types without a meaningful system difference. |

#### F. Clothing, protection and carrying — 6 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.gear.clothing.weather | Weather-protective clothing layer | Exposure effects depend on an explicit profile; visual clothing alone grants no protection. |
| item.gear.footwear | Footwear | Affects only defined movement/exposure/condition dimensions. |
| item.gear.gloves | Gloves | Protection only against explicitly supported hazards. |
| item.gear.head.protective | Protective headgear | Damage reduction requires a declared combat profile; baseline soft/strapped construction is compatible with RCP_GEAR_REPAIR_01. |
| item.gear.body.protective | Body protective gear | Trade-offs may include weight, heat, noise and mobility; baseline textile/strapped construction is compatible with RCP_GEAR_REPAIR_01. |
| item.gear.carry.pack | Carrying pack | Modifies weight/carry capacity only within the approved inventory model; no grid/slot inventory. |

#### G. Utility, access and physical information — 5 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.utility.battery | Battery/power cell | Charge state only if a supported device consumes it. |
| item.utility.light.portable | Portable light source | Battery/functional state only; RCP_WORKSHOP_REPAIR_01 may clear a compatible diagnosed damage fault, but does not recharge an empty battery or add routine durability. |
| item.utility.communication.local | Local communication device | No assumed citywide network or guaranteed connectivity; RCP_WORKSHOP_REPAIR_01 may clear a compatible diagnosed device fault but cannot create network coverage or recharge a battery. |
| item.utility.key.access | Physical key/access credential | References a stable lock/access target; no implied universal lockpicking feature. |
| item.document.field.record | Physical note/map/record | Physical custody is separate from knowledge already learned by the player. |

#### H. Agriculture and animal-care inputs/outputs — 5 definitions

| Proposed ID | Display/function identity | Key rule |
|---|---|---|
| item.agriculture.seed.batch | Seed batch | Crop species is batch metadata; batch quantities are not individual seed entities. |
| item.agriculture.compost | Compost/soil amendment | Used only where soil/fertility rules support it. |
| item.animal.feed | Animal feed | Feed type and group compatibility are explicit; no feed variants without functional difference. |
| item.animal.product.egg | Eggs | +25 Hunger per six-egg carton (Proposed); output from eligible poultry groups; perishable. |
| item.animal.product.milk | Milk | +30 Hunger per 1 L container (Proposed); output from eligible goat groups; perishable. |

**Roster size:** 50 functional item/resource definitions across eight categories. This is a bounded content target, not 51 mandatory loot drops, not a count of visual assets and not an MVP requirement. Resource stocks such as water, food, fuel and construction material may be represented as site/settlement quantities where they are not carried by the player.

### 6.10 Physical inventory versus abstract stock, services and world objects

The item roster is not a mandate to represent every resource as a carried object. Use the following ownership boundary:

| Representation | Examples from this catalog | Authoritative state |
|---|---|---|
| Player-carried physical items | ration, safe water, dressing, medicine, tools, weapons, ammunition, clothing, battery, portable light, local communication device, key, physical record | Inventory owns quantity, custody, carried weight and live item-instance condition. |
| Batch/site/settlement stock | bulk food, water, fuel, raw/processed materials, seeds, compost, animal feed, eggs and milk | Economy/Storage/Agriculture owns stock quantity, batch quality, reservation, production and custody. A carried amount becomes an Inventory item only when physically transferred. |
| Equipment entities | weapons, tools, protective gear, packs, portable devices | Item Catalog owns definition metadata; Inventory owns item instance/custody; Combat/Survival/Vehicle systems own domain behavior. |
| Services and labor | medical care, repair capacity, transport, watch/security, work hours, treatment slots | Service/Community/Economy records; never fake these as inventory tokens. |
| Knowledge and access facts | learned routes, trusted introductions, known hazards, access permissions | Knowledge/Access/Quest records. Only a physical paper/map/key uses an item definition. |
| World objects / production sites | containers, doors, workbenches, crop plots, animal enclosures, vehicles, generators | World/Building/Agriculture/Vehicle systems own object identity and state; they are not carried items merely because the player can interact with them. |

**Single-writer rules:**
- Inventory does not own site stock or service capacity.
- Economy does not duplicate physical item custody; it references the same source/destination stock records and transfer transactions.
- Agriculture owns crop/animal production state and emits catalogued outputs; Economy/Storage owns the resulting stock after transfer.
- Survival/Medical owns treatment eligibility and effects; item definitions only identify required consumables/tools.
- Combat owns weapon handling/damage; Inventory owns the physical weapon instance and condition record.
- A batch moved from a site to the player must be removed from site stock and added to inventory in one atomic transfer. No simultaneous availability.

### 6.7 Compact crop and animal archetype proposal

The item roster does not itself select crop species or animals. To close the content gap without creating a large agriculture simulator, the proposed full-game roster is:

**Four crop archetypes:**
1. Potato — staple/root crop; stored yield and seasonal planting window.
2. Bean — protein/legume crop; supports dry storage and soil rotation where the agriculture system models it.
3. Cabbage — cool-season leafy crop; useful fresh/preserved output.
4. Tomato — warm-season produce crop; fresh output and simple preservation.

Crop species are not separate item definitions for every stage; harvested output maps to food categories with crop identity as metadata.

**Two optional animal group archetypes:**
1. Poultry group — eggs only; small group-based care. No slaughter or meat-production loop.
2. Goat group — milk only; requires suitable feed/water/space and more care than poultry. No slaughter or meat-production loop.

Animal husbandry remains optional and never a mandatory path to adequate food. No cattle, pigs, sheep, horses, pets, breeding sub-species or complex veterinary system are included in the baseline roster. Individual animal identity is reserved for rare narrative cases.

### 6.8 Vehicle roster reference

Vehicle entities are not ordinary inventory items. The full-game vehicle roster remains exactly the three role families defined by VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md Section 4:
- Passenger car.
- Utility pickup.
- Cargo/light van.

Specialist roles are variants of these families where justified. Two-wheelers, heavy trucks and a fourth mandatory family are excluded from the baseline proposal. Vehicle archetype IDs, capacities, fuel compatibility and handling data remain owned by the vehicle system, not duplicated here.

### 6.9 Legacy candidate-ID disposition

The earlier candidate rows in Sections 6.1–6.5 are preserved for traceability. The following mapping prevents them from becoming duplicate active definitions:

| Legacy candidate | Active roster disposition |
|---|---|
| item.food.packaged.meal | Merge into item.food.basic.ration or item.food.prepared.meal according to actual use; no separate packaged-food ID. |
| item.food.preserved | Retain as item.food.preserved. |
| item.food.fresh.ingredient | Map to item.food.fresh.produce or item.food.raw.ingredient according to preparation state. |
| item.water.safe.drink | Retain as item.water.safe.drink. |
| item.water.untreated | Retain as item.water.untreated. |
| item.water.treated | Retain as item.water.treated. |
| item.medical.dressing | Retain as item.medical.dressing. |
| item.medical.general | Retain as item.medical.general. |
| item.medical.special.infection | Retain as item.medical.special.infection. |
| item.tool.medical.kit | Retain as item.tool.medical.kit. |
| item.material.wood.raw / wood.processed | Retain as item.material.wood.raw / item.material.wood.processed. |
| item.material.metal.scrap / metal.component | Retain as item.material.metal.scrap / item.material.metal.component. |
| item.material.fastener | Retain as item.material.fastener. |
| item.material.fabric / item.material.leather | Merge both into item.material.textile; fabric/leather subtype metadata unless a real recipe requires separate behavior. |
| item.material.glass / electrical / mechanical / fuel / lubricant | Retain under the same functional names in the active roster. |
| item.tool.hand.tool.set | Map to item.tool.hand.general. |
| item.tool.cutting / item.tool.fastening | Retain as item.tool.cutting / item.tool.fastening. |
| item.tool.lock.access | Retired; does not authorize a lockpicking feature. |
| item.gear.weather.layer | Map to item.gear.clothing.weather. |
| item.gear.protective.head | Map to item.gear.head.protective. |
| item.gear.carry.pack | Retain as item.gear.carry.pack. |
| item.utility.battery | Retain as item.utility.battery. |
| item.utility.light.source | Map to item.utility.light.portable. |
| item.utility.key | Map to item.utility.key.access. |
| item.document.field.note | Map to item.document.field.record. |
| item.agriculture.seed.generic | Map to item.agriculture.seed.batch; crop species is batch metadata. |
| item.agriculture.compost | Retain as item.agriculture.compost. |
| item.food.harvest.produce | Map to item.food.fresh.produce. |
| item.animal.feed.generic | Map to item.animal.feed. |
| item.animal.product.raw | Retired as a generic output; poultry/goat outputs use egg or milk. Any future meat output would use raw-ingredient provenance only after separate approval. |
| item.tool.basic.utility | Map to item.tool.hand.general. |
| item.weapon.mvp.basic | Retired; no new MVP-only weapon ID. If the MVP requires a physical weapon, reuse item.weapon.melee.improvised after Product Owner confirmation; otherwise the basic shove/escape action needs no weapon item. |
| item.material.common.salvage | A loot/container bundle or economy stock abstraction, not an additional item definition. |
| item.utility.container | A searchable-container/world-object definition, not a carried item. |

A retired candidate may remain in old notes but must not be instantiated as an additional active definition. Once any active ID is used in persistent content, changes follow the versioned identity contract.

### 6.11 Domain archetype and output crosswalk

The following crosswalk prevents the domain systems from creating duplicate item identities:

| Domain archetype / action | Shared item/resource ID(s) | Rule |
|---|---|---|
| WPN_MELEE_IMPROVISED | item.weapon.melee.improvised | Combat owns handling/damage; Inventory owns the physical instance. |
| WPN_MELEE_UTILITY | item.weapon.melee.utility | Same physical tool condition is shared between work and combat. |
| WPN_MELEE_PURPOSE | item.weapon.melee.purpose | No separate item ID for cosmetic/trim variants. |
| WPN_FIREARM_COMPACT | item.weapon.firearm.compact | Compact role only; compatibility declared in Combat. |
| WPN_FIREARM_LONG | item.weapon.firearm.long | Long role only; compatibility declared in Combat. |
| AMMO_COMPACT / AMMO_LONG | item.ammo.compact / item.ammo.long | Combat validates exact weapon compatibility. |
| CROP_POTATO / CROP_CABBAGE / CROP_TOMATO | item.food.fresh.produce; item.food.preserved | Crop identity and harvest batch state are metadata, not new item IDs. |
| CROP_BEAN | item.food.fresh.produce; item.food.preserved | Fresh/dried state is batch metadata and processing state. |
| ANM_POULTRY | item.animal.product.egg | Eggs only in the baseline husbandry roster; no slaughter/meat output. |
| ANM_GOAT | item.animal.product.milk | Milk only in the baseline husbandry roster; no slaughter/meat output. |
| Crop seed batches | item.agriculture.seed.batch | Crop species is a batch metadata field. |
| Soil amendment | item.agriculture.compost | Agriculture owns production/application state. |
| Animal feed | item.animal.feed | Compatible with the two selected animal groups; no additional feed item family. |
| Meal preparation | item.food.prepared.meal | RCP_FOOD_MEAL_01; inputs are reserved/consumed atomically and only validated-safe water is accepted. |
| Water treatment | item.water.treated | RCP_WATER_TREAT_01; output becomes safe only after the water system validates the committed treatment result. |
| Food preservation | item.food.preserved | RCP_FOOD_PRESERVE_01; changes preservation/quality state and does not create food quantity. |
| Tool repair | item.tool.hand.general; item.tool.cutting; item.tool.fastening; item.tool.agriculture; item.material.mechanical; item.material.lubricant | RCP_TOOL_REPAIR_01; restores one band only where the target tool profile permits. |
| Workshop device repair | item.utility.light.portable; item.utility.communication.local; item.material.metal.component; item.material.mechanical; item.material.electrical | RCP_WORKSHOP_REPAIR_01; clears one diagnosed compatible functional fault, not battery charge or network availability. |
| Gear repair | item.gear.head.protective; item.gear.body.protective; item.material.textile; item.material.fastener | RCP_GEAR_REPAIR_01; restores one band only for the declared textile/fastener profiles. |
| Weapon maintenance | item.weapon.melee.*; item.weapon.firearm.*; item.material.metal.component; item.material.lubricant | RCP_WEAPON_MAINT_01; restores one band on a supported existing weapon; no ammunition or new weapon output. |
| Shelter barrier construction | construction.module.def.defense.barrier_segment; item.material.wood.processed; item.material.fastener | RCP_SHELTER_BUILD_01; creates one module instance at a valid site, not a carried item or new building archetype. |
| Compost application | item.agriculture.compost | RCP_COMPOST_PLOT_01; prepares one eligible plot/cycle and creates no item output. |
| Vehicle repair | item.material.mechanical; item.material.metal.component; item.material.electrical; item.utility.battery; item.material.glass; item.material.lubricant | Reuses shared materials; no vehicle-only parts catalog. |
| Vehicle fuel | item.material.fuel | Shared common vehicle-fuel family for the three baseline vehicle archetypes. |

**Baseline compatibility is one-to-one:** `WPN_FIREARM_COMPACT` accepts only `item.ammo.compact`; `WPN_FIREARM_LONG` accepts only `item.ammo.long`. Cross-loading is not supported.

No domain system may silently create a new item ID where a shared item and metadata profile already cover the use.

### 6.12 Initial weight and stack baselines — PROPOSED

The following are the initial full-game balancing values for the 50 active definitions. They use kilograms and standardized carried units. These are Proposed values for review/testing, not immutable Canon.

**Global inventory rules:**
- Base carrying capacity: **20 kg**.
- One equipped standard backpack: **+10 kg capacity**; the backpack itself weighs 1.0 kg and counts toward carried weight.
- Only one active backpack capacity bonus applies. Carrying a spare backpack does not stack capacity.
- Above capacity through 125%: 10% movement-speed reduction.
- Above 125%: 25% movement-speed reduction and sprint/fast movement is disabled; the player may still move slowly, drop or transfer items.
- No grid, slot, item-volume puzzle or arbitrary category slot limits.
- Stack limits are counts of standardized packages/batches, not individual loose screws, seeds, rounds or produce units.
- Perishable stacks must be quality-homogeneous; provenance-tracked batches must not merge when merging would erase custody or source facts.
- Weight includes ordinary packaging/container for the standardized unit. Vehicle/site bulk stock uses the same unit conversion when transferred into inventory.

#### A. Food and drink

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.food.basic.ration | One ration package | 0.50 kg | 10 |
| item.food.preserved | One preserved-food package | 0.50 kg | 10 |
| item.food.fresh.produce | One 0.5 kg produce batch | 0.50 kg | 10 |
| item.food.raw.ingredient | One 0.5 kg ingredient batch | 0.50 kg | 10 |
| item.food.prepared.meal | One meal package | 0.50 kg | 5 |
| item.water.safe.drink | One factory-sealed 0.5 L drinking-water bottle | 0.50 kg | 10 |
| item.water.untreated | One 0.5 L contained batch | 0.50 kg | 10 |
| item.water.treated | One 0.5 L field-treated water bottle; container included | 0.50 kg | 10 |

#### B. Medical and care

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.medical.dressing | One dressing packet | 0.10 kg | 10 |
| item.medical.general | One medicine dose/package | 0.10 kg | 5 |
| item.medical.special.infection | One special medicine dose | 0.10 kg | 1 |
| item.tool.medical.kit | One reusable medical kit | 1.50 kg | 1 |

#### C. Materials, components and maintenance

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.material.wood.raw | One small raw-wood bundle | 2.00 kg | 5 |
| item.material.wood.processed | One processed-wood bundle | 2.00 kg | 5 |
| item.material.metal.scrap | One mixed-scrap bundle | 2.00 kg | 5 |
| item.material.metal.component | One processed component pack | 1.00 kg | 10 |
| item.material.fastener | One grouped fastener pack | 0.50 kg | 10 |
| item.material.textile | One textile bundle | 1.00 kg | 5 |
| item.material.glass | One protected glass-material pack | 1.00 kg | 5 |
| item.material.electrical | One electrical-component pack | 0.50 kg | 5 |
| item.material.mechanical | One mechanical-component pack | 1.00 kg | 5 |
| item.material.fuel | One litre of common vehicle fuel in a valid container | 0.75 kg | 10 |
| item.material.lubricant | One 0.5 L lubricant container | 0.45 kg | 5 |

#### D. Tools and field equipment

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.tool.hand.general | One general hand-tool set | 2.00 kg | 1 |
| item.tool.cutting | One cutting tool | 1.00 kg | 1 |
| item.tool.fastening | One fastening tool | 0.80 kg | 1 |
| item.tool.agriculture | One basic agricultural tool set | 1.50 kg | 1 |

#### E. Weapons and ammunition

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.weapon.melee.improvised | One improvised melee weapon | 2.00 kg | 1 |
| item.weapon.melee.utility | One dual-purpose utility melee tool | 1.50 kg | 1 |
| item.weapon.melee.purpose | One purpose-built melee weapon | 2.00 kg | 1 |
| item.weapon.firearm.compact | One compact firearm | 2.30 kg | 1 |
| item.weapon.firearm.long | One long firearm | 3.50 kg | 1 |
| item.ammo.compact | One box of 20 compatible rounds | 0.25 kg | 5 |
| item.ammo.long | One box of 20 compatible rounds | 0.40 kg | 5 |

#### F. Clothing, protection and carrying

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.gear.clothing.weather | One weather-protective clothing layer | 1.00 kg | 1 |
| item.gear.footwear | One pair of footwear | 1.50 kg | 1 |
| item.gear.gloves | One pair of gloves | 0.30 kg | 1 |
| item.gear.head.protective | One protective headgear item | 0.80 kg | 1 |
| item.gear.body.protective | One body-protection item | 4.00 kg | 1 |
| item.gear.carry.pack | One standard backpack | 1.00 kg | 1 |

#### G. Utility, access and physical information

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.utility.battery | One standard battery/power cell | 0.25 kg | 5 |
| item.utility.light.portable | One portable light source | 0.40 kg | 1 |
| item.utility.communication.local | One local communication device | 0.30 kg | 1 |
| item.utility.key.access | One key/access credential | 0.05 kg | 1 |
| item.document.field.record | One physical field record/map | 0.10 kg | 1 |

#### H. Agriculture and animal-care inputs/outputs

| Item ID | Standard carried unit | Weight | Max stack |
|---|---|---:|---:|
| item.agriculture.seed.batch | One seed batch sufficient for one small plot sowing | 0.50 kg | 5 |
| item.agriculture.compost | One 2 kg compost sack | 2.00 kg | 5 |
| item.animal.feed | One 2 kg feed sack | 2.00 kg | 5 |
| item.animal.product.egg | One carton of six eggs | 0.45 kg | 5 |
| item.animal.product.milk | One 1 L milk container | 1.03 kg | 3 |

**Representative loadout sanity checks (proposed; not mandatory player presets):**

| Test loadout | Composition summary | Carried weight | Effective capacity | Result |
|---|---|---:|---:|---|
| Basic survival | 2 rations, 2 safe-water bottles, 2 dressings, 1 general medicine, 1 hand-tool set, 1 improvised melee weapon, weather layer, footwear, gloves, light, battery, key and field record | 9.90 kg | 20 kg | 49.5%; no encumbrance penalty |
| Field repair | Standard backpack, utility melee tool, general/cutting/fastening tools, mechanical and metal-component packs, lubricant, fasteners, 2 rations, 2 safe-water bottles, medical kit, weather layer, footwear, light and battery | 15.90 kg | 30 kg | 53.0%; no encumbrance penalty |
| Heavy combat | Standard backpack, long firearm, 2 compatible ammunition boxes, head and body protection, weather layer, footwear, gloves, 2 rations, 2 safe-water bottles, medical kit, light and battery | 17.05 kg | 30 kg | 56.8%; no encumbrance penalty |
| Loaded repair/scavenging haul | Field-repair loadout plus 2 processed-wood bundles, 2 metal-component packs, 2 mechanical packs, 2 L fuel, 1 extra ration and 1 extra safe-water bottle | 26.40 kg | 30 kg | 88.0%; 10% movement reduction |

The same loaded repair/scavenging haul without the backpack weighs 25.40 kg against the 20 kg base capacity, exceeding 125% and triggering the 25% movement reduction/no-fast-movement rule. These checks confirm that ordinary role kits remain mobile while a meaningful resource haul creates a carrying decision; they are arithmetic sanity checks, not playtest evidence.

**Stack/condition exceptions:**
- Weapons, tools, gear, keys, physical documents, communication devices, portable lights and reusable medical kits are non-stackable.
- Ammo stacks are boxes, not loose individual rounds. Exact compatibility remains owned by Combat.
- Fresh produce, raw ingredients, eggs and milk stack only when their quality/safety bands match; no per-unit expiry countdown is shown.
- Seeds stack only when crop species, viability band and provenance requirements match.
- Fuel stacks only when source/quality/compatibility state matches. The vehicle baseline uses one common fuel family.
- Damaged equipment may stack only when condition bands and relevant repair profile match; otherwise separate stacks.
- The standard backpack's +10 kg bonus applies only while equipped/usable; its 1.0 kg weight remains part of the carried load.
- Bulk stock in a site/settlement is aggregated by its authoritative stock system; it is converted to these carried units only when transferred to a character/vehicle.

**Balance guardrail:** the values are intentionally coarse. They should be tuned only if a real loadout or survival decision becomes unreasonable. Do not add hidden volume, weight rounding exploits, backpack tiers or many package-size variants to compensate for an unbalanced roster.

### 6.13 Per-entry common-field and condition-policy crosswalk — PROPOSED

This register reconciles all 50 entries in §6.6 with the common ItemDefinition schema (§4.1), proposed weight/stack baselines (§6.12), condition rules (§8.2), and applicable domain behavior. It is a data-authoring checklist, not a claim that all records have already been exported as machine-readable definitions.

**Common record baseline for all 50 rows**
- definition_version: Proposed v1; status: PROPOSED.
- catalog_revision: item_catalog.full_game.v1 (Proposed catalog release revision; definition_version remains independently scoped to each item_id).
- category/subcategory: use the eight §6.6 categories and the per-entry function below.
- display_name_key / description_key: deterministic keys loc.<item_id>.name and loc.<item_id>.description; translated/display text remains unassigned.
- icon_asset_id / world_visual_asset_id: proposed stable reference keys asset.icon.<item_id>.v1 and asset.world.<item_id>.v1; actual files remain UNASSIGNED_NOT_SHIP. audio_profile_id is N/A unless a distinct item-specific sound is authored.
- tags, recipe_tags, trade_tags, loot_tags and storage_tags: category-tag convention is in §6.14; functional arrays are optional and must be declared only when an owning system consumes them.
- condition_policy and domain profiles follow this table and §8.2. A condition or profile marked N/A is intentionally absent, not a default hidden state.
- persistence_policy and source_provenance_policy follow the explicit identity-class mapping in §6.14 and the authoritative identity-granularity table in §9.1.1.

| # | Item definition ID | Base weight / standard unit | Max stack | Stack / condition policy | Required domain profile or explicit disposition |
|---:|---|---:|---:|---|---|
| 1 | item.food.basic.ration | 0.50 kg / ration | 10 | Count stack; shelf-stable; no condition | Approved +35 Hunger consumable profile |
| 2 | item.food.preserved | 0.50 kg / package | 10 | Count stack; shelf-stable; no condition | Proposed +30 Hunger consumable profile |
| 3 | item.food.fresh.produce | 0.50 kg / batch | 10 | Homogeneous perishable batch: Fresh / Use Soon / Spoiled-Unsafe | Proposed +25 Hunger; freshness/safety profile; crop identity metadata |
| 4 | item.food.raw.ingredient | 0.50 kg / batch | 10 | Homogeneous perishable batch | Recipe-input-only profile; not directly consumable |
| 5 | item.food.prepared.meal | 0.50 kg / package | 5 | Homogeneous perishable batch | Proposed +40 Hunger; prepared-food freshness/safety profile |
| 6 | item.water.safe.drink | 0.50 kg / 0.5 L bottle | 10 | Count stack; no routine condition | Approved +40 Thirst; sealed-safe provenance |
| 7 | item.water.untreated | 0.50 kg / 0.5 L batch | 10 | Batch quality/safety state; no durability | Water-source safety/contamination profile; consumption blocked unless validated safe or treated |
| 8 | item.water.treated | 0.50 kg / 0.5 L bottle | 10 | Count stack with treatment provenance; no durability | Approved +40 Thirst after valid treatment; treatment provenance profile |
| 9 | item.medical.dressing | 0.10 kg / packet | 10 | Count stack; consumable; no condition | Wound-care use profile from Survival/Health |
| 10 | item.medical.general | 0.10 kg / dose/package | 5 | Count stack; consumable; no condition | General Illness treatment profile; never Zombie Infection cure |
| 11 | item.medical.special.infection | 0.10 kg / dose | 1 | Non-stackable consumable; no condition | Zombie Infection state-machine-only consumption profile |
| 12 | item.tool.medical.kit | 1.50 kg / kit | 1 | Non-stackable reusable tool; no routine condition | Medical capability/equipment profile; treatment supplies remain separate |
| 13 | item.material.wood.raw | 2.00 kg / bundle | 5 | Count stack; no condition | Exact recipe item_id references; raw-wood processing compatibility is owner-defined |
| 14 | item.material.wood.processed | 2.00 kg / bundle | 5 | Count stack; no condition | Exact recipe item_id references; processed-wood compatibility is owner-defined |
| 15 | item.material.metal.scrap | 2.00 kg / bundle | 5 | Count stack; no condition | Grouped salvage/material profile |
| 16 | item.material.metal.component | 1.00 kg / pack | 10 | Count stack; no condition | Processed component/repair compatibility profile |
| 17 | item.material.fastener | 0.50 kg / pack | 10 | Count stack; no condition | Grouped fastener/assembly compatibility profile |
| 18 | item.material.textile | 1.00 kg / bundle | 5 | Count stack; no condition | Textile material/repair compatibility profile |
| 19 | item.material.glass | 1.00 kg / protected pack | 5 | Count stack; no condition | Glass material/repair compatibility profile |
| 20 | item.material.electrical | 0.50 kg / pack | 5 | Count stack; no condition | Electrical component compatibility profile |
| 21 | item.material.mechanical | 1.00 kg / pack | 5 | Count stack; no condition | Mechanical component compatibility profile |
| 22 | item.material.fuel | 0.75 kg / litre in valid container | 10 | Count stack by compatible/source-matched batch; no durability | Shared vehicle-fuel transfer profile; source quality/provenance retained |
| 23 | item.material.lubricant | 0.45 kg / 0.5 L container | 5 | Count stack; no condition | Maintenance/repair recipe profile |
| 24 | item.tool.hand.general | 2.00 kg / set | 1 | Non-stackable; Serviceable/Worn/Damaged/Unusable; one band after 10 completed heavy work orders | General tool capability and shared heavy-work wear profile |
| 25 | item.tool.cutting | 1.00 kg / tool | 1 | Non-stackable; Serviceable/Worn/Damaged/Unusable; one band after 10 completed heavy work orders | Cutting capability and shared heavy-work wear profile |
| 26 | item.tool.fastening | 0.80 kg / tool | 1 | Non-stackable; Serviceable/Worn/Damaged/Unusable; one band after 10 completed heavy work orders | Fastening/assembly capability and shared heavy-work wear profile |
| 27 | item.tool.agriculture | 1.50 kg / set | 1 | Non-stackable; Serviceable/Worn/Damaged/Unusable; one band after 10 completed heavy work orders | Basic agricultural capability and shared heavy-work wear profile |
| 28 | item.weapon.melee.improvised | 2.00 kg / weapon | 1 | Non-stackable; four discrete per-instance condition bands; one band after 8 valid impacts | Improvised melee profile |
| 29 | item.weapon.melee.utility | 1.50 kg / tool | 1 | Non-stackable; one shared work/combat condition record; 12 valid combat impacts or one wear event per 10 completed heavy work orders | Dual-purpose utility-melee profile; work and combat wear share one record |
| 30 | item.weapon.melee.purpose | 2.00 kg / weapon | 1 | Non-stackable; four discrete per-instance condition bands; one band after 20 valid impacts | Purpose-built melee profile |
| 31 | item.weapon.firearm.compact | 2.30 kg / firearm | 1 | Non-stackable; four discrete per-instance condition bands; one band after 150 rounds fired by that weapon | Compact firearm handling/ammunition compatibility profile |
| 32 | item.weapon.firearm.long | 3.50 kg / firearm | 1 | Non-stackable; four discrete per-instance condition bands; one band after 150 rounds fired by that weapon | Long firearm handling/ammunition compatibility profile |
| 33 | item.ammo.compact | 0.25 kg / box of 20 | 5 | Count stack; no condition | Exact compatibility declared by weapon data; not inferred from family name |
| 34 | item.ammo.long | 0.40 kg / box of 20 | 5 | Count stack; no condition | Exact compatibility declared by weapon data; not inferred from family name |
| 35 | item.gear.clothing.weather | 1.00 kg / layer | 1 | Non-stackable; no baseline wear | Clothing/exposure profile; visual appearance alone grants no protection |
| 36 | item.gear.footwear | 1.50 kg / pair | 1 | Non-stackable; no baseline wear | Footwear/movement profile only where explicitly supported |
| 37 | item.gear.gloves | 0.30 kg / pair | 1 | Non-stackable; no baseline wear | Explicit hazard-protection profile only |
| 38 | item.gear.head.protective | 0.80 kg / item | 1 | Non-stackable; four discrete per-instance condition bands; one band after 3 significant impacts where it mitigates damage | Head protection profile; RCP_GEAR_REPAIR_01 compatibility |
| 39 | item.gear.body.protective | 4.00 kg / item | 1 | Non-stackable; four discrete per-instance condition bands; one band after 3 significant impacts where it mitigates damage | Body protection profile; RCP_GEAR_REPAIR_01 compatibility |
| 40 | item.gear.carry.pack | 1.00 kg / backpack | 1 | Non-stackable; no baseline wear | Equipment/carry profile; +10 kg only while equipped/usable |
| 41 | item.utility.battery | 0.25 kg / cell | 5 | Count stack; no durability; charge only if a supported device consumes it | Charge/compatibility profile; no routine condition |
| 42 | item.utility.light.portable | 0.40 kg / device | 1 | Non-stackable; functional/battery state only; no routine durability | Light/device compatibility; diagnosed fault repair only where authored |
| 43 | item.utility.communication.local | 0.30 kg / device | 1 | Non-stackable; functional/battery state only; no routine durability | Local communication capability; no implied network coverage |
| 44 | item.utility.key.access | 0.05 kg / key | 1 | Non-stackable; no condition | Exact access-target reference; physical custody only |
| 45 | item.document.field.record | 0.10 kg / record | 1 | Non-stackable; no condition | Physical document identity/provenance; learned knowledge remains a separate record |
| 46 | item.agriculture.seed.batch | 0.50 kg / one-plot batch | 5 | Batch/provenance-compatible stack; no condition or viability decay | Crop species as batch metadata; sowing-input profile |
| 47 | item.agriculture.compost | 2.00 kg / 2 kg sack | 5 | Count stack; no condition | Soil/plot amendment profile only where supported by a valid action |
| 48 | item.animal.feed | 2.00 kg / 2 kg sack | 5 | Count stack; no condition | Explicit group-compatibility/feed-input profile |
| 49 | item.animal.product.egg | 0.45 kg / six-egg carton | 5 | Homogeneous perishable batch | Proposed +25 Hunger; poultry output and food-safety profile |
| 50 | item.animal.product.milk | 1.03 kg / 1 L container | 3 | Homogeneous perishable batch | Proposed +30 Hunger; goat output and food-safety profile |

**Remaining machine-record fields — not yet complete**
- The deterministic localization and asset-reference key conventions, Proposed catalog revision, and category-tag convention are defined in §6.14; translated strings, actual art files, functional tag arrays and asset approval evidence remain unassigned.
- Domain behavior resolves directly by item_id where an exact owner row exists. Separate profile IDs are required only for independently versioned behavior; the five weapon roles and two ammunition families use the existing Combat profile IDs in §6.14.
- Per-entry persistence/provenance class is mapped in §6.14 and §9.1.1; the machine export and static reference validation remain outstanding.
- The matrix records proposed weight, stack and condition baselines; it does not establish final balance, created/licensed assets, loot distribution or production readiness.

**Acceptance rule:** W4.2 item coverage is complete only after all 50 rows are materialized as typed records; required fields are populated, optional fields are N/A only with a valid reason, unresolved fields are explicitly UNKNOWN with an owner, all profile/tag/asset references resolve, duplicate IDs are absent, and automated schema checks pass. This crosswalk advances field visibility but does not by itself close W4.2.

### 6.14 Stable profile, localization, asset and persistence binding policy — PROPOSED

This section resolves how the 50 item definitions bind to their owning domain records without creating duplicate item identities or inventing profile IDs where the owner already keys behavior by item_id.

**Revision and localization keys**
- Proposed catalog release revision: item_catalog.full_game.v1.
- Each active definition uses definition_version = 1 and status = PROPOSED until Product Owner approval.
- Deterministic localization keys are loc.<item_id>.name and loc.<item_id>.description. The key convention is assigned; translated/display text remains a localization deliverable.
- A renamed display string does not change item_id or definition_version. A material behavior change increments the item definition version and follows §3.2.

**Domain profile resolution**

| Item family / IDs | Authoritative resolution | Separate profile ID |
|---|---|---|
| Food, water and medical items: item.food.*, item.water.*, item.medical.*, item.tool.medical.kit | Survival/Medical §3.8 resolves effects/eligibility by exact item_id; Water/World owns source safety and treatment provenance | N/A where the exact item_id row is authoritative; no duplicate use profile |
| Raw ingredients, preserved food, fuel, materials and repair inputs | Crafting §4.2 resolves exact item_id and quantity; Economy/Storage owns stock/custody | N/A unless a future recipe explicitly introduces a distinct processing profile |
| Four tool items | Crafting §§4.2, 5, 8–9 resolves exact item_id, capability and repair eligibility; Inventory owns live condition | N/A where capability is directly keyed by item_id; condition follows §8.2 |
| Weapons: item.weapon.melee.improvised / utility / purpose; item.weapon.firearm.compact / long | Combat §8.6.1 owns the weapon-role profile and resolves the physical item by item_id | equipment_profile_id = WPN_MELEE_IMPROVISED / WPN_MELEE_UTILITY / WPN_MELEE_PURPOSE / WPN_FIREARM_COMPACT / WPN_FIREARM_LONG, respectively |
| Ammunition: item.ammo.compact / item.ammo.long | Combat §8.6.1 owns compatibility and resolves exact family | use_profile_id = AMMO_COMPACT / AMMO_LONG, respectively; weapon definition remains the authority for accepted compatibility |
| Head/body protective gear | Combat §11.2 owns localized protection; Item Catalog §8.2 owns condition/wear | N/A where Combat resolves the exact item_id; no generic armor profile for other clothing |
| Clothing, footwear, gloves and backpack | Survival/Environment and Inventory resolve the exact item_id and declared equipment function | N/A unless an owner document introduces a separately versioned profile |
| Battery, portable light and local communication device | Utility/World and Crafting repair contracts resolve exact item_id, charge/functional state and diagnosed fault | N/A unless a separately versioned device profile is authored |
| Key and physical field record | Access/Quest/Character systems resolve exact item_id plus the referenced lock/evidence target | N/A; the target/evidence reference is instance metadata, not a new item definition |
| Seed, compost, animal feed, eggs and milk | Agriculture §§6.4, 8.5 and Survival §3.8 resolve exact item_id; crop/group identity remains batch/entity metadata | N/A unless a future crop/group-specific processing profile is separately authored |

**Profile rule:** profile IDs are optional fields. If an authoritative owner document contains an exact item_id-keyed behavior row, the item definition omits the separate profile ID and stores only the exact owner reference. If behavior is independently versioned from the item, a stable profile ID is required. Never copy domain behavior into the Item Catalog or create a second item identity.

**Tag policy**
- Required broad category tags use the canonical form tag.category.<category_slug>, with category slugs food_drink, medical_care, materials_components, tools_field_equipment, weapons_ammunition, clothing_protection, utility_access_information and agriculture_animal.
- Functional tags are added only when an owner actually consumes them (for example recipe input, tool capability, ammunition compatibility, storage/perishability, loot eligibility or trade eligibility). Exact tag strings must be declared in the owning schema/register before use; do not infer compatibility from text labels.
- Empty optional recipe/trade/loot/storage tag arrays are valid when no consuming system requires them. The current per-entry resolution is recorded in §6.15: all 50 active definitions receive exactly one broad category tag, while functional arrays remain empty because current owner contracts resolve by exact item IDs, owner profiles and category/manifest tables rather than item-tag filtering.

**Asset reference policy**
- Every physical definition receives proposed stable reference keys asset.icon.<item_id>.v1 and asset.world.<item_id>.v1. They are identifiers for planned slots, not proof of created art files.
- Asset status remains UNASSIGNED_NOT_SHIP until the source file, creator/rights evidence, import profile, review and approval exist in the Art/Visual production register.
- audio_profile_id is N/A by default. Audio is selected from the authoritative world/action event; an item receives a separate audio profile only if a distinct item-specific sound is required by the Audio Bible. Playback never owns item behavior.

**Persistence and provenance binding**

| Identity class | Item IDs / families | Persisted representation |
|---|---|---|
| Simple stack | item.food.basic.ration, item.food.preserved, ordinary ammo, fuel, batteries, medical consumables, common materials, compost, animal feed | item_id + definition_version + quantity + custody; no per-unit instance ID unless a transaction requires one |
| Batch-level | fresh produce, raw ingredients, prepared meals, untreated/treated water, seed batches, eggs, milk | batch ID where quality, safety, crop/group source, treatment provenance or custody must persist; quantity and state move atomically |
| Per-instance equipment | condition-tracked tools, melee weapons, firearms and head/body protective gear; portable utility devices only when a diagnosed fault must persist | item_instance_id + item_id/version + equipment/custody state; condition only where §8.2 declares it |
| Non-stackable equipment without condition | weather clothing, footwear, gloves, backpack and reusable medical kit | item_id + definition_version + quantity 1 + equipped/custody reference; no wear counter or durability |
| Unique reference / entitlement | physical access key, quest/evidence record, special infection medicine | stable instance/entitlement reference and exact target/source provenance; special infection medicine remains one primary source plus one fallback reservation, never two physical doses |
| World entity (not an item instance) | vehicles, buildings, crop plots, animal groups and containers | owning system's world-entity identity and state; no carried-item record |

This mapping is consistent with §§9.1–9.1.1 and 14. It does not make vehicles, buildings, plots, animal groups, services or site stock into carried items.

**Acceptance rule:** the catalog data export must materialize these deterministic key conventions, resolve every non-N/A owner/profile/tag reference, mark every uncreated asset reference UNASSIGNED_NOT_SHIP, and pass §16.1 static validation. The profile/key policy is Proposed and does not claim localized text or art assets have been produced.

## 6.15 Per-entry category and functional-tag resolution — PROPOSED

This section resolves the current tag arrays for the exact 50 active definitions in §6.6. It follows the common schema in §4.1 and the consumer rule in §6.14. The tag arrays are data fields, not permission to infer behavior from display names.

**Current owner-consumer audit**
- Crafting §4.2 and §4.2.1 resolves recipe inputs/outputs by exact item_id and quantity/alternative; recipe-family tags classify recipes and do not replace item compatibility.
- Economy §§7.1.3–7.1.5 resolves stock/loot from the finite building-archetype category matrix, instance history, manifest, scenario and deterministic seed. It does not filter item eligibility through item loot/trade tags.
- Storage/perishability and contamination behavior resolve through the owning batch, condition, freshness, provenance and domain records. No current storage rule consumes an item storage_tags filter.
- Weapon/ammunition compatibility, tool capability, protective effects, treatment eligibility and crop/animal behavior resolve through the exact owner profiles and item_id crosswalks in §6.14 and the specialist documents. A tag must not duplicate or override those authorities.

**Broad category tags**

Every active item receives exactly one `tags[]` category tag. The exact ID membership is:

| Canonical category tag | Count | Active item IDs |
|---|---:|---|
| tag.category.food_drink | 8 | item.food.basic.ration; item.food.preserved; item.food.fresh.produce; item.food.raw.ingredient; item.food.prepared.meal; item.water.safe.drink; item.water.untreated; item.water.treated |
| tag.category.medical_care | 4 | item.medical.dressing; item.medical.general; item.medical.special.infection; item.tool.medical.kit |
| tag.category.materials_components | 11 | item.material.wood.raw; item.material.wood.processed; item.material.metal.scrap; item.material.metal.component; item.material.fastener; item.material.textile; item.material.glass; item.material.electrical; item.material.mechanical; item.material.fuel; item.material.lubricant |
| tag.category.tools_field_equipment | 4 | item.tool.hand.general; item.tool.cutting; item.tool.fastening; item.tool.agriculture |
| tag.category.weapons_ammunition | 7 | item.weapon.melee.improvised; item.weapon.melee.utility; item.weapon.melee.purpose; item.weapon.firearm.compact; item.weapon.firearm.long; item.ammo.compact; item.ammo.long |
| tag.category.clothing_protection | 6 | item.gear.clothing.weather; item.gear.footwear; item.gear.gloves; item.gear.head.protective; item.gear.body.protective; item.gear.carry.pack |
| tag.category.utility_access_information | 5 | item.utility.battery; item.utility.light.portable; item.utility.communication.local; item.utility.key.access; item.document.field.record |
| tag.category.agriculture_animal | 5 | item.agriculture.seed.batch; item.agriculture.compost; item.animal.feed; item.animal.product.egg; item.animal.product.milk |
| **Total** | **50** | **Exactly the active §6.6 roster; no legacy alias or retired candidate is included.** |

**Functional arrays for the current 50-definition release**

For every active definition at catalog revision `item_catalog.full_game.v1`, definition version 1 and Proposed status, the current resolved values are:
- `recipe_tags = []`: exact item_id and quantity/alternative references are authoritative for all nine recipes; no generic item-tag input matcher is currently specified.
- `trade_tags = []`: Economy uses explicit resource category, stock/manifest and owner rules; no current trade-tag consumer is defined.
- `loot_tags = []`: Economy's 18-archetype category eligibility and deterministic stock resolver are authoritative; no per-item loot-tag filter is defined.
- `storage_tags = []`: freshness, safety, contamination, condition, batch and persistence policies are owned by the relevant domain records; no storage-tag filter is defined.
- The `tags[]` category tag is mandatory and exactly one per active item. It is for broad classification only and cannot grant recipe, trade, loot, storage, equipment, weapon or service eligibility.

**No parallel compatibility namespace**
- Weapon profile IDs WPN_MELEE_IMPROVISED, WPN_MELEE_UTILITY, WPN_MELEE_PURPOSE, WPN_FIREARM_COMPACT and WPN_FIREARM_LONG, and ammunition use-profile IDs AMMO_COMPACT and AMMO_LONG remain in their existing profile fields as defined by §6.14. They are not copied into tag arrays.
- Tool capability, medical eligibility, treatment safety, water provenance, crop identity, feed/product compatibility and repairability remain exact owner references or metadata in their authoritative documents; this section adds no inferred functional tag.
- If a future owner introduces a real tag consumer, it must first declare the exact namespace, allowed values, semantics, versioning and validation rules in that owner schema. Only then may the relevant array become non-empty through a catalog revision. Tags never replace exact IDs, profiles or transaction references.

**Acceptance and validation**
1. Parse the active §6.6 roster and require exactly 50 unique active item IDs.
2. Require exactly one valid `tag.category.*` value per active item and require category membership to match the eight groups above.
3. Require `recipe_tags`, `trade_tags`, `loot_tags` and `storage_tags` to be arrays; for this release, require each to be empty unless a cited owner schema revision adds a consuming rule.
4. Reject unknown tag strings, duplicate category tags, legacy/retired IDs, tags used as a substitute for exact item/profile references, and any tag with no declared consumer.
5. Preserve the distinction between tag resolution and actual machine-exported typed records, localization/assets/rights, and automated repository-wide validation; those deliverables remain open.

**Status:** this section resolves the current tag-array semantics at documentation level. It does not claim that 50 machine-readable records have been emitted or validated. All values remain Proposed pending domain-owner and Product Owner review.

### 6.15 Proposed functional tag registry and per-entry arrays — PROPOSED

This section assigns deterministic functional tags to all 50 active item definitions. Tags are lookup/compatibility metadata only: they do not replace exact item_id references, create new behavior, grant eligibility, or authorize substitutions. Every consuming system must still validate the exact item definition/version and its owner-domain rules.

**Tag contract**
- Namespace: tag.<domain>.<role>, lowercase ASCII, stable and language-independent.
- Tags are assigned only where an existing owner system consumes the declared function: Survival/Medical, Crafting, Combat, Inventory/Equipment, Vehicle, Access/Quest or Agriculture/Husbandry.
- Every active item has the broad category tag from §6.14 plus the exact functional tags in the table. Empty functional arrays are not used in this baseline; where a definition has no gameplay tag consumer, its functional array is explicitly N/A with rationale.
- Arrays are unique and lexicographically sorted in exported records. No tag may be inferred from localized name, description, icon, visual asset, material resemblance or item family label.
- A tag is not proof of recipe acceptance, weapon compatibility, medical eligibility, water safety, access permission, equipment protection, or animal/crop compatibility. The exact owner record remains authoritative.
- Adding a new consumer or changing a tag's semantics requires a versioned tag-registry review and a compatibility scan. Removing a tag must not silently invalidate supported saves or authored recipes.

| Item definition ID | Proposed functional_tags array | Authoritative consumer / purpose |
|---|---|---|
| item.food.basic.ration | tag.food.consumable; tag.food.shelf_stable; tag.survival.hunger_input | Survival consumes exact approved ration profile; shelf-stable classification only. |
| item.food.preserved | tag.food.consumable; tag.food.shelf_stable; tag.survival.hunger_input | Survival/Economy; proposed preserved-food use profile remains balance-gated. |
| item.food.fresh.produce | tag.agriculture.harvest_output; tag.food.perishable; tag.recipe.input.fresh_produce | Agriculture output and Crafting preservation input; freshness remains batch state. |
| item.food.raw.ingredient | tag.food.recipe_only; tag.recipe.input.raw_ingredient | Crafting input only; not directly consumable. |
| item.food.prepared.meal | tag.food.consumable; tag.food.perishable; tag.survival.hunger_input | Survival/Economy; freshness and safe provenance remain batch-owned. |
| item.water.safe.drink | tag.recipe.input.safe_water; tag.survival.thirst_input; tag.water.consumable_safe | Survival drinking and approved food-recipe alternative; exact safe provenance required. |
| item.water.untreated | tag.recipe.input.untreated_water; tag.water.untreated | Water/Crafting input; direct consumption blocked unless authoritative safety state permits it. |
| item.water.treated | tag.recipe.input.safe_water; tag.survival.thirst_input; tag.water.consumable_safe | Survival drinking and recipe input after Water safety validation. |
| item.medical.dressing | tag.medical.wound_care | Survival/Health wound-care action; does not imply treatment success. |
| item.medical.general | tag.medical.general_illness | Survival/Health general-illness treatment only; never infection cure. |
| item.medical.special.infection | tag.medical.infection_treatment | Infection state machine only; exact entitlement/primary-fallback rule remains authoritative. |
| item.tool.medical.kit | tag.medical.caregiver_equipment | Treatment readiness/equipment check; does not certify doctor eligibility. |
| item.material.wood.raw | tag.material.wood.raw | Crafting/Economy material input; requires processing where recipe demands processed wood. |
| item.material.wood.processed | tag.material.wood.processed | Crafting/Construction material input. |
| item.material.metal.scrap | tag.material.metal.salvage | Economy salvage classification; not a direct processed-component substitute. |
| item.material.metal.component | tag.material.metal.component; tag.repair.material.metal | Crafting/module/device repair inputs where exact profiles list it. |
| item.material.fastener | tag.material.fastener; tag.repair.material.fastener | Crafting/Construction assembly and repair input. |
| item.material.textile | tag.material.textile; tag.repair.material.textile | Gear/module repair input only where the exact target profile lists it. |
| item.material.glass | tag.material.glass; tag.repair.material.glass | Vehicle/device repair only where the owning profile lists it. |
| item.material.electrical | tag.material.electrical; tag.repair.material.electrical | Device/vehicle repair compatibility; no generic substitution. |
| item.material.mechanical | tag.material.mechanical; tag.repair.material.mechanical | Tool/device/module/vehicle repair where exact profile lists it. |
| item.material.fuel | tag.material.fuel; tag.vehicle.fuel_input | Vehicle fuel transfer and recipe fuel input only under exact quantity/source rules. |
| item.material.lubricant | tag.material.lubricant; tag.repair.maintenance_lubricant | Maintenance/repair input where exact recipe/profile lists it. |
| item.tool.hand.general | tag.tool.capability.general_hand; tag.tool.repair_eligible | Crafting/Construction hand-work readiness and supported repair target. |
| item.tool.cutting | tag.tool.capability.cutting; tag.tool.repair_eligible | Cutting actions only where owner action explicitly requires this tool. |
| item.tool.fastening | tag.tool.capability.fastening; tag.tool.repair_eligible | Fastening/assembly capability where explicitly required. |
| item.tool.agriculture | tag.tool.capability.agriculture; tag.tool.repair_eligible | Basic agricultural actions; does not bypass plot/input/labor rules. |
| item.weapon.melee.improvised | tag.combat.weapon.melee; tag.combat.weapon.role.improvised | Combat profile resolution; exact WPN_MELEE_IMPROVISED remains authoritative. |
| item.weapon.melee.utility | tag.combat.weapon.melee; tag.combat.weapon.role.utility; tag.tool.capability.dual_use | Combat and declared utility-work profile share one physical condition record. |
| item.weapon.melee.purpose | tag.combat.weapon.melee; tag.combat.weapon.role.purpose_built | Combat profile resolution; exact WPN_MELEE_PURPOSE remains authoritative. |
| item.weapon.firearm.compact | tag.combat.weapon.firearm; tag.combat.weapon.role.compact | Combat profile resolution; exact WPN_FIREARM_COMPACT remains authoritative. |
| item.weapon.firearm.long | tag.combat.weapon.firearm; tag.combat.weapon.role.long | Combat profile resolution; exact WPN_FIREARM_LONG remains authoritative. |
| item.ammo.compact | tag.combat.ammunition; tag.combat.ammunition.family.compact | Combat compatibility lookup; weapon record validates exact accepted family. |
| item.ammo.long | tag.combat.ammunition; tag.combat.ammunition.family.long | Combat compatibility lookup; weapon record validates exact accepted family. |
| item.gear.clothing.weather | tag.equipment.clothing; tag.equipment.thermal_layer | Equipment/Survival exposure input; visual appearance alone grants no protection. |
| item.gear.footwear | tag.equipment.footwear | Equipment/Movement profile where explicitly supported. |
| item.gear.gloves | tag.equipment.gloves | Equipment/Hazard profile only where explicitly authored. |
| item.gear.head.protective | tag.combat.protection.head; tag.equipment.protective_gear; tag.repair.target.gear | Combat protection and RCP_GEAR_REPAIR_01 target compatibility. |
| item.gear.body.protective | tag.combat.protection.body; tag.equipment.protective_gear; tag.repair.target.gear | Combat protection and RCP_GEAR_REPAIR_01 target compatibility. |
| item.gear.carry.pack | tag.equipment.carry_capacity | Inventory/Character capacity while equipped and usable; own weight still counts. |
| item.utility.battery | tag.utility.power_cell | Device power/charge input only where an exact device profile consumes it. |
| item.utility.light.portable | tag.utility.device.light; tag.utility.repair_target.diagnosed_fault | Utility function and RCP_WORKSHOP_REPAIR_01 only for declared compatible faults. |
| item.utility.communication.local | tag.utility.device.local_communication; tag.utility.repair_target.diagnosed_fault | Local communication function and diagnosed fault repair; no network coverage implied. |
| item.utility.key.access | tag.access.physical_key | Access system resolves exact target/lock identity; possession does not grant unrelated access. |
| item.document.field.record | tag.information.physical_record | Quest/Character evidence custody; reading/learning is a separate KnowledgeState action. |
| item.agriculture.seed.batch | tag.agriculture.planting_input; tag.agriculture.seed_batch | Agriculture validates crop metadata, plot, season and batch provenance before planting. |
| item.agriculture.compost | tag.agriculture.soil_amendment | RCP_COMPOST_PLOT_01 and Agriculture plot preparation only. |
| item.animal.feed | tag.husbandry.feed_input | Husbandry validates group compatibility, quantity and care schedule. |
| item.animal.product.egg | tag.food.consumable; tag.food.perishable; tag.husbandry.production_output; tag.survival.hunger_input | Husbandry output and Survival consumption; batch safety/freshness remain authoritative. |
| item.animal.product.milk | tag.food.consumable; tag.food.perishable; tag.husbandry.production_output; tag.survival.hunger_input | Husbandry output and Survival consumption; batch safety/freshness remain authoritative. |

#### 6.15.1 Canonical functional-tag vocabulary — PROPOSED

The following 72 tag strings are the complete vocabulary assigned by §6.15. A consumer may use only tags declared in its row; a new tag requires a registry change and cross-document review.

| Namespace / exact tags | Authoritative consumer | Scope |
|---|---|---|
| tag.access.physical_key | Building/Access | Physical key classification; exact lock/target identity remains required. |
| tag.agriculture.harvest_output; tag.agriculture.planting_input; tag.agriculture.seed_batch; tag.agriculture.soil_amendment | Agriculture/Food Production | Crop/plot inputs and outputs; crop metadata and plot readiness remain authoritative. |
| tag.combat.ammunition; tag.combat.ammunition.family.compact; tag.combat.ammunition.family.long; tag.combat.protection.body; tag.combat.protection.head; tag.combat.weapon.firearm; tag.combat.weapon.melee; tag.combat.weapon.role.compact; tag.combat.weapon.role.improvised; tag.combat.weapon.role.long; tag.combat.weapon.role.purpose_built; tag.combat.weapon.role.utility | Combat | Weapon, ammunition and protective-equipment lookup; exact WPN_*/AMMO_* profile and compatibility records remain authoritative. |
| tag.equipment.carry_capacity; tag.equipment.clothing; tag.equipment.footwear; tag.equipment.gloves; tag.equipment.protective_gear; tag.equipment.thermal_layer | Inventory/Equipment; Character; Survival/Environment | Equipment category/function lookup; actual equipped state and protection values remain owner-defined. |
| tag.food.consumable; tag.food.perishable; tag.food.recipe_only; tag.food.shelf_stable | Survival; Economy/Storage; Crafting | Food use and recipe eligibility classification; freshness, safety and exact recipe inputs remain authoritative. |
| tag.husbandry.feed_input; tag.husbandry.production_output | Agriculture/Husbandry | Animal-group feed and production lookup; group compatibility, care and output state remain authoritative. |
| tag.information.physical_record | Quest/Narrative/Character | Physical evidence/document custody; truth, interpretation and learned knowledge are separate records. |
| tag.material.electrical; tag.material.fastener; tag.material.fuel; tag.material.glass; tag.material.lubricant; tag.material.mechanical; tag.material.metal.component; tag.material.metal.salvage; tag.material.textile; tag.material.wood.processed; tag.material.wood.raw | Economy/Storage; Crafting; Vehicle where declared | Material family lookup; no automatic substitution or universal recipe acceptance. |
| tag.medical.caregiver_equipment; tag.medical.general_illness; tag.medical.infection_treatment; tag.medical.wound_care | Survival/Health/Medical | Medical equipment and treatment-role lookup; eligibility, diagnosis, timing and outcome remain Survival/Medical-owned. |
| tag.recipe.input.fresh_produce; tag.recipe.input.raw_ingredient; tag.recipe.input.safe_water; tag.recipe.input.untreated_water | Crafting; Water/Safety | Recipe input classification; exact item_id, quantity, batch safety and provenance are still checked. |
| tag.repair.maintenance_lubricant; tag.repair.material.electrical; tag.repair.material.fastener; tag.repair.material.glass; tag.repair.material.mechanical; tag.repair.material.metal; tag.repair.material.textile; tag.repair.target.gear | Crafting; Inventory; Vehicle where explicitly declared | Repair input/target lookup; target-specific fault and repair-profile compatibility remain required. |
| tag.survival.hunger_input; tag.survival.thirst_input | Survival | Need-input lookup; exact approved effect and safety profile remain authoritative. |
| tag.tool.capability.agriculture; tag.tool.capability.cutting; tag.tool.capability.dual_use; tag.tool.capability.fastening; tag.tool.capability.general_hand; tag.tool.repair_eligible | Crafting; Character/Progression | Tool readiness/capability lookup; condition, actor readiness and recipe requirements remain separately validated. |
| tag.utility.device.light; tag.utility.device.local_communication; tag.utility.power_cell; tag.utility.repair_target.diagnosed_fault | Utility/World; Crafting | Device/power/fault lookup; battery charge, local coverage and diagnosed fault state remain authoritative. |
| tag.vehicle.fuel_input | Vehicle; Economy/Storage | Fuel transfer lookup; compatible source, quality, quantity and tank state remain required. |
| tag.water.consumable_safe; tag.water.untreated | Water/Safety; Survival | Water safety/use classification; treatment provenance and current safety state remain authoritative. |

**Vocabulary governance:** the 72 strings are assigned as proposed tags for the 50 item rows; they do not authorize use by a consumer that has not declared the tag in its own contract. Before executable data export, each listed consumer must confirm its accepted subset and exact comparison semantics. Unconsumed tags must be removed or marked inactive before release rather than retained as decorative metadata.

**Tag registry completeness rule:** every tag string in these arrays must be declared in the consuming owner's tag vocabulary before it is used by executable data. The item catalog assigns the proposed canonical string and consumer, but does not create a second behavior authority. A future item definition must either supply its exact functional tag array or declare functional_tags = [] with a reason and owner approval.

**Acceptance:** the 50-row table is a Proposed functional-tag assignment baseline. It must be exported as typed arrays, checked for duplicates/unknown tags, reconciled with recipe/weapon/tool/access/agriculture owner schemas and validated with static and runtime compatibility tests. No item behavior, compatibility or balance is approved by this tag assignment alone.

## 7. Consumable effect profiles

A consumable definition references a profile owned by the relevant gameplay system. The item catalog does not directly mutate hunger, thirst, health, infection or fatigue.

### 7.1 Food

Survival §3.8 owns the per-item Hunger restoration values: basic ration +35 (approved); preserved food +30, fresh produce +25, prepared meal +40, egg carton +25 and 1 L milk +30 (all Proposed). Raw ingredients are not directly consumable in the baseline. No separate nutrition/satiety meter is added.

### 7.2 Water

Safe water must use the approved safe-water restoration value from the Survival specification. Untreated or contaminated water must not inherit that profile. The UI must communicate safety only when the character has legitimate knowledge.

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

Condition is appropriate only where degradation changes a decision: weapons, selected tools, head/body protective gear, vehicle entities and perishable food quality. Vehicle condition is one vehicle-level 0–100 index; do not create separate durability bars for vehicle components. Do not add durability to every household object.

### 8.2 Condition models

**Chosen baseline models:**

| Item family | Condition model | Wear/transition rule | Gameplay effect |
|---|---|---|---|
| Melee weapons | Four discrete per-instance bands: Serviceable → Worn → Damaged → Unusable | Improvised melee: one band after 8 valid weapon impacts; utility melee: 12; purpose-built melee: 20. Count actual contact events, not swings/animation frames. | Worn: warning only. Damaged: 15% reduction to the weapon's primary effectiveness value. Unusable: cannot be used until repaired. |
| Firearms | Same four discrete per-instance bands | One band after each 150 rounds fired by that weapon. Reloading does not create wear; no wear per frame. | Worn: warning only. Damaged: 15% reduction to the weapon's primary accuracy/handling effectiveness. Unusable: cannot fire until repaired. No random jam simulation; a diagnosed blocking fault is a separate explicit flag. |
| Dual-purpose utility melee tool | One shared condition record across work and combat | Combat contacts use the utility-melee threshold; completed heavy work orders use one wear event per 10 completed tasks. Wear sources share the same band progression. | The same condition affects both work capability and combat; no duplicate tool/weapon durability. |
| General/cutting/fastening/agricultural tools | Four discrete per-instance bands | One band after 10 completed heavy work orders. Simple interactions and failed/cancelled work do not cause wear. | Worn: warning only. Damaged: supported work takes 25% longer or the tool cannot support a task that explicitly requires Serviceable condition. Unusable: cannot satisfy tool requirements. |
| Head/body protective gear | Four discrete per-instance bands | One band after 3 significant impacts where the item actually mitigates damage. Ordinary movement/time does not degrade it. | Worn: warning only. Damaged: provides 50% of its authored protection value. Unusable: provides no protection. |
| Vehicles | Existing numeric 0–100 index with five GDD bands | Vehicle-specific causal events and repairs; see vehicle design. | Vehicle system only; do not convert vehicles to the four item bands. |
| Perishable food/animal products | Batch quality/safety states, not durability | Fresh / Use Soon / Spoiled-Unsafe through the existing coarse storage/time rules. | Food safety/quality only; never item repair. |
| Seeds | No condition in the baseline | Crop species is batch metadata; quantity and custody are tracked. No viability decay or per-seed timer. | A seed batch remains sowable unless an explicit authored event makes it unusable. |
| All other item families | No condition | No passive decay or routine wear. | Quantity, compatibility, access, charge, quality or safety is tracked only where the owning system requires it. |

**Global rules:**
- Worn, Damaged and Unusable are discrete labels, not hidden 0–100 durability meters.
- One completed wear threshold advances exactly one band. Repair restores at most one band per completed valid work order and resets the current band's wear counter; it cannot restore an item if the relevant repair profile disallows it.
- Wear is event/count-based, never real-time decay. No wear occurs while an item is stored, carried, equipped but unused, or during an interrupted/cancelled action.
- A condition change is written once by Inventory for the physical item instance. Combat, Crafting and Character systems send validated use/impact/work events; they do not keep their own duplicate condition values.
- Consumables, ammo, fuel, water, medical supplies, keys, physical records, bulk materials, batteries and the backpack do not receive routine durability.
- A portable light/communication device uses battery/functional state only. It may become disabled by a specific authored damage event, but has no routine durability bar. RCP_WORKSHOP_REPAIR_01 may clear one compatible, diagnosed physical/electrical fault using its declared subsystem inputs; it does not restore charge, repair network availability or add a generic condition band.
- Protective clothing, footwear and gloves have no baseline wear; only head/body protective gear uses the protective condition profile. Both baseline head/body protective items declare RCP_GEAR_REPAIR_01 compatibility through their textile/fastener construction.
- Condition repair reuses the existing recipes and shared resources. It does not create new item IDs or repair tiers unless the owning system explicitly defines a specialized action.

### 8.3 Food quality and safety

Quality, freshness and safety are different concepts. An item can be old but safe, fresh but contaminated, or safe but nutritionally poor. Only implement distinctions that create clear decisions and can be communicated fairly.

### 8.4 Perishability

**Selected design direction — simple batch freshness, not individual expiry tracking:**

- Do not assign a visible expiry date, exact countdown, or unique spoilage timer to every food item.
- Perishable baseline categories are fresh produce, raw ingredients, prepared meals, eggs and milk. Basic ration and preserved food are shelf-stable. Do not add routine freshness tracking to safe-water bottles or non-food materials.
- Perishable food is tracked in a small number of readable batch states: **Fresh**, **Use Soon**, and **Spoiled/Unsafe**. The UI communicates the state, not a fabricated exact expiry date.
- Items of the same type stored together may share one batch state. Do not track every unit separately unless a rare authored quest item genuinely requires it.
- Storage has only a small number of meaningful classes, such as ordinary storage and powered cold storage. Avoid detailed temperature curves, container-by-container modifiers, or electricity accounting solely to preserve food.
- The owning Economy/Storage system advances batch state in coarse, deterministic world-time intervals. It must not create a second calendar or a competing spoilage clock.
- When the game is closed, food state follows the existing authoritative world-time/offline progression policy; never surprise the player with arbitrary spoilage unrelated to elapsed in-game time.
- Spoiled/unsafe food is clearly marked and cannot be consumed as ordinary safe food. Contamination remains a separate state only where it creates a meaningful decision.

Economy §9.2 owns the current Proposed durations: 72 hours Fresh + 48 hours Use Soon for fresh produce, raw ingredients, eggs and milk; 24 hours Fresh + 24 hours Use Soon for prepared meals; powered cold storage halves state-time progression. These broad durations remain Proposed and require balance validation; no individual expiry date is displayed. This policy is pending final Product Owner review.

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

### 9.1.1 Identity granularity

| Granularity | Applies to | Required state |
|---|---|---|
| Per-instance | Condition-tracked weapons, tools and head/body protective gear; unique access keys and quest/evidence records; portable utility devices only when a specific authored functional fault must persist | Stable instance ID; condition/wear only where §8.2 declares it; no duplicate subsystem-owned durability. |
| Batch-level | Fresh produce, raw ingredients, prepared meals, eggs, milk, treated/untreated water, seeds, and any bulk stock whose provenance or quality affects use | Batch ID only where freshness, safety, production source or custody must persist; quantity and state move atomically. |
| Simple stack | Shelf-stable ration/preserved food, ordinary ammunition, fuel, batteries, medical consumables and common materials without special provenance needs | Item ID plus quantity; do not create per-unit records without a gameplay reason. |
| World entity | Buildings, searchable containers, crop plots, animal groups and vehicles | Stable world-entity ID and owning-system state; these are not carried item stacks. |
| Single logical entitlement | Special infection medicine | One entitlement ID with one primary source and one fallback reservation; only one physical dose may exist at a time. |

Crop species and animal-group identity remain metadata on their production batch/entity, not additional item IDs.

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

Economy owns building-level stock categories, quantity bands and deterministic stock resolution (§7.1.3–7.1.5). World/Loot owns container placement, search presentation and depletion interactions against that Economy ledger; it must not create a second per-container stock catalogue. The Item Catalog defines item IDs/metadata only and does not assign guaranteed locations or drop rates.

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

## 18. Versioned data deliverables and owners

The existing specialist documents are the authoritative versioned data sheets for their domains. Do not create duplicate data files. A separate machine-readable export is required only when the implementation pipeline needs it, and it must be generated from the owning source.

| Data deliverable | Authoritative source | Current status |
|---|---|---|
| MVP item subset and approved effect references | This catalog §6.1; Survival §3.8; MVP.md | Minimal subset proposed; Product Owner confirmation remains for physical melee weapon inclusion. |
| Full food/drink roster and safety/quality | This catalog §§6.6, 8.3–8.4; Survival §3.8; Economy §9.2 | Definitions and proposed profiles exist; balance validation remains. |
| Medical and treatment catalog | This catalog §6.6; Survival §§3.8, 9.6 | Item identities and ownership rules defined; final review/validation remains. |
| Weapon and ammunition catalog | Combat §8.6.1; this catalog §6.11 | Five weapon roles, two ammunition families and one-to-one compatibility defined. |
| Materials and components | This catalog §§6.6, 6.12; Economy §7.1.2 | Shared IDs, units and supply conversions defined. |
| Tools, equipment and gear | This catalog §§6.6, 8.2; Crafting §4.2 | Roles, condition ownership and repair compatibility defined. |
| Recipe inputs and outputs | Crafting §4.2 | Nine bounded recipe families and explicit alternatives defined. |
| Loot table and district eligibility | Economy §§7.1.3–7.1.5; World District §§7.4, 13.2 | Eighteen-archetype stock matrix, deterministic resolver and scenario fairness rules defined; seed simulation remains. |
| Agriculture and animal products | Agriculture §§6.4, 8.5; this catalog §6.11 | Four crop outputs and two animal-group outputs map to shared IDs. |
| Localization keys and asset mapping | UX/UI and Art/Visual production documents | Not yet established; remains a production deliverable. |

Each owning source must retain revision, owner, approval status, authority and validation status. Proposed data remains Proposed until approved through project governance. Do not combine all balance numbers into this catalog or silently fork a second source of truth.



- Review the 50-definition proposed full-game roster and approve/revise it at the final Product Owner review.
- Run prototype/loadout tests against the proposed Section 6.12 weights/stacks and Section 8.2 wear thresholds; static sanity checks are recorded in §6.12. Retain condition only on the selected item families.
- Validate the proposed MVP subset against acceptance scenarios and confirm at Product Owner review whether a physical melee weapon is included; the current minimal subset requires only food and safe-water items plus a searchable world-container object.
- Validate the Proposed non-ration food restoration values and batch-freshness durations through representative survival scenarios; the Survival binding and safe-water effects are now explicitly cross-referenced.
- Validate the explicit one-to-one weapon/ammunition compatibility mapping against Combat; no additional ammunition family or cross-loading is part of the baseline.
- Validate the explicit recipe substitutions and exact-ID input rules against Crafting §4.2; no implicit material substitutes are allowed.
- Validate Economy §7.1.5 deterministic building-stock resolution against the 18-archetype matrix and S01/S02/S03 fairness rules; no separate per-container loot table.
- Validate the identity-granularity/provenance policy in §9.1.1 against save, loot and trade integration.
- Establish asset and localization keys.
- Review save compatibility before any released catalog revision.

These are content/production tasks. Product Owner escalation is required only where a choice changes approved game identity, inventory model, survival/infection rules, combat direction or MVP scope.

## 20. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain authoritative.
- Domain systems own their effects and transactions; this catalog owns identity and shared metadata only.
- New catalog definitions and proposed balance values remain Proposed until approved through the project's governance process. Values explicitly inherited from GDD.md/DECISIONS.md (including the basic ration and safe-water restoration anchors) remain approved and must not be silently changed.
- A catalog change must include affected recipes, loot tables, quests, saves, localization, art and tests.
- No ID may be silently renamed or reused.
- This document does not modify code, save schemas or existing implementation.
- No catalog entry is considered implemented, balanced or validated merely because it appears here.

---

**End of document.**
