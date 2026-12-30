# AFTER ZERO — W4 Product Owner Review Packet

**Status:** Draft for Product Owner review. Nothing in this packet is newly approved or Canon by being listed here.  
**Branch:** `docs/documentation-organization-2026-12-29`  
**Purpose:** Isolate the few product choices that need Product Owner direction from work that only needs validation or implementation.

## W4 content baseline

The current cross-system specification is internally reconciled:

- 50 active item IDs and 50 matching weight/stack definitions.
- 18 building archetypes and 18 scenario/distribution rows.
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

## Current status

W4 is **not closed**. The content contracts are internally reconciled, but the decisions above and the validation/production gates remain. W5 and W7 remain open. Overall full-game design is not 100%.

No game implementation or runtime validation is authorized by this review packet.