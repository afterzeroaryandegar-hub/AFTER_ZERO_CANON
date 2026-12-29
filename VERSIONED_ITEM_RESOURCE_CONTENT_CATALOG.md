# AFTER ZERO — Versioned Item & Resource Content Catalog

- Document version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: subordinate to `GDD.md`, `DECISIONS.md`, `MVP.md`, and approved technical architecture.
- Scope: content identity, item/resource definition contract, ownership, versioning, validation, and a proposed starter catalog.
- This document does not approve any proposed item, guarantee loot, change survival values, create a currency, authorize a save-schema migration, or expand MVP 0.1.

## 1. Purpose

Provide one stable, reviewable source for physical item definitions used by scavenging, inventory, survival, equipment, crafting, storage, agriculture, trade, and persistence.

The catalog separates:
1. **Definition** — what an item is and what it can do.
2. **Instance/stack** — the quantity and mutable condition of items currently existing in the world.
3. **Location and custody** — who or what currently owns/holds the stock.
4. **Presentation** — localized names, descriptions, icons, and UI grouping.
5. **Content release** — the catalog version under which definitions are interpreted.

A definition is not a stock record. A catalog entry does not create an item in the world. World placement, loot availability, and guaranteed opportunities require separate authored distribution rules.

## 2. Authority and non-goals

### 2.1 Controlling constraints

- Inventory/economy owns physical stock, quantities, condition, reservations, transfers, and consumption.
- Static item definitions are immutable authored data. Runtime stacks are separate mutable records.
- Item IDs are stable strings and must be unique.
- Inventory capacity is weight-based, not a physical grid. Exact capacity remains a separately resolved product/balance value.
- Food and water consumption belong to the approved MVP loop; MVP contains a limited item/resource set.
- Approved reference effects remain unchanged: basic food restores **+35 Hunger**; safe water restores **+40 Thirst**. These are effect baselines, not a declaration that every food or water item has identical effects.
- General medicine and special infection medicine are distinct concepts. General medicine does not treat Zombie Infection. The special medicine rules and guaranteed opportunity belong to the full-game design and are not an MVP authorization.
- Information, access, labor, and services are not ordinary inventory items.
- The catalog must not create a universal currency or exact market prices.
- The approved MVP save architecture stores JSON primitives and stable IDs; it does not serialize Godot Resources or Nodes.

### 2.2 Explicitly out of scope

This document does not define final loot tables, exact item prices, full recipes, final weapon balance, complete equipment slots, full spoilage simulation, final crop/animal roster, or final building/container placement. Those require their own content and balance reviews.

## 3. Identity model

### 3.1 Stable IDs

Use lowercase ASCII identifiers with dot-separated namespaces:

- `food.*`
- `water.*`
- `medical.*`
- `material.*`
- `component.*`
- `tool.*`
- `equipment.*`
- `weapon.*`
- `ammo.*`
- `clothing.*`
- `agri.*`
- `fuel.*`
- `container.*`
- `misc.*`

Examples are proposed identifiers, not approved content: `food.basic_ration`, `water.safe_bottle`, `medical.general_medicine`.

Rules:
- An ID is permanent once shipped in a public build or referenced by a save.
- Never reuse a retired ID for a different meaning.
- Display names, translated names, icons, descriptions, and balance values may change without changing identity, subject to compatibility review.
- A semantic change that makes old instances unsafe to interpret requires a new item ID or an explicit, tested compatibility rule.
- IDs are case-sensitive in storage; authoring validation should reject uppercase, whitespace, leading/trailing separators, and duplicate IDs.
- IDs must not encode mutable balance values, rarity, localization, or a release number.

### 3.2 Definition identity and instance identity

An item definition has `item_id` and belongs to a declared `content_version`. An individual runtime stack/instance has a separate runtime identity where required by its state.

Stackable homogeneous items may use a stack record with:
- item ID;
- quantity;
- only the mutable per-stack fields needed for gameplay;
- location/custody reference;
- provenance or transaction reference where relevant.

Items with materially different condition, ownership restrictions, contamination, or unique installed components must not be merged into one stack unless the stack model preserves those distinctions.

### 3.3 Units and quantities

Use explicit canonical units:
- countable discrete goods: integer `unit` quantity;
- liquids and bulk materials: define a single canonical measure per item family before implementation;
- weight: authored in kilograms as a positive finite numeric value per unit or per declared package;
- time: seconds or game-time units only where the owning system requires it.

Do not silently mix package count, volume, and mass. A bottle is a countable package; its liquid volume is a separate authored property if gameplay needs it. Conversion rules must be explicit and tested.

