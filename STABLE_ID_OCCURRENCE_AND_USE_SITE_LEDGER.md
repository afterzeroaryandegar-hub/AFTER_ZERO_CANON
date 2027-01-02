# AFTER ZERO — Stable-ID Occurrence & Use-Site Ledger

- Status: **W7.5 working evidence artifact — documentation-only; Proposed identity rules remain Proposed**
- Snapshot branch: `docs/documentation-organization-2026-12-29`
- Snapshot base HEAD before this ledger: `e047830d958c4dd12041b85bd95a82c2bfc19f0b`
- Root inventory at scan: 62 Markdown files, four Proposed JSON exports, and one Python documentation-checker source (67 blobs total; recursive tree `truncated=false`).
- Purpose: consolidate the current ID-family owners, canonical roster sources, principal consumer documents, alias/retirement/sentinel rules, and package-wide occurrence-scan boundaries. This is a reference/assurance index, not a second content roster and not an approval record.

## 1. Reading rules and evidence limits

1. The owning specialist source controls the exact roster, definition, lifecycle, and version semantics. This ledger does not override it.
2. A literal occurrence is not automatically a definition. Occurrences may be owner definitions, consumer references, examples, historical checkpoints, aliases, sentinels, test-local labels, or schema/property strings.
3. A reference in a consumer document does not create a new roster entry. A stable ID must resolve through its owner and exact version/scope.
4. Uppercase compact IDs are owner-scoped domain identifiers. Lowercase dotted IDs are reusable definition or production-asset namespaces. Neither family is a world-instance ID unless its owner contract explicitly says so.
5. IDs found in Proposed documents or Proposed JSON remain Proposed. This ledger does not approve content, Canon, MVP scope, save fields, migrations, or implementation.
6. The scan was lexical and repository-wide across the 67 current root blobs. It is a discovery layer; code-like strings, prose examples, JSON property suffixes (for example `.name`, `.description`, `.v1`), and historical logs require semantic interpretation. It must not be described as a parser-level proof that every occurrence is valid.

## 2. Canonical family ownership and principal use-sites

