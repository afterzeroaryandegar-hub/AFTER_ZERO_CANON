# AFTER ZERO — Item, Resource & Content Catalog Framework

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: GDD.md, MVP.md, DECISIONS.md.
- Related systems: Economy, Crafting/Construction, Survival/Medical, Combat, Agriculture/Food, Vehicles, World Districts, Factions and Persistence.
- Scope: shared data contract, taxonomy, identity, distribution and validation framework for gameplay items/resources.
- MVP boundary: this framework does not expand MVP 0.1 or approve a full item roster, exact quantities, prices, drop rates or balance values.

> This document establishes how content definitions should be organized and validated. It is not a final item spreadsheet. Specific content entries and numeric tuning require separate review and testing.

## 1. Purpose

AFTER ZERO contains many interacting resource and item domains. Without a shared content contract, systems may create incompatible IDs, duplicate definitions, conflicting weight values, inconsistent condition rules or invalid save references.

This framework defines:
- stable content identity;
- a shared item/resource definition schema;
- taxonomy and functional tags;
- stack, weight, condition and perishability conventions;
- system ownership and transaction boundaries;
- content distribution metadata;
- localization and presentation fields;
- versioning and compatibility;
- validation and QA;
- MVP-specific content restrictions.

The goal is a coherent, data-driven catalog that supports the full game without requiring a large or complex item roster.

## 2. Authority and unknowns

### 2.1 Approved constraints

- Inventory is based on weight and carrying capacity, not a physical grid or slot puzzle.
- Scavenging and resource collection are core gameplay activities.
- Food and water are consumed through survival systems.
- Crafting, repair, construction, equipment and trade exist in the broader product direction.
- Resources have district-specific opportunities and meaningful scarcity.
- The economy must avoid unlimited, causeless restocking.
- Essential resources must not depend on one mandatory location without valid alternatives.
- Full-game content should remain practical and readable rather than creating hundreds of redundant items.
- MVP 0.1 uses only a limited set of items/resources required by MVP.md.

**Roster authority:** ITEM_RESOURCE_CONTENT_CATALOG.md Section 6.6 is the controlling proposed full-game item/resource roster and owns the 50 functional definitions. This framework owns schema, identity, stack/weight/condition/persistence contracts; it must not maintain a competing item list. Combat, agriculture and vehicle documents own their respective domain archetypes and balance profiles while referencing shared item IDs.

### 2.2 Unknowns not resolved here

Do not infer:
- exact item names or brands;
- final item count;
- stack sizes;
- weights;
- capacity values;
- prices or barter values;
- loot quantities or probabilities;
- weapon damage, range or ammunition statistics;
- food nutrition or medical effects;
- exact district-specific spawn tables;
- exact crafting recipes or yields;
- final content IDs for shipped assets.

Examples in this framework are illustrative only.

## 3. Content identity model

### 3.1 Definition ID

Every reusable content definition must have a stable logical ID that is:
- unique;
- immutable after publication where practical;
- independent of display name and translation;
- safe to reference from saves, recipes and world placements;
- never reused for a different semantic item.

Proposed ID format:
- lowercase ASCII;
- category prefix;
- stable descriptive token;
- no localized words;
- no mutable balance values.

Example pattern only: `item.food.preserved`. This is not a final content ID.

### 3.2 Definition version

A definition version changes when the meaning or compatibility of its data changes. Cosmetic text corrections may not require a gameplay schema version change, but balance/content changes must be traceable.

Each definition should record:
- content ID;
- definition version;
- schema version;
- status (`Draft` / `Proposed` / `Approved` / `Deprecated` / `Retired`);
- owner;
- source document;
- compatibility notes;
- change history.

### 3.3 Instance identity

Most common stackable items do not need a unique ID per physical unit. Unique instance IDs are reserved for objects whose individual history matters, such as:
- named/unique equipment;
- persistent vehicles;
- authored quest objects;
- selected tools with individual condition/history;
- other explicitly identity-bearing objects.

Do not create per-unit identity for ordinary consumables without a gameplay reason.

## 4. Shared item definition schema

A proposed item definition may include:

| Field | Purpose | Required? |
|---|---|---|
| `item_id` | Stable logical identity | Yes |
| `schema_version` | Definition data contract version | Yes |
| `definition_version` | Content revision | Yes |
| `display_name_key` | Localization key | Yes |
| `description_key` | Localization key | Optional |
| `category` | Player-facing category | Yes |
| `tags` | System queries and compatibility | Yes |
| `unit_name_key` | Unit label where relevant | Optional |
| `stack_policy` | Stack behavior | Yes |
| `max_stack` | Maximum stack quantity | Conditional |
| `unit_weight` | Carry weight contribution | Conditional |
| `condition_policy` | Whether condition exists | Yes |
| `durability_policy` | Whether durability exists | Yes |
| `perishability_policy` | Whether freshness/degradation exists | Yes |
| `storage_tags` | Valid storage requirements | Optional |
| `usable_actions` | Supported action IDs | Optional |
| `equip_profile` | Equipment compatibility | Optional |
| `recipe_tags` | Crafting/processing compatibility | Optional |
| `trade_tags` | Trade restrictions/eligibility | Optional |
| `world_distribution_tags` | Placement/distribution constraints | Optional |
| `icon_ref` | Presentation asset reference | Optional |
| `content_owner` | Static definition/registry owner (normally the Item Catalog); this is distinct from gameplay behavior ownership | Yes |
| `domain_owner_refs` | Typed references to the gameplay systems that own use, state, compatibility or transactions | Optional |
| `compatibility_policy` | Save/content compatibility | Yes |

Do not add empty or meaningless fields to every item. Conditional fields should exist only when the system uses them.

**Owner-field semantics:** `content_owner` identifies the registry responsible for the static definition and stable item identity. For the active full-game roster this is `Item Catalog`. Domain behavior/state/transaction owners remain the systems in §9 and are referenced separately through optional `domain_owner_refs`; this field never transfers their write authority to the catalog.

### 4.1 Runtime state vs static definition

Static definitions describe what an item type is. Runtime records describe the current quantity, condition, location and ownership.

Never mutate a shared definition resource to represent an individual item's current condition or stock. Multiple instances may reference the same definition while maintaining separate runtime state.

## 5. Taxonomy and category model

Proposed top-level categories:

1. Food and ingredients
2. Water and drink
3. Medical and treatment
4. Materials and construction resources
5. Tools and utility equipment
6. Weapons and ammunition
7. Clothing and protection
8. Fuel and energy
9. Mechanical/electrical components
10. Agricultural inputs and outputs
11. Animal feed and husbandry supplies
12. Containers and storage equipment
13. Quest/story objects
14. Information/access/service records where represented as data

The 14 entries above are conceptual taxonomy facets from this framework, not a second final category registry. The active 50-definition roster in `ITEM_RESOURCE_CONTENT_CATALOG.md` consolidates them into eight canonical `category` values (food_drink, medical_care, materials_components, tools_field_equipment, weapons_ammunition, clothing_protection, utility_access_information and agriculture_animal). The active catalog's eight values control current records; do not materialize 14 parallel top-level categories or duplicate item identities.

Categories are for navigation and organization. System compatibility must use explicit tags or typed definitions, not string matching against display names.

### 5.1 Tags

Tags should express behavior or compatibility, not duplicate category names.

Potential tag families:
- `consumable`;
- `food`;
- `drink`;
- `medical`;
- `repair_material`;
- `construction_material`;
- `tool`;
- `weapon_melee`;
- `weapon_ranged`;
- `ammunition`;
- `fuel`;
- `perishable`;
- `fragile`;
- `flammable`;
- `quest_bound`;
- `tradeable`;
- `restricted_storage`.

The families above are conceptual examples, not literal serialized tag strings. For the proposed 50-item full-game roster, use the 72 exact namespaced functional tags in `ITEM_RESOURCE_CONTENT_CATALOG.md` §6.15.1. The final tag vocabulary must be centrally validated. Avoid free-form synonyms such as `med`, `medical_item` and `medicine` for the same meaning.

## 6. Stack, quantity and weight rules

### 6.1 Stack policy