## 4. Definition data contract

Every physical item definition should provide the required core fields below. Optional fields are present only when they have gameplay meaning.

| Field | Requirement | Meaning |
|---|---|---|
| `item_id` | Required | Stable unique identifier |
| `definition_version` | Required | Revision of this definition's semantics |
| `content_version_min` | Required | Earliest catalog release containing it |
| `category` | Required | Controlled category |
| `tags` | Required | Controlled functional tags; may be empty |
| `display_name_key` | Required | Localization key, not literal UI text |
| `description_key` | Required | Localization key |
| `unit_kind` | Required | `count`, `mass`, or another explicitly registered unit |
| `base_weight_kg` | Required for carried goods | Weight per declared unit/package |
| `max_stack` | Required | Positive integer; 1 for non-stackable |
| `is_consumable` | Required | Whether use can consume quantity |
| `condition_model` | Required | `none`, `durability`, `freshness`, `quality`, or explicitly registered model |
| `effects` | Conditional | Typed effect references owned by a gameplay system |
| `compatible_use_tags` | Optional | Valid use contexts |
| `storage_tags` | Optional | Storage handling requirements |
| `substitution_group` | Optional | Explicitly approved substitute family |
| `icon_key` | Required for UI-visible MVP items | Asset/localization-independent icon reference |
| `source_status` | Required | Proposed, approved, retired, or disabled |
| `notes` | Optional | Authoring constraints, not runtime logic |

Validation rules:
- Reject unknown categories, condition models, effect types, and unit kinds.
- Reject NaN, infinity, negative weight, zero/negative stack limits, and malformed IDs.
- A consumable must define a valid use contract; an effect may not be implemented by parsing its display name.
- Do not add condition tracking to trivial items with no meaningful degradation.
- Do not place authoritative stock, location, or mutable condition values in the shared static definition.
- The data contract is a proposed content schema, not an authorization to change the existing save envelope.

## 5. Ownership and system interfaces

| Concern | Authoritative owner | Catalog responsibility |
|---|---|---|
| Item identity and static properties | Content definitions | Defines stable immutable data |
| Quantity and stack state | Inventory/Economy | Declares stack limits and unit |
| Weight and carry calculation | Inventory | Supplies per-unit/package weight |
| Food/Hunger effects | Survival | Declares typed effect reference/value |
| Water/Thirst effects and safety knowledge | Survival + water-quality domain | Declares item class and effect; does not reveal hidden contamination |
| Illness and treatment | Medical system | Declares medical item identity and valid use target |
| Durability and repair state | Equipment/repair domain; stock remains Inventory-owned | Declares whether condition applies |
| Recipe inputs/outputs | Crafting/Food Processing | References item IDs and quantities |
| Crop/animal output | Agriculture | References item IDs; does not duplicate stock |
| Storage and spoilage | Economy/Storage | Declares storage tags and freshness model |
| Loot placement and depletion | World/scavenging | References definitions; creates stock only through authored placement |
| Localization and icon presentation | UX/content pipeline | Supplies keys and asset references |
| Save/load | Persistence | Serializes runtime IDs/state, never the Resource object |

Single-writer rules:
- No system directly edits another system's authoritative quantity.
- A pickup, use, drop, transfer, trade, production output, or reward is a validated transaction with a stable event/transaction ID.
- A failed transaction must not consume an item or create output.
- Replaying a completed transaction must not duplicate or remove stock.
- UI can request an action and display its result; it cannot grant, consume, or mutate an item itself.

## 6. Proposed category taxonomy

The following categories establish a consistent content vocabulary. They do not imply that all categories are in MVP.

| Category | Namespace | Typical properties |
|---|---|---|
| Food | `food.*` | edible, hunger effect, freshness when meaningful |
| Water and drink | `water.*` | thirst effect, safety/knowledge state, package |
| Medical | `medical.*` | use target, treatment role, limited availability |
| Materials | `material.*` | mass, processing role, storage |
| Components | `component.*` | compatibility tags, condition if meaningful |
| Tools | `tool.*` | tool tags, durability only when justified |
| Equipment | `equipment.*` | equipment family, compatibility, condition |
| Weapons | `weapon.*` | combat contract, condition, noise profile reference |
| Ammunition | `ammo.*` | compatible weapon tags, quantity |
| Clothing | `clothing.*` | body coverage, environmental/protection tags |
| Fuel | `fuel.*` | fuel type, safe handling, quantity unit |
| Agricultural inputs | `agri.*` | seed/input identity, crop compatibility |
| Containers | `container.*` | capacity and permitted contents if carried as an item |
| Miscellaneous | `misc.*` | only when no stable functional category applies |