| Family | Current roster / identity baseline | Canonical owner | Principal consumers / cross-reference locations | Required classification |
|---|---|---|---|---|
| `FAC_*` | `FAC_COMM_001`, `FAC_LOG_002`, `FAC_WORK_004` are the three primary communities; `FAC_MED_003`, `FAC_SEC_005`, `FAC_FIELD_006` are service/work-role traces | `FACTION_DOSSIERS.md`; `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md` | `CHARACTER_BIBLE.md`, `MAIN_NARRATIVE_OUTLINE.md`, `MAIN_QUEST_CATALOG.md`, `FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md`, `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md`, Progress/Recovery history | Three primary definitions only. The three legacy role IDs must never be counted as independent factions or diplomacy tracks. |
| `CHR_PLAYER_*`, `CHR_NPC_*` | Player identity plus seven Proposed recurring NPC records (`CHR_NPC_001`–`007`) | `CHARACTER_BIBLE.md` | Narrative Outline, Main Quest Catalog, Faction Dossiers, Narrative Bible, W7 review and Progress/Recovery | Person identity is distinct from faction membership, role, dialogue node, and player-control state. NPC proposals are not guaranteed scenario participants. |
| `VEH_*` | Three Proposed archetypes: passenger car, utility pickup, light cargo van | `VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md` | Economy, Item Catalog, Crafting/repair, W7 review, content roster | Archetype definition is not a placed vehicle instance; exact IDs and parameters remain owner-controlled and Proposed. |
| `CROP_*`, `ANM_*` | Four crop archetypes and two animal-group archetypes | `AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md` | Economy, Item Catalog, Crafting, Building/Level Briefs, W7 review | Definition IDs are distinct from plot/crop-cycle/animal-group instances. Production quantities and balance remain Proposed. |
| `RCP_*` | Nine representative recipe definitions: `RCP_FOOD_MEAL_01`, `RCP_WATER_TREAT_01`, `RCP_FOOD_PRESERVE_01`, `RCP_TOOL_REPAIR_01`, `RCP_WORKSHOP_REPAIR_01`, `RCP_WEAPON_MAINT_01`, `RCP_GEAR_REPAIR_01`, `RCP_SHELTER_BUILD_01`, `RCP_COMPOST_PLOT_01` | `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` §4.2 | Proposed recipe JSON export, Item Catalog, Economy, Agriculture, Building/Construction, W7 review | Recipe definition/version is distinct from work-order ID, item ID, module ID, and schema/catalog version. |
| `MQ-*` | 16 main-quest cards (`MQ-01`–`MQ-16`) | `MAIN_QUEST_CATALOG.md` | Main Narrative Outline, Character Bible, Side Quest/Dynamic Events Catalog, World District Bible, W7 review | Quest definition/card is not a per-world quest instance or applied effect record. |
| `MN-*` | Eight narrative-thread families (`MN-01`–`MN-08`) | `MAIN_NARRATIVE_OUTLINE.md` | Main Quest Catalog, narrative consumer docs, W7 review | Thread family is not a quest card or a mandatory quest chain. |
| `SQ-*` | Five retained authored templates: `SQ-002`, `SQ-004`, `SQ-009`, `SQ-015`, `SQ-016` | `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` §4 | Character Bible, Main Quest Catalog, Narrative Outline, Content Roster, W7 review | Eleven original brainstorm IDs are merged aliases, not separately schedulable quests: SQ-001→MQ-01; SQ-003→MQ-06/DE-002; SQ-005→MQ-07/DE-008; SQ-006→MQ-09; SQ-007→existing trade/agreement interaction; SQ-008→MQ-03/MQ-05; SQ-010→MQ-10; SQ-011→MQ-08; SQ-012→MQ-12/DE-016; SQ-013→MQ-06/DE-005; SQ-014→character-memory/evidence interaction. |
| `DE-*` | 13 active archetypes: DE-001–008, DE-010–012, DE-014, DE-016 | `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` §5 | Character Bible, Main Quest Catalog, World District Bible, Narrative Outline, Content Roster, W7 review | DE-009→DE-006; DE-013→DE-007; DE-015→DE-011 are aliases. DE-000 is a sentinel/example, not an active event. |
| `END-*` | Four Proposed ending families: END-A through END-D | `MAIN_NARRATIVE_OUTLINE.md` §11; GDD narrative section | Main Quest Catalog, Character Bible, Faction/Community, Content Roster, W7 review | END-E and END-F are historical continuation-state labels only; succession/open-world continuation are not extra ending families. |
| `S01`–`S03` | Three Proposed starting-scenario definitions on the same city/map/home | `WORLD_DISTRICT_BIBLE.md` §13.1 | Economy, Character/Faction, Main Narrative Outline, Environment, Content Roster, vertical-slice brief | Scenario definition does not create a new world identity, city, or guaranteed cast. |
| `T-*`, `TR-*` | Seven time-period references and fifteen truth-ledger records (`TR-001`–`TR-015`) | `WORLD_TIMELINE_TRUTH_LEDGER.md` | GDD, Narrative Outline/Bible, W7 review, Progress/Recovery | Truth, belief, claim, rumor, and unknown provenance remain distinct. TR-015's Progress/Recovery occurrences are historical review references, not authored downstream narrative consumers. |
| `D-*`, `O-*` | Decision records (D-001–D-014 with intentional gaps) and open questions including O-002/O-003 | `DECISIONS.md`; `OPEN_QUESTIONS.md` | GDD, MVP, P0, README, Roadmap, W4/W5 packets, W7 and all authority summaries | Decision IDs are governance records, not gameplay content IDs. Preserve gaps; never renumber historical decisions. |
| `TA-*` | Ten technical-architecture record IDs (`TA-001`–`TA-010`) | `TECHNICAL_ARCHITECTURE.md` | MVP execution/acceptance and W7 technical authority references | Architecture record IDs are not runtime object IDs or save schema versions. |
| `MVP-AT-*` | Ten MVP acceptance criteria (`MVP-AT-01`–`MVP-AT-10`) | `MVP_ACCEPTANCE_TEST_TRACEABILITY.md` | MVP Vertical Slice Brief, MVP Implementation Execution Plan, QA Strategy, Technical Architecture, W7 review | Acceptance IDs remain Planned/Not Run until actual evidence exists; the identifier does not imply a passed test. |
| `QA-FT-*` | Ten local QA functional-test labels | `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md` | QA traceability and review records | QA-local IDs remain in the QA namespace; do not promote them to global gameplay/content IDs. |
| `RA-001`–`RA-018` | Eighteen descriptive regional-activity patterns | `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md` | Regional Simulation, W7 review and Progress/Recovery | Proposed pattern labels, not persistent event IDs or additional DE records. |
| `item.*` | 50 Proposed item definitions | `ITEM_RESOURCE_CONTENT_CATALOG.md`; framework in `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md` | Item JSON export; Economy, Crafting, Survival, Agriculture, Vehicle, Combat, QA, W7 | Item definition/version is distinct from stack, batch, custody, site stock and world instance. In JSON, dotted child keys such as `.name`, `.description`, and `.v1` are fields/version values, not separate item definitions. |
| `building.def.*` | 18 Proposed building archetypes | `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md`; roster boundary in `WORLD_DISTRICT_BIBLE.md` §7.4 | Building audits, Crafting, Agriculture, QA, W7, building graph JSON | Reusable archetype only; placed building identity and transforms are world-scoped. |
| `building.graph.*.v1` | 18 Proposed semantic graph templates | Building/Interior/Landmark Catalog; graph JSON export | Crafting, Building audits, QA, W7 | Graph ID/version is not a placed graph instance. |
| `construction.module.def.*` | 12 Proposed construction-module definitions | Crafting/Construction design; construction-module JSON export | Building/Level Briefs, Agriculture, Item Catalog, graph/anchor JSON, QA, W7 | Definition is distinct from placed module instance and registry binding. |
| `construction.module.repair.def.*` | 12 Proposed module repair profiles | Crafting/Construction design; construction-module JSON export | Building/Level Briefs, repair workflows, QA, W7 | Profile ID/version is distinct from fault, work order and module instance. |
| `art.*` | 20 Proposed art/animation/VFX/environment asset definitions | `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` §16 | UX/UI, building briefs, Audio, W7 review | Production asset identity/revision is not a gameplay definition, placed instance, or shipped asset; manifest entries remain unassigned until source/rights/import/review evidence exists. |
| `sfx.*`, `amb.*`, `ui.feedback.*`, `music.*` | 30 Proposed sound/music/UI-feedback asset definitions | `AUDIO_MUSIC_SOUNDscape_BIBLE.md` §16 | Combat, Zombie AI, UX/UI, vehicle and environment docs, W7 review | Asset ID is separate from gameplay stimulus/event authority and audio presentation state. |
| Dialogue families `CONV_*`, `NODE_*`, `LINE_*`, `CHOICE_*`, `INFO_*`, `MEM_*`, `RUMOR_*` | Schema/examples exist; no complete production dialogue roster is approved | `DIALOGUE_CONVERSATION_BIBLE.md` §12; family contract in Content Identity §7 | Character Bible, Narrative Content Bible, Main Narrative/Quest docs, W7 review | Sample IDs such as `CONV_SAMPLE_001` and `NODE_SAMPLE_001` are examples only; role/beat labels such as ROLE-01 and O-03 are not global persistent IDs. |