Proposed policies:
- Stackable: identical definition and compatible condition state can share a stack.
- Condition-separated: stacks split when condition/freshness bands differ materially.
- Unique instance: each item instance retains its own identity.
- Non-stackable: quantity is one per inventory record, but does not automatically imply a unique persistent identity.

Stack policy must be consistent between inventory, storage, trade, crafting and save/load.

### 6.2 Weight

Inventory is weight-based. Each item definition that contributes to carrying load must provide a unit weight or an explicitly documented alternative.

Rules:
- quantity × unit weight produces the base stack weight;
- equipped weight handling must follow the approved inventory rule;
- container contents must not be counted twice if the container itself is carried;
- vehicle cargo and settlement storage use their own capacity rules;
- UI displays a consistent weight unit and locale formatting;
- no slot-grid capacity is introduced.

Exact units, capacity, overload thresholds and movement penalties remain balance decisions.

### 6.3 Quantity precision

Use integer quantities for discrete countable goods. Use a fixed, explicitly versioned precision model only for resources that genuinely require fractional amounts. Avoid floating-point drift in item counts and transactions.

## 7. Condition, durability and perishability

### 7.1 Condition

Condition is included only when it creates a meaningful gameplay difference. Examples may include damaged tools, degraded equipment or compromised containers.

Do not apply condition to every food item or trivial prop by default.

### 7.2 Durability

Durability is distinct from condition:
- condition may describe current state/quality;
- durability may describe remaining usable capacity or wear.

If both are used, their relationship must be explicit. Avoid two independent bars that communicate the same information.

### 7.3 Perishability

Perishable items require one authoritative owner for freshness/degradation state, storage effects, time basis and contamination/quality where implemented.

For perishable food batches, Economy/Storage owns the authoritative batch freshness/safety state, accumulated exposure, storage-rate calculation and spoilage transition, regardless of whether the batch is site-stored, player-carried or in transit. It advances that state from the single authoritative SimulationClock. Inventory owns physical item/stack quantity, custody and non-food item-instance condition; carried food stores a reference to the Economy-owned batch state and must not create, reset, independently advance or duplicate freshness/quality state. Economy/Storage commits freshness transitions through the appropriate inventory/economy transaction boundary. Food production and UI consume the authoritative batch state. This distinction prevents a second freshness clock while preserving Inventory's authority over physical custody and non-food condition.

### 7.4 No hidden degradation

A condition or freshness change must have a defined cause and visible player-facing consequence. Do not apply arbitrary degradation simply to force item turnover.

## 8. Use, equipment and action contracts

Each usable item must declare supported action IDs. The item definition does not itself execute gameplay effects.

Examples:
- consume;
- equip;
- inspect;
- repair;
- process;
- refuel;
- transfer;
- quest handoff.

Action flow:
1. UI requests an action against a specific item/runtime record.
2. Owning gameplay system validates eligibility and requirements.
3. Transaction commits once.
4. Owner emits authoritative result/state change.
5. UI updates after confirmation.

A display name or item tag must never be sufficient authority to execute a gameplay effect.

## 9. System ownership and integrations

| Concern | Owner | Catalog responsibility |
|---|---|---|
| Definition identity | Content registry | Stable ID/version and validation |
| Player-carried quantity/custody and non-food item condition | Inventory | Owns player/carrier-held item/stack quantity and custody plus non-food instance condition; carried food references Economy/Storage's authoritative batch freshness state |
| Carry weight | Inventory | Read unit weight |
| Consumption effect | Survival | Resolve item effect and need changes |
| Medical use | Health/Medical | Validate treatment and apply state |
| Weapon behavior | Combat/Weapon | Read weapon profile and compatibility |
| Crafting recipe | Crafting | Reference inputs/tools/outputs |
| Site-stock accounting and perishable food freshness | Economy/Storage | Owns site/settlement stock quantities, storage locations, reservations, transfers and the authoritative food-batch freshness/safety state, exposure accumulator and spoilage transitions across all custody locations; it does not duplicate Inventory's carried quantity/custody or non-food condition |
| Trade | Economy | Validate exchange eligibility and value |
| Agriculture | Agriculture | Produce item output through transaction |
| Vehicle fuel/cargo | Vehicle/Logistics | Consume fuel and move cargo by transaction |
| World loot | World/Distribution | Place references to definitions and quantities |
| UI presentation | UI | Localize and display fields only |
| Save/load | Persistence | Serialize runtime state by stable IDs |