Non-item records:
- route knowledge, rumors, permissions, trust, access rights;
- labor, time, medical service, repair service, transport service;
- world resources that remain fixed nodes until harvested;
- buildings, stations, crop plots, animal groups, and construction modules.

These records may reference item IDs but must not be forced into the physical inventory model.

## 7. Proposed starter content candidates

All entries in this section are **PROPOSED CANDIDATES** for content planning. They are not final loot promises, not a complete item roster, and not individually approved. The MVP subset must be selected only from the already approved MVP scope and then validated against its acceptance journey.

### 7.1 MVP candidate set — deliberately narrow

| Proposed ID | Display concept | Purpose | MVP status |
|---|---|---|---|
| `food.basic_ration` | Basic food | Consumed to restore Hunger using the approved +35 baseline | Candidate for the limited food item |
| `water.safe_bottle` | Safe water | Consumed to restore Thirst using the approved +40 baseline | Candidate for the limited water item |
| `food.preserved_food` | Preserved food | Alternative food identity for future content | Excluded unless MVP needs it |
| `water.unknown_bottle` | Unknown water | Supports uncertainty only if the MVP design explicitly needs it | Excluded unless approved and tested |
| `misc.scavenged_supply` | Scavenged supply | Not a valid shippable item definition; placeholder label only | Do not implement as a generic catch-all |

MVP rules:
- The smallest valid implementation may contain one food definition and one safe-water definition, plus only the additional limited items needed for the approved threat/interaction loop.
- The actual MVP item list is a content decision to be finalized before production placement; this document does not silently choose a weapon, ammunition, medical supply, or tool roster.
- The +35 and +40 values must remain attached to their approved survival effects, not hardcoded in UI or loot code.
- MVP does not require fatigue, temperature, infection medicine, general illness treatment, crafting, agriculture, trade, or vehicles.
- If the MVP needs a weapon or defensive item to satisfy the approved combat option, its exact type and balance must be specified in the combat content pass rather than inferred from this catalog.

### 7.2 Full-game candidate families

| Family | Candidate IDs (illustrative) | Key constraints |
|---|---|---|
| Food | `food.canned_meal`, `food.dry_ration`, `food.fresh_produce`, `food.raw_ingredient` | Nutrition, preparation, freshness, storage |
| Water | `water.sealed_bottle`, `water.treated_container`, `water.untreated_source` | Quality knowledge, treatment, container |
| Medical | `medical.dressing_basic`, `medical.general_medicine`, `medical.special_infection_medicine` | Distinct treatment contracts; no cross-treatment |
| Materials | `material.timber`, `material.scrap_metal`, `material.fabric`, `material.fasteners` | Weight, processing, source depletion |
| Components | `component.mechanical_parts`, `component.electrical_parts` | Compatibility and condition where meaningful |
| Tools | `tool.hand_tool_set`, `tool.repair_kit` | Tool tags, condition, repairability |
| Fuel | `fuel.vehicle_fuel`, `fuel.generator_fuel` | Type compatibility, storage safety |
| Agriculture | `agri.seed_vegetable_a`, `agri.soil_amendment` | Crop-specific rules and season |
| Clothing | `clothing.weather_layer`, `clothing.work_gloves` | Coverage, fit, condition, exposure |
| Ammunition | `ammo.placeholder_caliber_a` | Must not ship until weapon compatibility and balance are defined |

Candidate names are intentionally generic. The final world-specific roster, brand labels, packaging, quantities, values, and distribution remain open.

## 8. Effect contract

Effects are typed data interpreted only by their owning system. The catalog may declare a reference and authored magnitude; it must not embed executable logic.

Proposed shape:
- `effect_type`: registered effect identifier;
- `target_domain`: owning system;
- `magnitude`: numeric value with declared unit;
- `duration_game_seconds`: optional and only when relevant;
- `stacking_policy`: explicit enum;
- `conditions`: validated tags or conditions;
- `event_id_policy`: idempotent consumption/use identity.

Examples:
- Basic food references `survival.hunger_restore` with magnitude +35.
- Safe water references `survival.thirst_restore` with magnitude +40.
- General medicine references the General Illness treatment contract only; it must never reference the Zombie Infection treatment contract.
- Special infection medicine, if later included in full-game content, references only the approved special-infection treatment contract.

Do not let item definitions call arbitrary scripts, execute formulas, or name methods dynamically. Unknown effect types fail validation and cannot be consumed as if successful.

## 9. Stack, weight, condition, and freshness

### 9.1 Stack policy