## 3. JSON export and owner-consumer crosswalk

| Export | Owner | Declared baseline | Principal consumers | Status |
|---|---|---:|---|---|
| `item_catalog_full_game_v1.proposed.json` | Item Catalog | 50 item definitions | Economy, Crafting, Survival, Agriculture, Combat, Vehicle | Proposed |
| `recipe_catalog_full_game_v1.proposed.json` | Crafting | 9 recipe definitions | Item Catalog, Economy, Agriculture, Construction | Proposed |
| `construction_module_catalog_full_game_v1.proposed.json` | Construction/Crafting | 12 modules + 12 repair profiles | Building Catalog, graph/anchor export, Agriculture, QA | Proposed |
| `building_graph_and_module_anchor_catalog_full_game_v1.proposed.json` | Building Content | 18 building definitions + 18 graphs + 20 candidate module-anchor bindings | Construction, Level Design, fixture/portal audits, QA | Proposed; binding/evidence gaps remain explicitly unlinked |

The exports are typed handoff artifacts, not additional authorities. Their exact IDs must resolve against the Markdown owner roster and the matching owner/version. The JSON strings used as localization keys, display labels, field names, and examples are not automatically stable content IDs.

## 4. Explicit exception and ambiguity dispositions

| Observed token / class | Disposition | Do not do |
|---|---|---|
| `FAC_MED_003`, `FAC_SEC_005`, `FAC_FIELD_006` | Service/work-role trace IDs | Do not create extra factions or diplomacy systems. |
| Eleven merged `SQ-*` IDs | Historical/merged aliases with explicit targets above | Do not schedule, count or author them as independent quests. |
| `DE-009`, `DE-013`, `DE-015` | Merged dynamic-event aliases | Do not create independent event scheduler entries. |
| `DE-000` | Sentinel/example | Do not count as an active event. |
| `END-E`, `END-F` | Historical continuation-state labels in audit/recovery history | Do not add ending families; canonical ending roster remains END-A–END-D. |
| `RA-001`–`RA-018` | Proposed descriptive pattern labels | Do not persist as DE IDs or event instances. |
| `QA-FT-*`, `MVP-AT-*` | Test/acceptance traceability namespaces | Do not imply test execution or pass from their presence. |
| `ROLE-*`, `O-*` narrative beat labels, sample dialogue tokens | Local outline/schema examples unless explicitly registered by their owner | Do not treat as global content IDs. |
| Dotted JSON property suffixes (`.name`, `.description`, `.v1`) | Fields, localization keys, or version markers according to their parent record | Do not parse every dotted string as a separate definition. |
| Legacy building candidates and alternate archetype labels in historical audit material | Historical/merged/variant references, resolved by the 18-entry active roster | Do not expand the active building roster beyond 18 without owner approval. |

