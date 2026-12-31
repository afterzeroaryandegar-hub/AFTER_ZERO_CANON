# AFTER ZERO — W4 Product Owner Review Packet

**Status:** Draft for Product Owner review. Nothing in this packet is newly approved or Canon by being listed here.  
**Branch:** `docs/documentation-organization-2026-12-29`  
**Purpose:** Isolate the few product choices that need Product Owner direction from work that only needs validation or implementation.

## W4 content baseline

The current cross-system specification is internally reconciled:

- 50 Proposed full-game item-definition IDs and 50 matching weight/stack definitions; the roster is a bounded design baseline, not approved runtime content.
- 18 Proposed building archetypes and 18 scenario/distribution rows; the roster is a bounded design baseline, not approved placed instances or runtime content.
- Five weapon roles and two ammunition families, with one-to-one compact/long compatibility.
- Three vehicle archetypes.
- Four crop archetypes and two animal groups.
- Nine recipe families.
- Food restoration, freshness/storage, item identity, FDSU/WDSU and deterministic building-stock ownership are cross-referenced.

Primary references: [Item/resource catalog](ITEM_RESOURCE_CONTENT_CATALOG.md), [Economy](ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md), [Combat](COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md), [Vehicle](VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md), [Agriculture](AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md), [Crafting](CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md).

## Decisions requiring Product Owner direction

### 1. Approve or revise the 50-item full-game roster

**Recommendation:** Keep the current 50-ID roster as the bounded baseline. It has no duplicate active IDs or orphaned cross-system references. Do not add more item identities unless a demonstrated gameplay need requires one.

The packaged safe-water item and field-treated water item remain separate because their supply origins/production paths differ; both restore +40 Thirst. They do not introduce separate hydration mechanics.

**Decision needed:** Approve the roster as the proposed baseline, or identify specific item IDs to add/remove/merge. No need to re-review every weight individually at this stage.

### 2. MVP physical melee weapon

The current MVP subset requires:
- `item.food.basic.ration`
- `item.water.safe.drink`
- One searchable container world object (not a carried item ID)

A basic defense/shove/escape action can satisfy the MVP combat requirement without a weapon item.

**Recommendation:** Do not add a physical weapon to the MVP. Keep the MVP minimal. If a physical weapon is required, reuse the existing `item.weapon.melee.improvised`; do not create a new MVP-only ID.

**Decision needed:** No physical weapon (recommended), or include the existing improvised melee item.

### 3. Proposed food and freshness baselines

| Food item | Hunger restoration per standard unit | Status |
|---|---:|---|
| Basic ration | +35 | Approved anchor |
| Preserved food | +30 | Proposed |
| Fresh produce | +25 | Proposed |
| Prepared meal | +40 | Proposed |
| Six-egg carton | +25 | Proposed |
| 1 L milk | +30 | Proposed |

Proposed freshness:
- Fresh produce, raw ingredients, eggs and milk: 72 hours Fresh + 48 hours Use Soon.
- Prepared meals: 24 hours Fresh + 24 hours Use Soon.
- Powered cold storage advances freshness state at half the ordinary rate.
- Basic ration and preserved food are shelf-stable.
- Spoiled/Unsafe food is not consumable as ordinary safe food; no generic food-poisoning subsystem is added.

**Recommendation:** Accept these as prototype baselines only, not final balance. Validate through survival scenarios and playtests before locking.

**Decision needed:** Keep these proposed values/windows as the first balance baseline, or request a specific change. Final numerical tuning remains a validation task.

### 4. Building stock and deterministic loot model

The existing 18-archetype stock matrix is authoritative. Economy resolves each building instance deterministically from world seed, scenario, instance ID and stock category. Container searches draw from one persistent building ledger; reloads do not reroll; stock cannot duplicate; no generic respawn is allowed.

**Recommendation:** Keep the current model and validate it through S01/S02/S03 seed simulations. Do not create a second per-container loot catalogue.

**Decision needed:** Approve the deterministic model as the design baseline, or identify a gameplay case it fails to support. Exact seed outcomes and stock ranges still require simulation/balance validation.

## Not Product Owner decisions at this stage

These are validation/production tasks, not reasons to change the design now:

- Prototype and balance tests for item weights, wear, repair, food values, freshness, vehicle values and stock ranges.
- Seed simulation for deterministic stock and essential-resource fairness.
- Save-version compatibility review.
- Asset/localization key inventory.
- Exact building-instance counts/placement, unique landmark assets and room-graph prototypes.

## Status at packet creation (2026-12-30)

At packet creation, W4 was **not closed**. The content contracts were internally reconciled, but the decisions above and the validation/production gates remained. W5 and W7 remained open. Overall full-game design was not 100%.

No game implementation or runtime validation was authorized by this review packet.

## 5. Director working recommendations for autonomous completion (2026-12-30)

The Product Owner has directed the design director to continue GDD work without item-by-item approval pauses and to prepare a consolidated review. The following are therefore the working recommendations used to finish W4 documentation. They remain **PROPOSED — pending consolidated Product Owner review** and do not authorize MVP expansion or implementation.

### 5.1 Full-game item roster

**Working recommendation:** retain the 50 Proposed item IDs in Item Catalog §6.6 as the bounded full-game design baseline. Keep the one-to-one 50-row weight/stack table. Do not add an item ID for cosmetic, packaging, minor quality or crop-species variants; use instance/batch metadata where appropriate. Add a new ID only when a distinct gameplay function cannot be represented safely by an existing definition.

