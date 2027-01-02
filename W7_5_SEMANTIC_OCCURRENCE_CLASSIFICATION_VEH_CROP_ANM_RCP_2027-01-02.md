# W7.5 — Semantic Stable-ID Occurrence Classification: VEH / CROP / ANM / RCP

- Date: 2027-01-02
- Immutable baseline HEAD: `a26a861da616e951d52d2f53fce26def298d1cbb`
- Scope: selected `VEH_*`, `CROP_*`, `ANM_*`, and `RCP_*` token occurrences in 12 current owner/consumer/audit documents.
- Status: **PARTIAL — four namespace families classified within this bounded document set; W7.5 remains OPEN.**

## 1. Canonical owners and identity semantics

| Family | Owner | Current definitions and meaning | Identity boundary |
|---|---|---|---|
| `VEH_*` | Vehicle/Transportation specialist design | `VEH_PASS_01`, `VEH_UTIL_01`, `VEH_CARGO_01`: three Proposed vehicle archetypes | Archetype definition is not a physical vehicle/world-instance identity. Each spawned physical vehicle needs its own world-scoped identity. |
| `CROP_*` | Agriculture/Food Production/Husbandry design | `CROP_POTATO`, `CROP_BEAN`, `CROP_CABBAGE`, `CROP_TOMATO`: four Proposed crop definitions | Crop identity is definition/batch metadata; harvest quantities use existing item IDs, not new crop-specific item IDs. |
| `ANM_*` | Agriculture/Food Production/Husbandry design | `ANM_POULTRY`, `ANM_GOAT`: two Proposed optional animal-group definitions | Group-level state, not individual animal simulation; baseline outputs are eggs and milk only, with no slaughter/meat output. |
| `RCP_*` | Crafting/Construction/Equipment Progression design | Nine Proposed recipe definitions listed below | Recipe definition is distinct from work-order/runtime identity, station, output item, module instance, or target item. |

The nine recipe definitions are `RCP_FOOD_MEAL_01`, `RCP_WATER_TREAT_01`, `RCP_FOOD_PRESERVE_01`, `RCP_TOOL_REPAIR_01`, `RCP_WORKSHOP_REPAIR_01`, `RCP_WEAPON_MAINT_01`, `RCP_GEAR_REPAIR_01`, `RCP_SHELTER_BUILD_01`, and `RCP_COMPOST_PLOT_01`. Their definition version is Proposed v1. The Content Identity Contract distinguishes these owner-scoped families from other stable-ID namespaces.

## 2. Occurrence/use-site classification by file

All selected family-token-bearing lines found in the 12 inspected documents are enumerated below. A line may contain several IDs; each is classified under the role described for that line. Line numbers refer to the immutable baseline HEAD above.

