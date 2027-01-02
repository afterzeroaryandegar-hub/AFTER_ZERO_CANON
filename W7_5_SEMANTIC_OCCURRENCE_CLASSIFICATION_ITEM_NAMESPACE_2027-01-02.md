# W7.5 — Semantic Stable-ID Occurrence Classification: Item Definition Namespace

- Date: 2027-01-02
- Immutable baseline HEAD: `adb2ecead787e0753ad59d26e9839fdbeec971f9`
- Owner: `ITEM_RESOURCE_CONTENT_CATALOG.md`
- Crosswalk contract: `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md`
- Export checked: `item_catalog_full_game_v1.proposed.json`
- Status: **PARTIAL — item namespace tranche; W7.5 remains OPEN.**

## 1. Authoritative identity boundary

The item namespace is the reusable definition family `item.<category>.<name>`, as declared by Content Identity §3. Item IDs identify definitions, not physical item instances, stack IDs, batches, custody records, site stock, service capacity, equipment profiles, world objects, or schema/catalog versions.

The catalog's §3.1 category prefixes are namespace patterns, not individual definitions. A prefix such as `item.food.*` is not itself an item ID. The owner catalog controls exact active definitions and legacy dispositions; its 50-entry roster is a bounded Proposed full-game content target, not 50 mandatory loot drops or an MVP requirement.

## 2. Owner roster and export reconciliation

The immutable Proposed JSON export was parsed structurally:
- `record_count`: 50
- actual `records` length: 50
- unique `item_id` values: 50
- duplicate `item_id` values: 0
- export status: `PROPOSED`
- JSON blob SHA: `2f417745cd5e9245b69e1748d633863f26e346ba`

This confirms internal uniqueness/count consistency of this export snapshot only. It does not prove every prose reference resolves, approve the roster, or validate runtime/save behavior.

Owner evidence:
- `ITEM_RESOURCE_CONTENT_CATALOG.md` §§3.1–3.2 defines namespace and version fields.
- §6.6 lines 393–477 contains the current functional roster, including food/water, medical, materials, tools, weapons/ammunition, gear, utilities/documents, agriculture and animal products.
- §6.9 lines 514–543 maps legacy candidates to retained, merged, mapped, or retired dispositions.
- §6.10 distinguishes physical carried items from stock, services, knowledge and world objects.
- §19 lists remaining owner/product-review and production tasks; the presence of definitions is not implementation evidence.

## 3. Semantic role classification

| Occurrence shape | Role | Required interpretation |
|---|---|---|
| Exact `item.*` value in current roster table (§6.6) | Owner definition | One of the 50 reusable Proposed item definitions. |
| JSON `records[n].item_id` | Exported owner definition | Must resolve to the matching catalog definition; export remains Proposed. |
| Exact `item.*` in Economy/Crafting/Survival/Vehicle/etc. | Consumer reference | Must resolve to owner ID; does not create another definition. |
| `item.<category>.*` in §3.1 | Namespace pattern | Category grammar only; not a roster entry. |
| `loc.item.*.name` / `loc.item.*.description` | Localization-key property | UI key, not an item definition. Localization assignment remains a production task. |
| `asset.icon.item.*.v1` / `asset.world.item.*.v1` | Asset-reference property | Separate asset namespace/revision, not an item ID. Current export marks assets `UNASSIGNED_NOT_SHIP`. |
| `tag.*` and `recipe_tags` / `trade_tags` / `loot_tags` / `storage_tags` | Functional metadata | Tag vocabulary is not an item identity and does not authorize implicit matching/substitution. |
| `definition_version`, `catalog_revision`, `schema_id` | Version/schema metadata | Distinct version axes; none is a new item definition or world instance. |
| Candidate listed in §6.9 as merged/mapped/retired | Alias / retired historical candidate | Must not be instantiated as an additional active item. Resolve to the explicit retained target or remain retired. |
| Generic stock, service, access fact, container, vehicle, crop plot or animal group | Non-item domain entity | Must remain with its owning Economy/Service/World/Vehicle/Agriculture domain unless a physical carried item is explicitly defined. |

## 4. Explicit legacy dispositions

The owner catalog's §6.9 is authoritative for candidate migration. The following are not additional active item IDs:
- `item.food.packaged.meal` → `item.food.basic.ration` or `item.food.prepared.meal`, according to actual use.
- `item.food.fresh.ingredient` → `item.food.fresh.produce` or `item.food.raw.ingredient`, according to preparation state.
- `item.material.fabric` and `item.material.leather` → `item.material.textile` as subtype metadata unless a real behavior difference requires separate approval.
- `item.tool.hand.tool.set` → `item.tool.hand.general`; `item.tool.lock.access` is retired.
- `item.gear.weather.layer` → `item.gear.clothing.weather`; `item.gear.protective.head` → `item.gear.head.protective`.
- `item.utility.light.source` → `item.utility.light.portable`; `item.utility.key` → `item.utility.key.access`.
- `item.document.field.note` → `item.document.field.record`; `item.agriculture.seed.generic` → `item.agriculture.seed.batch`.
- `item.food.harvest.produce` → `item.food.fresh.produce`; `item.animal.feed.generic` → `item.animal.feed`.
- `item.animal.product.raw` is retired as a generic output; current poultry/goat outputs use egg/milk definitions.
- `item.weapon.mvp.basic` is retired; no separate MVP-only weapon ID is introduced.
- `item.material.common.salvage` is a loot/container/economy abstraction, not an item definition.
- `item.utility.container` is a searchable world-object definition, not a carried item.

Retained legacy spellings in historical tables remain traceability evidence, not active roster definitions.

## 5. Cross-document consumer evidence

- `ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md` lines 316–325 consumes food, animal-product and water IDs for FDSU/WDSU conversion; line 347 uses the approved starting-home ration/water composition.
- `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` lines 186–190 consumes exact hand-tool IDs for recipe capability; lines 277–287 consume item IDs for batch/weight units. Its module repair tables use distinct `construction.module.*` and `fault.module.*` namespaces, not item IDs.
- `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §3 declares the item namespace and explicitly separates item definitions from owner-scoped records, profiles and world instances.
- The export's `item_id` field is the identity field. Nested localization, asset, tag, profile and version fields are metadata or references, not additional item definitions.

## 6. Unresolved audit work and limits

1. This report does not provide a complete per-line transcript of every `item.*` occurrence across every current repository file. It records the owner roster, exact owner sections and representative principal consumer evidence.
2. Every remaining consumer occurrence still needs a repository-wide exact file/line or JSON-path resolution against the 50-entry owner roster, including historical Progress/Recovery and W7 review records.
3. The same semantic process remains required for other dotted namespaces: buildings, building graphs, landmarks, POIs, rooms, level briefs, construction projects/modules/repair profiles, stations, faults, art/audio assets, localization keys and functional tags.
4. The item catalog remains Proposed. Product Owner review, localization/asset assignment, balance validation and any implementation evidence remain separate.
5. No Canon decision, MVP expansion, save-schema migration, code change, or game/runtime test is authorized or claimed by this report.

**Disposition:** bounded item namespace evidence added; package-wide semantic closure is not achieved. Coverage remains **99/100** and W7.5 remains **OPEN**.