### 5.2 MVP physical melee weapon

**Working recommendation:** do not require a physical melee weapon in MVP 0.1. The approved MVP combat interaction can remain a basic defensive shove/escape action. If later product review determines that a physical weapon is essential, reuse the existing full-game `item.weapon.melee.improvised` definition; never create an MVP-only duplicate ID. This preserves the narrow approved MVP loop.

### 5.3 Food values and freshness

**Working recommendation:** retain the current proposed food restoration values and batch-freshness durations as initial full-game balance baselines. They remain Proposed and should be tuned only from representative survival/loadout tests. Preserve the approved basic ration and safe-water anchors. Do not introduce individual expiry timers or a generic food-poisoning subsystem.

### 5.4 Building stock and deterministic loot

**Working recommendation:** retain the 18-archetype stock matrix and deterministic building-level ledger as the single full-game stock model. A container exposes stock from its owning building ledger and cannot independently generate or reroll items. Preserve scenario-specific resource-path guarantees and reject invalid world seeds rather than spawning emergency stock, teleporting supplies or silently reopening inaccessible sites.

### 5.5 Validation versus design completion

The following remain evidence/production gates and must not be misreported as completed design or runtime proof:
- seed-level simulation of S01/S02/S03 resource-path guarantees;
- survival, loadout, condition, vehicle and food-balance playtests;
- asset/localization key production;
- save/content-version compatibility validation;
- authored building-instance placement and room-graph prototypes.

These gates have owners in the relevant specialist documents and are not reasons to invent more item/building archetypes or expand MVP 0.1. Any discovered contradiction that changes a product-level rule must be recorded as Proposed for the consolidated review.

**Working status at packet creation (2026-12-30):** W4 content recommendations were selected for documentation integration; they were not approved Canon. Specification-level closure remained conditional on the cross-document content contract and W7 integration audit. Runtime/balance evidence remained a separate production gate.


## 6. W4 content deliverable ownership and acceptance map

| Content deliverable | Authoritative owner | Specification acceptance condition | Current document status | Later evidence / production gate |
|---|---|---|---|---|
| Item/resource roster and shared units | ITEM_RESOURCE_CONTENT_CATALOG.md; Economy owns stock and conversion | 50 unique Proposed roster IDs; one matching weight/stack row per ID; cross-domain references resolve | Static ID and weight/stack checks pass | Balance, inventory/loadout and save compatibility tests |
| Building archetypes and interiors | WORLD_DISTRICT_BIBLE.md; BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md | Finite 18-archetype roster; room/portal/fixture grammar and level briefs do not add archetypes | Crosswalk specified | Authored placement, room-graph and navigation prototypes |
| Weapons and ammunition | COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md; Item Catalog owns item identities | Five weapon roles; two ammunition families; compatible firearm/ammo pairing explicit | Roster and identity crosswalk specified | Representative loadouts, condition and combat balance tests |
| Vehicles | VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md; Item Catalog owns shared parts/fuel IDs | Three vehicle archetypes; capacity, fuel, condition, repair, cargo and passenger contracts specified | Proposed quantitative baseline specified | Driving, fuel, cargo, damage and target-hardware tests |
| Crops and animal groups | AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md | Four crop archetypes and two animal groups; inputs, outputs, cycles and storage limits defined | Proposed baseline specified; water/feed quantities still require balance data | Seasonal production and water/feed balance simulation |
| Crafting and repair recipes | CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md | Nine bounded recipe families; exact item IDs, inputs, outputs, time, station and interruption rules | Static crosswalk passes | Transaction, interruption, substitution and balance tests |
| Building stock and scenario fairness | ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md | One deterministic building ledger; 18 stock rows; S01/S02/S03 essential-resource path rules explicit | Design contract specified | Seed-level simulation; reject invalid seeds without spawning stock |
| Art/localization and exact placements | ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md; UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md; level-design briefs | Content IDs and owner handoff are defined; no unowned product-level content identity | Production mapping remains open | Asset/localization key inventory and authored placement delivery |

**Acceptance interpretation:** a row is specification-complete when its owning document defines the bounded content identity and gameplay contract and cross-references resolve. Runtime simulation, playtests, final asset creation, localization production and save-compatibility evidence are separate production gates; they must not be claimed as completed by this document review.

**W4 closeout candidate:** the content roster and major system contracts are specified and statically cross-referenced. The remaining evidence gates are not blockers to documentation-level completion, but any contradiction found during W7 integration must be corrected before final full-design closure. Proposed content remains pending consolidated Product Owner review.


## 7. Current status reconciliation (2026-12-31)

`W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` §89 and §129 now record W4.2 full-game content-definition coverage as **CLOSED — 3/3** and the current W4 workstream score as **15/15**. This is documentation-level design coverage only. It does not mean the Product Owner has approved the 50-item roster, proposed numeric baselines, vehicles, crops, animals, recipes or other recommendations in this packet; those remain Proposed pending consolidated review. Seed simulation, balance/playtests, assets/localization, placed geometry, runtime validation and implementation remain separate gates. This packet remains a review/recommendation surface, not an approval record, and it does not authorize implementation or MVP expansion.