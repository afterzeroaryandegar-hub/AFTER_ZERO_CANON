# W7.5 — Semantic Stable-ID Occurrence Classification: Building / Graph / Room / Landmark / POI

- Date: 2027-01-02
- Immutable baseline HEAD: `0ce333d2c6e383c95017ffb6750c2c92450be180`
- Scope: bounded semantic classification of the building-definition, building-graph, room-archetype, landmark, POI, level-brief, building-local child-key and module-anchor namespaces in the current building owner package.
- Status: **PARTIAL — owner roster and proposed graph export reconciled; W7.5 remains OPEN.**
- Canonical authority: `WORLD_DISTRICT_BIBLE.md` §7.4 owns the finite 18-building roster; `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` §§4, 18.1–18.8 maps IDs and legacy candidates; `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §§3–5 defines global and instance identity boundaries.

## 1. Namespace ownership and semantic classification

| Namespace / token shape | Canonical role and owner | Occurrence disposition |
|---|---|---|
| `building.def.<family>.<archetype>` | Reusable building archetype definition; Building/Level Design owner | Exactly 18 Proposed active definition IDs map one-to-one to the finite roster in catalog §§18.1–18.3. The earlier 27-candidate table is historical input; §18.8 dispositions control merge/retirement. |
| `building.graph.<family>.<archetype>.v1` | Versioned semantic room/portal topology for one building definition | Exactly 18 Proposed graph IDs, each paired with its matching `building_definition_id`; terminal `.v1` agrees with positive `graph_version: 1`. The suffix is part of the graph ID, not a placed graph instance. |
| `building.inst.<world_id>.<stable_placement_key>` | One placed building in one world | Contract shape only. It is not a reusable definition and is not instantiated by the Proposed graph catalog. |
| `room.<function>[.<variant>]` | Reusable semantic room archetype; Building owner | Graph node `room_archetype` values reference room definitions. They are not node/room instance IDs. |
| `floor_key`, `room_key`, `local_key`, `local_portal_key` | Definition/version-local child identity | Floor, room, portal and fixture child identities are local to the owning building definition/version. Repeated unit keys are qualified by the authored stable unit key, not array position or display label. |
| `landmark.def.*`, `landmark.inst.*` | Reusable navigation/visual landmark role versus placed world occurrence | Landmark definitions are not necessarily buildings; a landmark may reuse one of the 18 buildings or be a street/terrain feature. Placement requires a separate world-scoped instance. |
| `poi.def.*`, `poi.inst.*` | Reusable point-of-interest role versus placed world occurrence | POI roles are content/navigation anchors, not building archetypes, districts, guaranteed loot or services. |
| `level_brief.*` | Production/authoring brief identity | A brief maps to a building definition or variant; it is not a runtime building or graph. |
| `construction.module.def.*`, `fixture.module_anchor.*` | Construction module definition and a possible host-local semantic attachment key | A module definition is not a placed module instance. Anchor keys bind to a building/graph child or authored site/portal context; they are not independent global fixture instances. |

The global identity contract is explicitly Proposed. No identifier is promoted to Canon or approved Save identity by this classification.

## 2. Owner roster and legacy disposition

The building owner catalog states that `WORLD_DISTRICT_BIBLE.md` §7.4 controls the 18-entry city roster. Catalog §§18.1–18.3 assign eight Tier A, eight Tier B and two Tier C archetypes. Section 18.4 retires or merges the older candidate taxonomy; §§18.5–18.6 prevent room grammar, level briefs, landmarks and POIs from expanding the building roster.

Representative legacy dispositions include:
- `building.def.residential.small.home`: retired as ambiguous; starting home and generic detached/row variants now resolve to distinct approved-roster candidates.
- `building.def.residential.row.home`: merge alias to `building.def.residential.detached_row_houses`.
- `building.def.residential.apartment.low`: merge alias to `building.def.residential.small_apartment_block`; mid-rise candidate is retired.
- `building.def.commercial.corner.shop`: merge alias to `building.def.commercial.hardware_general_goods`.
- `building.def.industrial.depot`: no separate transport-depot archetype; only service-bay grammar is reused.
- Medical care home, hospital wing, standalone lab, security station/depot/compound and outskirts compound are not independent roster entries.

Historical candidate mentions in §§6.1–6.6, audit history, briefs and Progress/Recovery are not new active definitions. A narrative or consumer mention does not create a new building archetype.

## 3. Proposed graph export structural reconciliation

Source: `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json` at the immutable baseline above.

| Check | Observed result | Disposition |
|---|---:|---|
| Declared / actual graph records | 18 / 18 | Match |
| Unique `building_definition_id` values | 18 | No duplicate |
| Unique `graph_id` values | 18 | No duplicate |
| Definition-to-graph pairing | 18 / 18 | Every graph maps to one unique roster definition |
| Graph ID suffix vs `graph_version` | 18 / 18 | All IDs end in `.v1`; all versions are positive integer 1 |
| Room/site nodes | 98 | Structural count only |
| Portal edges | 98 | Structural count only; edges are not placed doors |
| Module-anchor bindings declared / actual | 20 / 20 | Match |
| Unique binding keys | 20 | No duplicate |
| Anchor binding status | 20 PROPOSED | No production approval implied |

A qualified-key structural check was also performed against all 18 graph records. For per-unit expressions, the symbolic `<stable_unit_key>` was consistently resolved to one representative key (`UNIT_A`) before endpoint comparison. Under that declared template rule: no duplicate qualified node keys, no duplicate qualified portal keys, no unresolved portal endpoint expressions, no graph-version mismatch, and no invalid explicit host/graph references were found. This is a static reference check only; it is not a runtime graph, collision, traversal or egress test.

The apartment graph deliberately stores per-unit node keys as qualified expressions such as `unit.<stable_unit_key>.entry`. A naive comparison of the compact endpoint token `unit.entry` against the unexpanded expression would incorrectly report false missing endpoints. The qualified expression is authoritative for the symbolic template and must be resolved consistently.

## 4. Module-anchor crosswalk boundary

The Proposed export contains 20 unique module-to-host/graph/local-key/anchor binding records. The companion fixture audit classifies 18 as explicit host bindings and two as intentionally polymorphic:
- perimeter barrier segments require an explicitly authored exterior perimeter key; no interior room key is inferred;
- reinforced gates reuse an existing compatible portal and do not create a second portal identity.

These are module eligibility bindings, not a complete ordinary-fixture inventory and not placed module/fixture instances. No transform, coordinate, footprint, approach, clearance, placed capacity, collision evidence or runtime interaction proof is supplied by the binding export. The two polymorphic records legitimately have no single `graph_id` because their host is resolved by the authored perimeter/compatible portal contract.

The separate construction module catalog contains 12 Proposed module definitions. A module definition, repair profile, fault vocabulary, host binding, placed module instance and capacity record remain distinct identities.

## 5. Existing semantic blockers preserved — no silent edits

The owner’s blockout-readiness audit already records these unresolved authoring decisions:
1. Municipal utility `utility` node uses `room.service.passage`, which does not describe the apparatus room.
2. Agricultural shed `work` node uses `room.service.passage`; functional work-space versus circulation and bay/storage split remain unresolved.
3. Roadside service-stop `service` node uses `room.service.passage` despite its functional service/storage brief; its relation to stock remains unresolved.
4. Hardware/general-goods optional `service` node needs a defined functional role before instantiation.
5. Large industrial shell must distinguish exterior envelope/site representation from a traversable room node.
6. Small watch-post composition (combined or separate shelter/post spaces) remains a placed-variant decision.
7. Apartment lower two-room profile variant is not represented by the current three-to-four functional-room-per-unit graph; graph/profile must be retained together or revised through a versioned decision.
8. Farmstead optional `utility` node is isolated and explicitly deferred from the v1 placed instance.

These are not repaired by this audit. No room archetype, portal, graph, building definition, module binding, dimension, access rule, MVP scope or Canon decision is changed. The existing blockout and portal audits remain the controlling records for the specific topology and authoring issues.

## 6. Exact source set reviewed

- `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §§3–5 — global definition namespaces, owner-scoped IDs, world instances and local building children.
- `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` §§4–4.1, 6.1–6.6, 7.1–7.4, 10, 18.1–18.8 — namespace declaration, 18-entry mapping, room grammar and legacy dispositions.
- `WORLD_DISTRICT_BIBLE.md` §7.4 — finite roster authority.
- `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json` — 18 graph templates and 20 anchor bindings.
- `construction_module_catalog_full_game_v1.proposed.json` — 12 Proposed module definitions.
- `BUILDING_ARCHETYPE_BLOCKOUT_READINESS_AUDIT.md` §§1–7 — graph readiness, semantic blockers and non-runtime boundary.
- `BUILDING_FIXTURE_INTERACTION_ANCHOR_AUDIT.md` §§1–9 — 20 binding cross-check and placed-anchor evidence boundary.
- `BUILDING_PORTAL_ACCESS_EGRESS_PERSISTENCE_AUDIT.md` §§1–7 — portal topology, optional/per-unit interpretation, access and persistence boundaries.
- `STABLE_ID_OCCURRENCE_AND_USE_SITE_LEDGER.md` — prior register-level identity owner and historical/alias policy.

This is a bounded semantic owner-package tranche, not a per-line transcript of every building/room/landmark/POI token in every current Markdown and JSON file. It does not close all dotted namespaces, all current use-sites, exhaustive numbered-section endpoints, the read-only checker gate, or independent review.

## 7. W7.5 disposition and next work

**Building/graph/room/landmark/POI owner semantics: reconciled at the bounded owner-package and Proposed-export level.** The 18-entry building roster, 18 versioned graphs, local room/portal identity, 20 module-anchor bindings and known legacy dispositions are separated without expanding Canon or MVP scope.

**W7.5 remains OPEN; retain documented design coverage at 99/100.** Remaining work includes other dotted namespaces (construction projects/modules/repair/fault/station, art/audio/localization/tags and any unclassified families), complete per-occurrence semantic coverage across the current inventory, exhaustive current numbered-section endpoint reconciliation, and independent read-only reviewer sign-off. Static graph checks do not authorize runtime or gameplay testing.
