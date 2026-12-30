# AFTER ZERO — Content Identity & Stable Reference Contract

- Version: 1.0
- Status: **WORKING DESIGN CONTRACT — PROPOSED; NOT CANON**
- Authority: `GDD.md`, `MVP.md`, `DECISIONS.md`, `TECHNICAL_ARCHITECTURE.md`
- Related documents: `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md`, `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md`, `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md`, `CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md`, `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md`
- Purpose: reconcile definition IDs, placed-instance IDs, and definition-local keys before persistent content is implemented.
- Scope: future full-game content identity plus the narrow stable IDs required by MVP interactables. This document does not approve catalog entries, add MVP features, change the approved save schema, or authorize migrations.

## 1. Core identity rules

1. A **definition ID** identifies reusable authored content.
2. An **instance ID** identifies one placed occurrence in one world.
3. A **local key** identifies a child element only inside its owning definition and version.
4. A **runtime node name/path** is never a persistent identity.
5. Display names, translations, coordinates, array positions, scene-tree order, and generated instance IDs are never substitutes for authored stable identity.
6. Definitions and local keys are immutable after they are referenced by persistent content. A semantic change requires a new definition ID or an explicit compatible definition revision.
7. IDs are identifiers, not descriptions. They must not encode localization, rarity, balance values, real-world geography, or transient state.
8. The same physical object or item must not receive multiple persistent identities merely because multiple systems reference it.

All namespaces and examples in this document remain Proposed until approved through project governance.

## 2. Token grammar

Use lowercase ASCII tokens separated by periods for globally scoped IDs.

- Each token begins with a lowercase letter or digit.
- Remaining token characters may be lowercase letters, digits, underscores, or hyphens.
- Empty tokens, whitespace, uppercase characters, localized characters, and path separators are invalid.
- The full ID must begin with its declared namespace prefix.
- IDs are case-sensitive; do not normalize malformed IDs silently.

Suggested validation pattern for a complete ID is:

`^[a-z0-9][a-z0-9_-]*(\.[a-z0-9][a-z0-9_-]*)+$`

A local key uses the same token grammar but is validated only within its declared owner scope.

## 3. Global definition namespaces

| Content type | Definition namespace | Example shape | Notes |
|---|---|---|---|
| Building | `building.def.<family>.<archetype>` | `building.def.residential.small.home` | Reusable building archetype |
| Landmark | `landmark.def.<archetype>` | `landmark.def.water_tower` | Reusable landmark definition |
| POI | `poi.def.<type>.<archetype>` | `poi.def.resource.medical_cache` | Reusable point-of-interest definition |
| Item | `item.<category>.<name>` | `item.food.preserved` | Reusable item definition |
| Room archetype | `room.<function>[.<variant>]` | `room.storage.small` or `room.living` | Reusable semantic room type; the variant token is optional where the function token is already unambiguous |
| Level brief | `level_brief.<family>.<purpose>` | `level_brief.res.starter.home` | Production brief, not runtime instance |

The existing item catalog contains candidate item IDs; their presence does not approve them for a shipped build or save.

## 4. World-scoped instance identity

A placed instance must resolve independently of runtime scene composition.

| Instance type | Proposed ID shape | Stable source |
|---|---|---|
| Building | `building.inst.<world_id>.<placement_key>` | Authored placement record or deterministic world-generation placement key |
| Landmark | `landmark.inst.<world_id>.<placement_key>` | Authored placement record |
| POI | `poi.inst.<world_id>.<placement_key>` | Authored placement record |

The `world_id` and `placement_key` must each be valid tokens. A placement key is assigned by the authored placement/content record; it must not be derived from a mutable scene-tree index, node path, display name, or raw transform alone.

For a fixed world identity and supported world-generation/content revision, the same logical placement must resolve to the same instance ID. If a new world-generation revision materially changes placement identity, compatibility must be handled explicitly; the loader must not silently bind old saved state to a different building.

## 5. Building child identity: floor, room, portal and fixture

Floors, rooms, portals, and fixture anchors are definition-local children. They do not need globally unique IDs independent of their building.

Each child has:
- `local_key`: unique within the owning building definition and definition version;
- `kind`: one of `floor`, `room`, `portal`, or `fixture`;
- optional `archetype_id`: a reusable global definition reference where applicable;
- authored semantic role and compatibility metadata.

A persistent child reference is the tuple:

`(building_instance_id, building_definition_id, definition_version, child_kind, local_key)`

Do not flatten this tuple into a new global string unless a future storage/API contract requires it. If flattened later, use an unambiguous escaped or length-prefixed encoding, not ad-hoc string concatenation.

### 5.1 Floors

