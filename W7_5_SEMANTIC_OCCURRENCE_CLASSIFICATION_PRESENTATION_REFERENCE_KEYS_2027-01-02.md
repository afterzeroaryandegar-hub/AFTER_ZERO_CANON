# W7.5 — Semantic Reference Classification: Item/Recipe Presentation Asset Slots and Localization Keys

- Date: 2027-01-02
- Immutable baseline HEAD: `6e427d6e819475a3ee7b3ba3487f34eb4a10213e`
- Scope: exact identity role and owner mapping for `asset.icon.*`, `asset.world.*`, `loc.<item_id>.*` and `loc.recipe.<recipe_id>.*` references in the two Proposed machine-readable exports.
- Status: **PARTIAL — owner conventions and export counts reconciled; production crosswalk and final W7.5 gates remain open.**
- This report does not create a new global gameplay/content definition namespace or claim that production assets/translations exist.

## 1. Finding

The current `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §3.2 registers `art.*` as the Art/Animation production asset family and audio asset families, but does not list the item/recipe presentation slot keys `asset.*` or localization-key conventions `loc.*`. These keys are nevertheless explicitly assigned by their owner documents and serialized in the Proposed JSON exports.

The owner documents define them as **owner-scoped presentation references**, not as new gameplay definitions:
- Item Catalog §6.13 and §6.14 define deterministic item localization keys and planned icon/world-visual reference keys.
- Item Catalog §15 states that icons/meshes are not item identity and can be replaced without changing the item ID if gameplay meaning/save compatibility remain unchanged.
- Crafting §4.2.2 defines deterministic recipe localization keys and a proposed recipe icon reference key.
- UX/UI §12 governs localization coverage, text presentation and RTL/bidi QA; it does not establish a complete global localization-key registry.

The correct disposition is to record these existing owner-specific conventions in the identity authority index while explicitly keeping them separate from global gameplay definition IDs and from the `art.*` production manifest.

## 2. Exact Proposed export reconciliation

Source snapshot: the two JSON exports at immutable baseline `6e427d6e819475a3ee7b3ba3487f34eb4a10213e`.

| Export | Reference field | Declared convention | Actual records / unique keys | Status |
|---|---|---|---:|---|
| `item_catalog_full_game_v1.proposed.json` | `asset_refs.icon_asset_id` | `asset.icon.<item_id>.v1` | 50 / 50 | UNASSIGNED_NOT_SHIP |
| Same | `asset_refs.world_visual_asset_id` | `asset.world.<item_id>.v1` | 50 / 50 | UNASSIGNED_NOT_SHIP |
| Same | `display_name_key`, `description_key` | `loc.<item_id>.name`, `loc.<item_id>.description` | 100 / 100 | Translated text UNASSIGNED |
| `recipe_catalog_full_game_v1.proposed.json` | `icon_asset_id` | `asset.icon.recipe.<recipe_id>.v1` | 9 / 9 | UNASSIGNED_NOT_SHIP |
| Same | `localization_keys.name/description` | `loc.recipe.<recipe_id>.name/description` | 18 / 18 | Translated text unassigned |

Aggregate:
- 109 planned asset-slot references, all 109 unique (100 item slots + 9 recipe icon slots).
- 118 deterministic localization keys, all 118 unique (100 item keys + 18 recipe keys).
- All 50 item rows remain PROPOSED; item asset reference status is explicitly UNASSIGNED_NOT_SHIP.
- All nine recipe rows remain PROPOSED; each recipe icon status is UNASSIGNED_NOT_SHIP.
- No actual icon, mesh, translated string, import file, production revision or rights/provenance record is claimed delivered.

The values are deterministic planned slot keys. They are not evidence of actual files or approval to ship them.

## 3. Distinction from the `art.*` production manifest

Art/Visual §16.2 defines 20 unique `art.*` production asset IDs (11 animation, 4 VFX, 4 area-kit and 1 interactable-prop). These identify reusable production assets and remain UNASSIGNED_NOT_SHIP pending source/creator, rights/provenance, production file, import profile, measurement, review and approval.

The current Item/Recipe exports do not point directly to any of those 20 `art.*` IDs. No explicit mapping is supplied between:
- item/recipe planned presentation slot key (`asset.icon.*` or `asset.world.*`); and
- eventual production asset identity/revision (`art.*` or another owner-approved asset record).

Do not assume that the two families are interchangeable. Do not rename the current keys, synthesize a mapping, or add asset manifest entries without an owner-approved crosswalk. The missing mapping is a **production-reference crosswalk gap**, not proof that a gameplay item definition is invalid.

## 4. Identity-contract clarification recorded as Proposed

The identity authority index now records:
- `asset.icon.<item_id>.v1`, `asset.world.<item_id>.v1`, and `asset.icon.recipe.<recipe_id>.v1` as owner-scoped planned presentation-slot references, owned by Item Catalog and Crafting respectively. They are not a global gameplay definition namespace, not a production file and not interchangeable with `art.*`.
- `loc.<item_id>.name/description/unit` and `loc.recipe.<recipe_id>.name/description` as deterministic owner-scoped localization keys. They are presentation lookup keys, not content identity; translated strings remain separate deliverables. Uppercase legacy `LOC_*` examples remain retired and are not revived by lowercase `loc.*` conventions.

This is a documentation crosswalk clarification of conventions already present in the owner sources, not a new gameplay namespace approval, migration or production assignment.

## 5. Static-checker coverage gap

Inspection of `validate_gdd_content_crosswalks.py`:
- Lines 134–136 check the 20-entry `art.*` manifest count.
- Lines 440–468 check the item JSON's 50 item IDs, status and that each `asset_refs.status` remains UNASSIGNED_NOT_SHIP, but do not validate the 100 planned asset-key strings or map them to `art.*`.
- Lines 500–532 check recipe IDs, tags and item references; no recipe icon-key or localization-key crosswalk check appears in this portion of the recipe export validation.

This is source inspection only. The checker was not executed in this tranche. A future read-only validator enhancement may check deterministic slot-key shape, uniqueness, owner/record correspondence and explicit production crosswalk status without requiring actual production assets to exist. Do not make asset existence a GDD design gate when the documented status is deliberately UNASSIGNED_NOT_SHIP.

## 6. Exact source set and evidence boundary

- `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §3.2 — existing owner family authority index; no `asset.*` or `loc.*` row existed at the baseline.
- `ITEM_RESOURCE_CONTENT_CATALOG.md` §§6.13–6.14 — deterministic item keys and planned asset-slot keys; lines 745–746 and 849–850 in the baseline.
- `ITEM_RESOURCE_CONTENT_CATALOG.md` §15 — presentation references are not item identity; actual translated strings and files remain separate.
- `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` §4.2.2 — recipe localization and icon key conventions; lines 169–170 in the baseline.
- `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` §§12.1–12.4 — localization and Persian RTL/bidi requirements.
- `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` §16.2 — 20 production `art.*` asset identities and their production gate.
- `item_catalog_full_game_v1.proposed.json` — 50 item rows; 100 unique planned asset-slot keys and 100 unique localization keys.
- `recipe_catalog_full_game_v1.proposed.json` — nine recipe rows; nine unique icon slot keys and 18 unique localization keys.
- `validate_gdd_content_crosswalks.py` lines 134–136, 440–468, 500–532 — static checker coverage inspected, not executed.

## 7. W7.5 disposition

**Owner conventions and Proposed export counts reconciled.** The identity index and roster register now classify the keys without treating them as global gameplay IDs. The production mapping from planned `asset.*` slots to actual production asset records remains unresolved, and translated strings/files remain unassigned by design.

**W7.5 remains OPEN; retain 99/100 design coverage.** Complete current-tree per-occurrence semantic classification, exhaustive numbered-section/link endpoint reconciliation, read-only validator execution evidence and separate independent review are still required. No Canon, MVP, gameplay definition, save schema, migration, actual asset status or implementation scope changed.