## 5. Current-package scan record

- The current recursive root tree contains 67 blobs: 62 Markdown documents, four Proposed JSON exports, and `validate_gdd_content_crosswalks.py`. The tree response was complete (`truncated=false`).
- All 67 blobs were fetched by their exact tree blob SHA. A broad lexical scan covered selected compact-token patterns and known lowercase dotted namespaces; domain-specific grammars such as vehicle, crop, animal and recipe IDs were separately reconciled against their authoritative owner rosters. Empty lexical matches in a document do not mean the document is irrelevant: some source-owner docs define concepts in prose or use other naming conventions.
- The scan is not a substitute for the semantic owner/use-site review. In particular, JSON field suffixes, historical status logs, aliases, examples, and test labels require the dispositions in §§2–4.
- The historical 56-file W7.1 filename/heading endpoint scan is not re-labelled as a 62-file scan. This ledger is a separate current-inventory identity pass.
- This ledger does not claim exhaustive numbered-section endpoint reconciliation, checker execution, independent review, runtime validation, gameplay testing, balance, geometry, save/load, performance or release readiness.

## 6. W7.5 disposition

**Identity family ownership and exception policy: reconciled at the register level.** The canonical owners, bounded rosters, primary consumer documents and known alias/sentinel/historical/local-label classes are recorded above.

**W7.5 remains OPEN.** This artifact does not independently prove every exact occurrence and every section endpoint by semantic manual review, does not contain a complete per-line occurrence dump, and does not satisfy the read-only validator execution record or separate independent reviewer sign-off required by W7 §190. Keep documented design coverage at 99/100 until those gates are evidenced. No Canon, MVP, Proposed status, save schema, migration or implementation authorization is changed.


## 7. Current-inventory lexical discovery addendum — 2027-01-02

The inventory figures in the header and §5 above describe the historical scan snapshot at the time this ledger was first created; they are not the latest repository inventory. The current branch subsequently reached HEAD `164bfcf47c7815875be1307bebd5df0521316f0a`, with 65 Markdown files, four Proposed JSON exports, one checker and one workflow (71 blobs total).

A separate lexical discovery report, `W7_5_CURRENT_INVENTORY_LEXICAL_ID_DISCOVERY_2027-01-02.md`, records a complete blob-SHA fetch and selected-pattern scan of the preceding immutable snapshot `878c72fba8876eef249436978f190a0475f6a52c`: 64 Markdown + four JSON files, 4,021 raw selected-pattern matches, 53 files with one or more matches. This scan is a discovery index only. It does not provide per-line semantic dispositions and does not close W7.5.