### 9.1 Dependency direction

Content definitions may be referenced by systems. Systems must not write balance changes back into the shared catalog at runtime. Runtime changes are stored in the owning system state.

## 10. World distribution and loot metadata

A distribution entry may define:
- eligible district/building tags;
- site role or container type;
- scenario/seed constraints;
- rarity band;
- quantity band;
- depletion/replenishment policy;
- condition range where applicable;
- special access requirements;
- content version.

The final distribution tables must be authored and tested separately.

### 10.1 Distribution rules

- Items should appear where their pre-collapse or post-collapse function is plausible.
- A medical item should not be distributed uniformly across every building.
- Industrial components should be associated with appropriate facilities and containers.
- Food and water must have multiple plausible supply routes across the world.
- High-value resources require scarcity and distribution review.
- Essential resources must not be locked behind one mandatory site without an alternative.
- Loot does not respawn without an explicit cause and approved rule.
- The same stock cannot be represented simultaneously in a world container and settlement aggregate.

### 10.2 Scenario and seed fairness

For every approved start scenario/seed:
- verify access to essential survival resources;
- verify no mandatory objective depends on an impossible drop;
- verify rare treatment resources have a fair and testable distribution policy if required by the scenario;
- verify resource concentration does not create one dominant route;
- record seed, generator version and distribution version.

No specific medicine spawn guarantee or exact quantity is approved here.

## 11. Content authoring workflow

Proposed content lifecycle:
1. Create content brief and gameplay purpose.
2. Assign stable ID and owner.
3. Define schema and tags.
4. Specify weight/stack/condition only where relevant.
5. Define system actions and dependencies.
6. Define distribution constraints if world-placed.
7. Add localization keys and icon reference.
8. Validate schema and uniqueness.
9. Review balance and overlap with existing items.
10. Approve content for a milestone.
11. Add tests and version notes.
12. Include in build manifest.

### 11.1 Duplication review

Before adding a new item, ask:
- Does an existing item already fulfill the same role?
- Is the difference visible and meaningful?
- Does the item justify a new asset, icon, recipe, loot rule and localization entry?
- Does it add a new decision or merely increase catalog size?

Prefer meaningful role differentiation over cosmetic item inflation.

## 12. MVP 0.1 content subset

MVP uses a small authored catalog only as needed for:
- food consumption;
- water consumption;
- a limited set of scavenged resources;
- the basic inventory loop;
- one supported defensive/combat method and its required data;
- door, container and Safehouse interactions.

The exact MVP item list must be maintained as a separate approved milestone content sheet. This framework does not create a large item roster or authorize crafting, vehicles, agriculture, advanced medical treatment or community stock in MVP.

## 13. Localization and presentation

Every player-facing item includes:
- display name key;
- optional description key;
- category label key;
- unit label key where needed;
- context notes for translators;
- icon/visual reference.

Rules:
- IDs remain language-independent.
- Never use translated strings as identifiers.
- Item names must support text expansion and RTL.
- Numeric weight/quantity formatting follows locale.
- Icon alone must not carry critical meaning.
- Similar items need distinguishable names and descriptions.
- Unknown IDs must display a safe fallback and log a content validation issue.

## 14. Persistence and compatibility

- Saves store stable item IDs and runtime state, not duplicated static definitions.
- Runtime stack records must identify the definition version or compatible content manifest.
- Unknown item IDs fail safely; they must not silently map to a different item.
- Stack merge/split behavior must be deterministic.
- Item transfer and consumption are idempotent transactions.
- Content removal requires a declared compatibility policy.
- Migrations must be explicit, version-specific and non-destructive.
- The approved MVP save envelope and payload remain controlled by TECHNICAL_ARCHITECTURE.md.

## 15. Validation and automated checks

Catalog validation should detect:
- duplicate IDs;
- invalid ID format;
- missing required fields;
- invalid category or unknown tags;
- negative or non-finite weight/quantity values;
- inconsistent stack policy;
- invalid condition/durability/perishability combinations;
- missing localization keys;
- missing asset references;
- broken recipe references;
- broken distribution references;
- missing owner;
- unsupported content version;
- retired IDs still referenced by active content.