- Stack only items with the same definition and compatible mutable state.
- Quantity is a positive integer for countable packages.
- A partial use decrements quantity atomically.
- If the last unit is consumed, remove the stack only after the effect transaction commits.
- Unique equipment, weapons, and items with individually meaningful installed parts or condition may be non-stackable.
- Never split or merge stacks in a way that loses provenance, contamination, condition, or reservation state.

### 9.2 Weight policy

- Weight is calculated from item definition and quantity, plus any explicitly modeled packaging where needed.
- Inventory reports carried weight and configured capacity; it does not simulate a physical grid.
- A single authoritative calculation is used for pickup eligibility, transfer, UI, and save validation.
- Do not introduce volume simulation for every item. Add volume only for a demonstrated gameplay need such as vehicle cargo or storage constraints.

### 9.3 Condition and freshness

Condition is optional and domain-specific:
- durability for tools/equipment where wear affects use;
- freshness for perishable food where spoilage affects safety or value;
- quality for produced goods where outcome matters;
- no condition field for stable non-degrading goods.

Only the Economy/Storage domain owns spoilage and degradation timing. Food preparation and agriculture may request or report state changes through that domain; they must not run independent spoilage clocks.

## 10. Storage, location, custody, and provenance

Each runtime stock record must resolve to exactly one authoritative state:
- carried by a named actor;
- stored at a named container/site;
- held by a named settlement/site inventory;
- reserved for a named transaction/work order;
- in transit under a named operation;
- consumed, destroyed, or otherwise retired with a recorded cause.

A stack cannot be simultaneously counted in a personal inventory and settlement aggregate. Aggregates are derived views, not duplicate stock.

Where needed, provenance records:
- source container or world placement ID;
- pickup/production/trade transaction ID;
- current owner/custodian;
- transfer history summary;
- loss/destruction reason.

Do not retain unbounded transaction history inside every item instance. Use stable transaction records and bounded provenance references.

## 11. Loot and world placement interface

World/scavenging content references item definitions through explicit placement profiles:
- container or placement profile ID;
- allowed item IDs or category/tag constraints;
- finite quantity/range authored for the scenario;
- district/building context;
- depletion and respawn policy;
- seed/scenario compatibility;
- rarity or weighting only when supported by a tested distribution;
- guaranteed opportunity constraints where approved.

Rules:
- A catalog entry is never automatically loot.
- No universal container rolls every item category.
- District tendencies are not guarantees.
- Reloading, leaving and re-entering, or repeating a search must not reroll depleted stock.
- Randomization, if used, is deterministic for the world/scenario seed and versioned content.
- Guaranteed content opportunities must be validated across all valid starting configurations; a probability statement is not a guarantee.
- The special infection medicine requirement in the survival design remains a full-game distribution constraint, not an MVP item requirement.

## 12. Content versioning and compatibility

### 12.1 Version layers

Keep these distinct:
- `catalog_version`: release identity for the complete item catalog;
- `definition_version`: semantic revision of one item;
- `content_version`: broader authored world/content release that may include catalog, placement profiles, recipes, and other definitions;
- `save_format_version`: persistence envelope/schema version owned by the technical persistence design.

Changing an item balance value does not automatically require a save-format change. Changing the meaning or shape of persisted instance state may require a content compatibility decision and possibly a separately approved save-format change.

### 12.2 Compatibility rules

- Never silently reinterpret an existing saved item ID.
- Unknown item IDs in a save cause a controlled compatibility failure or a specifically approved fallback; never fabricate a replacement item.
- Removed items are marked retired/disabled, not deleted from historical identity records.
- A retired definition remains readable for any supported save/content version that can contain it.
- Renames change localization keys or text, not stable IDs.
- Catalog changes are reviewed for inventory, loot, recipes, trade, survival effects, and save/load impact.
- No migration is authorized by this proposal.

### 12.3 Release manifest

A content manifest should record:
- catalog version;
- content version;
- ordered definition list or deterministic digest;
- required minimum game build;
- compatibility notes;
- validation report identity.

The digest must be calculated from a canonical serialization with deterministic field ordering and normalized numeric/string representation. Do not hash editor-specific formatting or unstable resource paths as the sole identity.

## 13. Localization and UI presentation

- Display names and descriptions use localization keys.
- Internal IDs are never shown as player-facing labels.
- Quantity, unit, weight, condition, freshness, and effect preview are displayed only when meaningful and known to the player.
- Hidden contamination must not be revealed by an omniscient item tooltip.
- UI must distinguish known-safe, treated, and unknown/untreated water only according to the player's information.
- Persian RTL layouts must preserve readable quantities, Latin IDs when shown in debug tools, and unambiguous unit formatting.
- Item icons must not be used as the only distinction between functionally different items; pair iconography with labels and accessible text.