For current semantic closure, extend the candidate set to the report/handoff additions and classify every candidate against its owning source, lifecycle, alias/sentinel/history rules and actual use-site. Do not treat the lexical count as a validated ID count or a completion percentage.


## 8. Semantic occurrence tranche — FAC family (2027-01-02)

A first targeted semantic tranche is now recorded in `W7_5_SEMANTIC_OCCURRENCE_CLASSIFICATION_FAC_2027-01-02.md`, against immutable baseline HEAD `0e983bf40d11d85182cb55095ec28b6434fa7a7c`. It classifies selected FAC-token occurrences by exact source line across ten current owner/consumer/audit documents. The owner roster resolves to exactly three primary community IDs (`FAC_COMM_001`, `FAC_LOG_002`, `FAC_WORK_004)); `FAC_MED_003`, `FAC_SEC_005`, and `FAC_FIELD_006` remain integrated service/work-role traces only. Narrative/quest uses and historical W7/Progress occurrences are distinguished from owner definitions. Two inspected documents contain no selected FAC tokens and do not introduce competing IDs.

This is one namespace tranche only. It is not a package-wide semantic transcript and does not classify the remaining ID families or every current Markdown/JSON occurrence. W7.5 remains OPEN; retain 99/100 coverage.


## 9. Semantic occurrence tranche — CHR_NPC family (2027-01-02)

The targeted CHR tranche is recorded in `W7_5_SEMANTIC_OCCURRENCE_CLASSIFICATION_CHR_2027-01-02.md`, against immutable baseline HEAD `0fdbc94f45e958cd146bb568bb7a39fc99cf5721`. It classifies selected CHR-token occurrences by exact line across ten current owner/consumer/audit documents. Character Bible owns exactly seven Proposed recurring person IDs (`CHR_NPC_001`–`CHR_NPC_007`). It explicitly separates person identity from player-control identity and rejects global `CHR_PLAYER_001` and parallel `CHR_LEADER_*` families. Narrative roles and community leadership are consumer assignments on existing person records.

This is the second targeted family tranche, not package-wide semantic closure. W7.5 remains OPEN; retain 99/100 coverage.


## 10. Semantic occurrence tranche — VEH / CROP / ANM / RCP (2027-01-02)

The third semantic tranche is recorded in `W7_5_SEMANTIC_OCCURRENCE_CLASSIFICATION_VEH_CROP_ANM_RCP_2027-01-02.md`, against immutable baseline HEAD `a26a861da616e951d52d2f53fce26def298d1cbb`. It classifies the selected vehicle, crop, animal-group and recipe tokens by exact source lines across 12 owner/consumer/audit documents. The Vehicle owner defines three Proposed archetypes; Agriculture owns four Proposed crop definitions and two Proposed group-level animal definitions; Crafting owns nine Proposed recipe definitions. Archetype IDs are not physical vehicle IDs; crop/animal definitions are not item IDs; recipe definitions are distinct from work orders, stations, target/output items and module instances.

This is a bounded tranche, not package-wide closure. W7.5 remains OPEN; retain 99/100 coverage.


## 11. Semantic occurrence tranche — MN / MQ / SQ / DE / END (2027-01-02)

The fourth semantic tranche is recorded in `W7_5_SEMANTIC_OCCURRENCE_CLASSIFICATION_MN_MQ_SQ_DE_END_2027-01-02.md`, against immutable baseline HEAD `a26a861da616e951d52d2f53fce26def298d1cbb`. It classifies selected narrative-family occurrences by exact line across seven owner/consumer/audit documents. The owner map remains: eight MN threads; sixteen MQ cards; sixteen SQ trace IDs with five retained and eleven merged; sixteen DE trace IDs with thirteen active and three merged aliases; exactly four ending families. `DE-000` is sample-only, and `END-E/F` are historical continuation labels, not endings.

This is a bounded family tranche, not complete package-wide semantic closure. W7.5 remains OPEN; retain 99/100 coverage.


## 12. Semantic occurrence tranche — TR / Dialogue (2027-01-02)

The fifth semantic tranche is recorded in `W7_5_SEMANTIC_OCCURRENCE_CLASSIFICATION_TR_DIALOGUE_2027-01-02.md`, against immutable baseline HEAD `ffdce301c0489acd04ee1907f54e7b1b8c48c5c2`. It classifies the fifteen `TR-001`–`TR-015` truth records and the proposed Dialogue Bible families/sample tokens across eight owner/consumer/audit documents. Truth status remains eleven Canon, two Unknown and one Canon fictional-city fact plus one Proposed policy (as itemized in the owner ledger); dialogue's concrete CONV/NODE/LINE/CHOICE tokens are illustrative only, with no active production roster claimed. D-/TA-/T-/TR- namespaces remain distinct.

This is a bounded tranche only. W7.5 remains OPEN; retain 99/100 coverage.


## 13. Semantic occurrence tranche — S01 / S02 / S03 (2027-01-02)

The sixth semantic tranche is recorded in `W7_5_SEMANTIC_OCCURRENCE_CLASSIFICATION_SCENARIOS_2027-01-02.md`, against immutable baseline HEAD `987611dba9df7c7e10c30e6503fbe36b78e107cd`. It classifies the three Proposed starting-scenario labels across eight owner/consumer/audit documents. `WORLD_DISTRICT_BIBLE.md` §13.1 remains the sole start-state authority; the scenarios share the same fictional city/map/home/opening conditions and differ only in authored external world state and opportunity. Scenario labels do not mint duplicate world, district, community or character identities.

This is a bounded scenario tranche, not complete world/building/seed semantic closure. W7.5 remains OPEN; retain 99/100 coverage.


## 14. Current-tree inventory and presentation-reference finding — 2027-01-02

- Immutable inventory baseline: `6e427d6e819475a3ee7b3ba3487f34eb4a10213e`; current branch tree contained 82 blobs: 76 Markdown files, four Proposed JSON exports, one Python checker and one GitHub Actions workflow.
- The 80 Markdown/JSON content files were fetched and scanned for the currently registered compact ID patterns and known dotted namespace families. This is selected-pattern discovery, not a complete grammar for every token shape and not semantic classification of every occurrence. It is not directly comparable with the older 4,021-match/68-file scan because inventory and selected pattern set have changed.
- A previously unindexed owner-specific presentation-key convention was found in the Proposed exports:
  - Item export: 50 item records, 100 unique planned asset-slot keys (50 `asset.icon.<item_id>.v1`, 50 `asset.world.<item_id>.v1`) and 100 unique `loc.<item_id>.name/description` keys.
  - Recipe export: nine recipe records, nine unique `asset.icon.recipe.<recipe_id>.v1` keys and 18 unique `loc.recipe.<recipe_id>.name/description` keys.
  - Aggregate: 109 unique planned asset-slot keys and 118 unique localization keys. Item and recipe asset slots remain UNASSIGNED_NOT_SHIP; translated strings remain unassigned.
- Added `W7_5_SEMANTIC_OCCURRENCE_CLASSIFICATION_PRESENTATION_REFERENCE_KEYS_2027-01-02.md` at baseline `6e427d6e819475a3ee7b3ba3487f34eb4a10213e` (report commit `26f84fb76f14d3cbb6a081022e207c1ab7b294db`).
- Updated the identity contract §3.2 to record these as owner-scoped presentation references, not global gameplay definition IDs; explicitly separated them from `art.*` production asset identities and retired uppercase `LOC_*` examples.
- Updated this register's §4 with the 109/118 presentation-key count and the unassigned production crosswalk boundary.
- Static checker inspection found item asset status is checked at lines 440–468, but deterministic asset-key shape and mapping to `art.*` are not checked there. Recipe validation lines 500–532 checks IDs/tags/item refs but does not validate icon/localization-key mapping in that portion. Checker execution was not performed in this tranche.
- **Coverage remains 99/100; W7.5 remains OPEN.** Selected-pattern scan does not close per-occurrence semantic classification. Exhaustive current numbered-section/link endpoint reconciliation, authorized read-only validator execution evidence and independent reviewer sign-off remain open. No Canon, MVP, actual asset status, translation status, save schema, migration or implementation scope changed.


## 15. Bounded section-endpoint review of the W7.5 report set — 2027-01-02

- Current verified tree before this entry: HEAD `078f82e12764c49a2db121fecad220631e1b5e79`; 83 blobs (77 Markdown, four Proposed JSON exports, one Python checker and one workflow).
- A bounded review covered the 14 W7.5 handoff/lexical/semantic reports then present, including the presentation-reference report. No local Markdown link destinations were authored in those reports.
- The review found six incorrect section-reference expressions:
  1. Governance/Architecture/MVP report used `W7 source lines 2009–2025`, but 2009–2025 are source line numbers, not section numbers. Corrected to `W7 lines 2009–2025`.
  2. Art/Audio/Localization report cited nonexistent Content Identity §3.3. Corrected to §3.2.
  3. Construction report cited project definitions as Crafting §11.1; corrected to §11.2.1.
  4. Construction report cited module roster as Crafting §11.2; corrected to §11.2.2.
  5. Construction report cited the 11.2.5 module-definition register as §11.2.8; corrected to §11.2.5.
  6. Construction report cited station classes as Crafting §11.6; corrected to §7.1.
- Source headings were inspected for the corrected endpoints. The three correction commits and the prior presentation-key report/contract/register/ledger/progress commits all triggered successful GitHub Actions runs; the latest correction run on HEAD `078f82e12764c49a2db121fecad220631e1b5e79` completed SUCCESS (run `53298588735`).
- This is a bounded review of the W7.5 report set, not exhaustive reconciliation of every numbered-section expression in all 77 Markdown files. The historical 464-endpoint W7.1 scan remains tied to its original 56-file snapshot and must not be generalized to the current tree.
- **W7.5 remains OPEN; coverage remains 99/100.** Complete current-tree endpoint/link reconciliation, full semantic occurrence/use-site closure, reproducible validator evidence on the eventual final HEAD and independent reviewer sign-off remain outstanding.


## 16. Bounded W7.5 report-set endpoint review — 2027-01-02

- Added `W7_5_CURRENT_REPORT_SET_SECTION_ENDPOINT_RECONCILIATION_2027-01-02.md` at baseline `cdcd75f13aa14583033c709a8e36360dc5e63f12`; report commit `0ab1b71f6c0c8fab4b9ee4ecbd2406405a9ef21b`.
- Reviewed 14 W7.5 handoff/lexical/semantic reports. No local Markdown link targets were present. Concrete section references were checked against owner-document heading inventories; Economy/Crafting line references were checked at their exact source ranges.
- Six bad references were corrected and are detailed in the endpoint report and W7 §197. The handoff's §... placeholders are not actual endpoints.
- The endpoint report set is PASS within its 14-document scope only. It does not close current-tree endpoints across the remaining Markdown files.
- The 464-endpoint W7.1 result remains historical evidence for the 56-file snapshot. The later 82/82 navigation-link result covers README, GDD Reading Summary, Open Questions and Roadmap only.
- **W7.5 remains OPEN; coverage remains 99/100.** Full current-tree endpoint/link reconciliation, complete per-occurrence semantic classification and independent review remain outstanding.


## 17. Current-tree endpoint scanner result — 2027-01-02

- Added read-only `validate_gdd_section_endpoints.py` and wired it into the existing documentation-only GitHub Actions workflow.
- Baseline HEAD: `7a4b24b9603f5c38f4eb2dcb65585ce4f339ca96`; 85 blobs (78 Markdown, four Proposed JSON, two Python documentation checkers, one workflow).
- Latest scan: 78 root Markdown files; 90 local Markdown links; zero broken links/anchors; 640 explicit filename-section references; 1,297 known-alias section references; zero invalid explicit/alias endpoints.
- 427 bare/implicit references remain for semantic owner review. Top sources: Completion Audit 116, Progress/Recovery 60, Building/Level Design Catalog 49, W7 42, Crafting/Construction 21, Item Catalog 15. These are review candidates, not confirmed broken endpoints.
- Existing content crosswalk checker and new endpoint scanner both completed SUCCESS in Actions run `53300862666`.
- The scanner's PASS is limited to explicit/known-alias endpoints and local links; implicit references remain open. It does not replace semantic owner review or independent sign-off.
- **W7.5 remains OPEN; coverage remains 99/100.** No gameplay implementation, runtime, Godot or product Python tests were run.