- Each floor has a stable `floor_key` unique within its building definition/version.
- Floor order/elevation may change without changing identity only if the floor retains the same semantic and compatibility role.
- A materially different floor layout requires a new definition revision and explicit compatibility review.

### 5.2 Rooms

- A room's `room_archetype_id` describes its reusable function; its `room_key` identifies that particular room in the building definition.
- Two rooms may share the same archetype but must have different local keys within the same building definition/version.
- Room keys must not be generated from display labels or array order.

### 5.3 Portals and doors

- A portal is the authoritative identity for a traversable connection between two spaces or between a space and the exterior.
- A door, where present, is a stateful component of that portal; do not create a second independent persistent door identity for the same physical opening.
- A portal local key is unique within its owning building definition/version.
- Portal endpoints must resolve to valid room/floor keys or an explicit exterior endpoint.
- Door open/closed/locked/damaged state is stored against the portal reference and is owned by the designated world/building state owner.
- Window visual or damage state does not create a zombie traversal route. The approved rule that zombies never enter buildings through windows remains controlling.

### 5.4 Fixture anchors and containers

- A fixture anchor has a stable local key within the building definition/version.
- A searchable container instance is identified by the owning building instance plus its fixture/container local key.
- Container inventory contents remain owned by Inventory; the building/fixture system owns only the authored anchor and its world interaction state.
- A container's contents must not be duplicated in both building state and inventory state.

## 6. Definition versioning and compatibility

- `definition_version` is a positive integer scoped to one definition ID.
- A definition version is immutable after publication to a supported save.
- Content-definition version, content-catalog version, save-schema version, world-generation version, and game-build identifier are separate compatibility dimensions.
- A display-text correction may not require a gameplay definition version change; a change to child identity, room/portal connectivity, interaction meaning, or persistent fields does.
- Existing local keys may be retained across versions only when they preserve the same semantic identity and compatibility contract.
- A removed or repurposed local key must be explicitly retired; it must never be reassigned to a different room, portal, or fixture.
- No migration is implied. Any migration requires an actual compatibility need, an explicit deterministic mapping, recovery behavior, and separate approval/testing under the persistence authority.

## 7. Reference integrity rules

A catalog validator must check:

1. Every global definition ID conforms to its namespace and token grammar.
2. Global definition IDs are unique within the catalog.
3. Every referenced definition ID resolves exactly once.
4. Every building definition/version has unique local keys per child kind.
5. Every portal endpoint resolves to an existing room/floor or an explicit exterior endpoint.
6. Every fixture/container anchor belongs to exactly one building definition/version.
7. Every placed instance references an existing definition and supported version.
8. Every placement key is unique within its world.
9. No runtime node path, scene-tree index, translated display name, or coordinate-only key is used as persistent identity.
10. Removed/retired IDs are not reused.
11. Item IDs and building IDs are not conflated with mutable runtime instance IDs.
12. Persistent references include enough owner/version context to resolve deterministically.

A validator reports all violations with file, row/entry, offending ID/reference, and rule identifier. It must not auto-correct IDs or rewrite content.

## 8. MVP 0.1 boundary

MVP uses only the stable identity needed for its approved authored interactables:
- authored searchable containers;
- doors/portals whose state is saved;
- the Safehouse state that is explicitly persisted.

The exact MVP save fields and restore order remain controlled by `TECHNICAL_ARCHITECTURE.md`. This contract does not add building catalogs, landmarks, POIs, room graphs, full building persistence, content-pack migration, or any full-game domain to MVP.

## 9. Ownership and implementation handoff

- Building Content authors definition IDs, versions, and local child keys.
- World Placement authors world-scoped instance IDs and placement keys.
- The building/world state owner persists portal and fixture interaction state.
- Inventory owns physical item/stack quantity and custody, plus condition/durability for non-food items. For perishable food, Economy/Storage owns the single batch freshness state and elapsed-exposure accumulator regardless of custody; Inventory references that batch record and must not duplicate or advance freshness. This exception does not transfer physical quantity/custody ownership away from Inventory.
- SaveCoordinator validates and serializes references but does not own gameplay state.
- A validator checks identity and references before content is eligible for persistence.
- The actual runtime implementation must be reviewed against `CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md` and `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md`.

## 10. Status and completion criteria

This contract resolves the **documentation-level shape** of definition IDs, instance IDs, and building-local child references. It does not claim that the content catalog has been fully validated or that a runtime implementation exists.

It is ready for implementation planning when:
- Product/technical authority approves the proposed identity contract;
- the selected MVP interactables have explicit IDs;
- a static validator exists and passes against the selected content;
- persistence tests prove stable resolution across save/load and scene-tree reorganization.

**Final status:** Proposed identity contract; documentation reconciliation only. No product scope or approved MVP behavior has changed.