### 15.1 Integration tests

- item pickup adds the correct definition and quantity once;
- stack merge/split preserves quantity and condition;
- weight calculation is consistent across inventory/storage;
- consumption updates survival and inventory once;
- crafting consumes inputs and commits outputs once;
- trade transfers custody once;
- storage/spoilage uses one authoritative clock;
- save/load restores item state and definition compatibility;
- unknown content fails safely.

## 16. Balance and content review

Review item roles along:
- utility;
- scarcity;
- weight/carry cost;
- durability/condition;
- acquisition risk;
- repairability;
- substitutability;
- crafting relevance;
- trade value;
- district identity;
- player decision impact.

Do not balance by making every item equally useful or equally rare. Some items should be situational, but every item in the shipped catalog must have a clear reason to exist.

## 17. Performance and memory

- Use shared static definitions and compact runtime records.
- Avoid loading all world item definitions as individual scene nodes.
- Keep icons and large preview art lazy-loaded where appropriate.
- Avoid per-frame catalog scans.
- Validate content at import/build time where possible.
- Keep runtime queries indexed by stable tags/IDs.
- Bound inventory and container record counts according to tested gameplay scope.
- Profile large loot/container scenes on the target machine.

## 18. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Duplicate item definitions | Balance and UI confusion | Role review and stable IDs |
| Runtime state stored in shared definitions | Cross-instance corruption | Static/runtime separation |
| Weight differs by subsystem | Inventory exploits | Single weight owner |
| Multiple spoilage clocks | Inconsistent food state | Economy/storage ownership |
| Loot respawns without cause | Scarcity collapse | Persistent depletion policy |
| Essential item locked to one location | Softlock | Seed/scenario fairness tests |
| Catalog grows without gameplay value | Content cost | Utility and duplication review |
| Unknown ID silently remapped | Save corruption | Fail-closed compatibility |
| Localization keys missing | Broken release UI | Automated key coverage |
| Too many unique assets | Memory/performance cost | Reuse and lazy loading |

## 19. Open content tasks

Delegated tasks and current status:
- The detailed full-game item/resource entries now exist in ITEM_RESOURCE_CONTENT_CATALOG.md §6.6 as a bounded 50-definition Proposed roster; do not create a parallel item list here.
- The MVP item subset remains isolated and governed by MVP.md; this framework does not expand it.
- Shared unit conventions, weight/stack rows and relevant condition/perishability policies are specified in the detailed catalog §§6.12 and 8.
- Economy, Survival, Medical, Combat, Agriculture, Vehicle and Crafting crosswalks are documented in their owning contracts; current reviewed item references resolve to the 50 proposed active-roster IDs.
- Economy §7.1.1–7.1.5 owns the 18-archetype building stock/distribution and deterministic seed rules; no second container loot table is permitted.
- Remaining production gates: authoritative runtime tag vocabulary/manifest validation, seed-level fairness simulation, localization/asset reference validation, and save/content-version compatibility tests.

Product Owner review is required for changes to inventory model, survival pressure, essential resource access, monetization or MVP scope.

## 20. MVP protection and change control

- This framework does not expand MVP 0.1.
- Inventory remains weight/capacity-based, not grid/slot-based.
- MVP item count remains deliberately limited.
- Full crafting, agriculture, advanced medicine, vehicles, community economy and regional logistics remain outside MVP as specified in MVP.md.
- No exact prices, weights, quantities, drop rates or final content IDs are approved here.
- Any change affecting approved product behavior requires the appropriate review.

## 21. Definition of completion

This framework is ready for production use when:
- every shipped item has a stable ID and owner;
- static definitions and runtime state are separated;
- stack, weight, condition and perishability rules are consistent;
- each action has an authoritative command contract;
- distribution entries are validated and fair across approved scenarios;
- localization and asset references pass automated checks;
- save compatibility is explicit;
- the MVP catalog is isolated from the full-game proposal catalog.

Document completion is not catalog population, balance approval, implementation or product acceptance.