| File | Exact lines | Semantic role |
|---|---:|---|
| `VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md` | 98–100 | Vehicle owner definitions and baseline archetype attributes. |
| same | 155–157 | Owner-side mobility/access profile values for the three archetypes. |
| same | 172, 174 | Required definition-field matrix and stable identity/revision declaration. |
| same | 209, 231, 252 | Owner-side per-archetype comparison, event, and operational matrices; consumer/use-site semantics remain attached to archetype definitions. |
| same | 281–283 | Owner-side world placement/use context; these do not define physical instance IDs. |
| `AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md` | 241–244 | Four crop owner definitions and harvest/output metadata. |
| same | 258–261 | Crop planting windows, cycle durations and yield ranges; Proposed values, not separate identities. |
| same | 282, 284 | Required definition-field matrix and stable identity/revision declarations for the four crops. |
| same | 311 | Owner-side closure statement for common crop stress/labor/perishability fields; no new crop-specific simulation. |
| same | 336 | Crop-preservation consumer reference to existing `RCP_FOOD_PRESERVE_01`; no additional recipe. |
| same | 343–346 | Crop irrigation/perishability/plot-state matrix; four crop definitions share the common process model. |
| same | 451–452 | Two animal-group owner definitions: poultry and goats. |
| same | 496, 498, 529 | Required definition-field matrix, stable identity/revision declarations and animal-group profile matrix. |
| same | 612–613 | Group size, feed and output quantities; group-state semantics, not individual simulation. |
| same | 625–626 | Daily water demand for the two animal groups. |
| `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` | 129–137 | Nine recipe owner definitions in the primary recipe matrix: inputs, outputs, duration and station/capability constraints. |
| same | 145–153 | Recipe owner definitions repeated in the operational contract matrix; reserve/commit and output semantics. |
| same | 183–191 | Recipe family, tool/capability and worker requirements; these are schema/use constraints, not additional recipes. |
| same | 195–200 | Owner-side recipe behavior/validation constraints and exact side-effect boundaries. |
| same | 209 | Owner-side rule on allowed substitutions and recipe input handling. |
| same | 241–249 | Recipe tag and system-ownership crosswalk. |
| same | 298 | Vehicle-repair boundary: repair is Vehicle-owned and distinct from generic crafting recipes. |
| same | 303–305 | Consumer rules linking supported tool, weapon and protective-gear targets to their recipe definitions. |
| same | 448–456 | Recipe-to-station/work-context crosswalk. |
| same | 632 | Construction-module consumer reference to food-processing recipe capability. |
| same | 705, 726, 729–730 | Building/service capability crosswalk to treatment, processing and agriculture recipe/plot actions. |
| same | 757 | Water-treatment module's declared support for `RCP_WATER_TREAT_01`; recipe throughput is not the module's identity. |
| same | 812 | Explicit separation of module repair from generic recipe definitions; vehicle repair remains Vehicle-owned. |
| `ITEM_RESOURCE_CONTENT_CATALOG.md` | 455–456, 464–465 | Item-definition consumer references to gear/device repair recipes; recipe IDs do not become item IDs. |
| same | 585–588 | Crop/animal output crosswalk: crop metadata maps to existing produce items; poultry yields eggs and goats milk only. |
| same | 592–600 | Item/process consumer crosswalk for meal, water, preservation, repair, shelter construction and compost recipes. |
| same | 794–795, 921–922, 925, 930 | Item profile/tag compatibility references to repair and compost recipe families. |
| same | 1024–1025 | Item behavior constraints referencing compatible workshop and protective-gear repair recipes. |
| `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` | 59, 61 | Global owner/identity contract crosswalk: vehicle archetypes, recipe definitions, crop and animal definitions remain owner-scoped. |
| `STABLE_ID_OCCURRENCE_AND_USE_SITE_LEDGER.md` | 26 | Existing representative RCP-family inventory entry; this ledger mention is an index, not an owner definition. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 606–607, 613, 685 | Integration-review owner/consumer reconciliation for recipe definitions and vehicle archetype versus physical-instance identity. |
| same | 745, 836, 889 | Historical integration findings distinguishing recipe output, installation/module definitions and processing capabilities. |
| same | 1712, 1959 | Checker/crosswalk and prior recipe quantity reconciliation evidence; audit history, not new definitions. |
| same | 2803, 2807, 3003 | Cross-system roster/count and owner-family reconciliation for crop, animal, vehicle and recipe IDs. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | 548, 662, 846, 907–908 | Historical system-boundary and recipe reconciliation notes. |
| same | 1730–1732, 1937–1939 | Historical vehicle archetype profiles and comparison values. |
| same | 1827–1835 | Historical recipe roster and behavior summary. |
| same | 1996–1998, 2824, 2834 | Historical recipe consumer references in repair/combat reconciliation. |
| same | 5099, 5409, 5860 | Historical exact recipe roster, output-target correction and water-treatment quantity reconciliation. |
| same | 7149 | Historical cross-domain audit summary of crop/animal definitions and recipe/item ownership. |

## 3. Inspected files with no selected family-token occurrence

The following inspected files contained no selected `VEH_*`, `CROP_*`, `ANM_*`, or `RCP_*` token under the scan grammar: `FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md`, `MAIN_QUEST_CATALOG.md`, `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md`, and `GDD.md`. This is a negative finding for those exact files and patterns only; it does not prove that no related conceptual reference exists elsewhere.

## 4. Semantic boundary findings

- Vehicle archetype IDs are not persistent physical vehicle IDs. Runtime/world instance identity remains a separate concern.
- Crop definitions and animal-group definitions are not item IDs. Harvest/product outputs reuse the item catalog's existing item identities.
- Poultry baseline output is eggs only; goat baseline output is milk only. The current group-level model does not imply individual animal simulation or meat production.
- Recipe IDs identify reusable process definitions. Work orders, stations, target items, output items and construction-module instances retain their own identity/ownership.
- `RCP_WORKSHOP_REPAIR_01` clears one diagnosed compatible fault; it is not a general durability or battery recharge mechanism.
- `RCP_SHELTER_BUILD_01` creates the specified construction-module instance, not a carried item or new building archetype.
- All values and IDs retain their Proposed status where specified by owner documents; this pass does not silently promote them to Canon.

## 5. Coverage boundary and next work

This tranche classifies the four selected families only within the 12 named documents. It is not a complete semantic transcript of all 66 Markdown and four Proposed JSON files, does not prove all identifier grammars have been discovered, and does not close exhaustive numbered-section endpoint reconciliation or independent review. Historical Progress/Recovery and W7 occurrences are explicitly treated as audit/history uses.

Next tranche: inspect remaining owner-scoped narrative families (`MQ`, `SQ`, `DE`, `MN`, `END`, dialogue and sample IDs) against their owner documents and consumer links. W7.5 remains OPEN; retain 99/100 coverage.
