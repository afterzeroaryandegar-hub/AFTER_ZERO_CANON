# W7.5 — Semantic Stable-ID Occurrence Classification: FAC Family

- Date: 2027-01-02
- Baseline commit: `0e983bf40d11d85182cb55095ec28b6434fa7a7c`
- Scope: targeted FAC-family semantic pass over ten current owner/consumer/audit documents.
- Status: **PARTIAL — one namespace tranche only; W7.5 remains OPEN.**
- Method: each selected `FAC_[A-Z]+_NNN` token occurrence in the listed documents was inspected in source context and assigned a semantic role using the owner roster and cross-document evidence. Line numbers refer to the immutable baseline commit above.

## 1. Canonical owner and semantic dispositions

| IDs | Classification | Canonical meaning / target | Rule |
|---|---|---|---|
| `FAC_COMM_001` | Owner definition | Common Ground primary community | One of exactly three primary communities. |
| `FAC_LOG_002` | Owner definition | Relay Network primary community | One of exactly three primary communities. |
| `FAC_WORK_004` | Owner definition | The Works primary community | One of exactly three primary communities. |
| `FAC_MED_003` | Legacy integrated-service trace | Medical service unit within Common Ground | Not a community, independent faction, leader, territory, or separate diplomacy/reputation track. |
| `FAC_SEC_005` | Legacy integrated-role trace | Watch/security duties distributed within communities | Not an independent security faction or military community. |
| `FAC_FIELD_006` | Legacy integrated-work trace | Food-production work associated with The Works and local partners | Not an independent agricultural community or territory. |

The authoritative roster and role-boundary descriptions are in `FACTION_DOSSIERS.md` §§3–9 and its closing identity rules. The three primary IDs are repeated as the only community identities in `GDD.md` §11 and the content roster. The faction-simulation design document uses community ownership and does not introduce additional FAC tokens.

## 2. Occurrence/use-site classification by file

The following ranges enumerate every selected FAC-token-bearing line found in the ten inspected documents. Each occurrence on a listed line is classified by the role below; repeated references do not create additional definitions.

| File | Exact lines | Role |
|---|---:|---|
| `FACTION_DOSSIERS.md` | 53–55 | Owner roster definitions for the three primary communities. |
| `FACTION_DOSSIERS.md` | 63–65 | Owner-side legacy service/work-role trace definitions and boundary statements. |
| `FACTION_DOSSIERS.md` | 71, 113, 155, 197, 239, 281 | Owner section headings; first three community dossiers and three integrated service/work-role dossiers. |
| `FACTION_DOSSIERS.md` | 418–419 | Owner-side recap of primary definitions and legacy trace disposition. |
| `FACTION_DOSSIERS.md` | 557–561 | Closing owner roster and explicit non-faction boundary statement. |
| `CHARACTER_BIBLE.md` | 234, 242, 250, 258, 266, 274 | Character roster's faction/role association fields; references resolve to the three community identities or the three integrated role traces, not six factions. |
| `CHARACTER_BIBLE.md` | 548, 560, 572, 584, 596, 608 | Character profile role/membership references; the last three explicitly retain legacy role-trace semantics. |
| `MAIN_NARRATIVE_OUTLINE.md` | 357–359 | Narrative consumer references to the three primary communities. |
| `MAIN_NARRATIVE_OUTLINE.md` | 363–365 | Narrative consumer references to integrated medical, watch/security, and food-production services. |
| `MAIN_QUEST_CATALOG.md` | 178 | Quest cross-reference to the three primary communities and their service-role boundary. |
| `MAIN_QUEST_CATALOG.md` | 196 | Quest consumer reference to Relay Network as a possible logistics/communication design family; Proposed context, not a new definition. |
| `MAIN_QUEST_CATALOG.md` | 232 | Quest consumer reference to the Common Ground medical service; `FAC_MED_003` explicitly a legacy trace only. |
| `MAIN_QUEST_CATALOG.md` | 250 | Quest consumer reference to The Works. |
| `MAIN_QUEST_CATALOG.md` | 266, 268 | Quest scenario/consumer references to The Works food-production unit; `FAC_FIELD_006` is trace-only. |
| `MAIN_QUEST_CATALOG.md` | 526–530 | Quest-catalog closing roster summary and explicit legacy-role non-faction rule. |
| `FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md` | 22–23 | Content-roster crosswalk: three primary community definitions versus three legacy service/work-role trace IDs. |
| `GDD.md` | 510–512 | GDD-level primary-community references; no legacy role is promoted to a faction. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 47, 2562, 3065 | Integration-review summary references to the three primary communities and/or legacy role boundary. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 567, 2589, 2658, 2779, 2806 | Historical audit/correction records and owner-consumer reconciliation evidence. These are review/history occurrences, not new content definitions. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | 1155–1158, 1544 | Progress/recovery summary and correction history; references preserve the same three-community/legacy-role distinction. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | 6956 | Historical checkpoint record; audit history only, not an additional live roster. |

## 3. Negative and boundary findings

- `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md` contains no selected FAC-token occurrence in its current text; this is not evidence of a missing owner because it describes community simulation by system and role rather than repeating the IDs.
- `NARRATIVE_CONTENT_BIBLE.md` contains no selected FAC-token occurrence in its current text; it does not add a competing faction namespace.
- No occurrence in this tranche supports a fourth, fifth, or sixth primary faction.
- No relationship, event, rumor, asset, or world-instance identifier is created by the FAC family.
- All six IDs remain Proposed/working-design references to the extent stated by their owner documents; this classification does not approve them as Canon.

## 4. Coverage boundary and next work

This is a targeted namespace tranche, not a complete repository scan. It covers ten named Markdown files and only the selected FAC token grammar. It does not classify FAC occurrences in every current Markdown/JSON blob, nor any CHR, VEH, CROP, ANM, RCP, narrative, governance, QA, dialogue, or dotted-ID family. It also does not close exhaustive numbered-section endpoint reconciliation or independent review.

Next semantic tranche: classify the CHR person-identity family against `CHARACTER_BIBLE.md` and its narrative/quest consumer documents, keeping character identity distinct from community membership, role, dialogue identity, and runtime instance identity.