## 14. Validation and automated QA

Required content validation:
1. Every ID matches the namespace grammar and is unique.
2. Every referenced localization key exists.
3. Every icon key required by the target build resolves.
4. Every effect type and target domain is registered.
5. Every item has valid unit, weight, and stack values.
6. Consumable definitions have valid effect contracts.
7. Every recipe, placement profile, equipment compatibility reference, and loot entry resolves to an existing item ID.
8. No retired item is emitted by a current placement profile.
9. No incompatible mutable states are merged into one stack.
10. No item definition contains runtime quantity, owner, location, or save data.
11. No item effect changes a domain outside its declared owner.
12. Catalog manifest digest is deterministic across repeated builds.

Required behavior tests:
- pickup increments exactly one authoritative stock location;
- use consumes quantity exactly once;
- failed use leaves quantity unchanged;
- partial stack consumption preserves remainder;
- duplicate transaction replay has no second effect;
- transfer failure reconciles reservation and custody;
- save/load restores the same item IDs, quantities, and mutable state;
- unknown IDs fail safely;
- catalog version mismatch is explicit and does not silently mutate the save;
- weight calculations agree across pickup, inventory UI, transfer, and save validation;
- basic food and safe water preserve the approved +35/+40 effects.

## 15. Performance and implementation guidance

- Load immutable definitions once through the approved content-loading boundary.
- Avoid repeated filesystem lookups or resource parsing in per-frame paths.
- Use compact typed runtime stack records; do not instantiate a scene node for every inventory unit.
- Keep item IDs and definition references stable; cache resolved definitions where appropriate.
- Validate content in editor/build/test tooling rather than repeatedly validating the entire catalog during gameplay.
- Keep the MVP catalog intentionally small.
- No database, cloud catalog, remote content delivery, mod loader, or runtime hot-reload system is required.
- Use Godot Resources for authored static definitions as specified by the approved architecture; serialize only validated JSON-compatible runtime state into the existing save envelope.

## 16. MVP 0.1 boundary

MVP 0.1 remains exactly the approved scope in `MVP.md`.

Within the MVP:
- a limited set of authored food, safe-water, and any explicitly required threat/interaction items;
- stable item IDs;
- basic inventory stacks and weight/capacity handling according to the approved implementation decision;
- basic scavenging and consumption;
- reliable save/load of runtime inventory state;
- simple finite placement and depletion appropriate to the small authored neighborhood.

Outside MVP:
- full item/equipment catalog;
- crafting and construction recipes;
- agriculture, animal husbandry, and food processing;
- full medical and infection item roster;
- trade, currency, dynamic market valuation, and settlement stock simulation;
- vehicles, fuel economy, and logistics;
- complex freshness, spoilage, quality, provenance history, and large-scale resource networks;
- modding and runtime content updates.

This catalog must not be used to pull any excluded feature into MVP.

## 17. Open content decisions

The following remain unresolved and must not be guessed:
- final MVP item roster beyond the approved functional requirements;
- final names, brands, packaging, and visual identity of food/water items;
- whether MVP needs more than one food or water definition;
- exact weight, package quantities, stack limits, and carrying capacity;
- exact item list required to make the MVP combat/stealth/escape options viable;
- final medical item roster and availability;
- final weapon/ammunition and equipment roster;
- exact unit convention for bulk resources and liquids;
- freshness/spoilage thresholds and storage conditions;
- final loot tables and district distributions;
- catalog release cadence and supported save compatibility window.

## 18. Change governance

- Keep this document Proposed until reviewed by the Product Owner where product content decisions are involved.
- Specialist teams may propose additional entries, but must supply stable IDs, ownership, use contract, balance rationale, and QA cases.
- Do not update `DECISIONS.md` or `MVP.md` merely because an item appears here.
- Approved product values remain controlling even if an implementation or content author prefers different values.
- Any change affecting persisted identity or save compatibility requires a separate technical review and approval under the existing architecture.
- Record retired IDs and compatibility decisions; never recycle identity.

## 19. Completion criteria for this deliverable

This document is ready for specialist review when:
- identity and ownership rules are explicit;
- MVP and full-game content are separated;
- all proposed examples are visibly non-canonical;
- versioning is separated from save-format versioning;
- economy, survival, crafting, agriculture, UI, and persistence contracts are aligned;
- validation and regression requirements are testable.

**Final status:** Proposed content specification only. No item roster, loot table, balance table, save migration, or MVP expansion is approved by this document.
