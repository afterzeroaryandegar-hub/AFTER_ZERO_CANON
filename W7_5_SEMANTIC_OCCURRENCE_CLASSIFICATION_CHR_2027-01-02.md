# W7.5 — Semantic Stable-ID Occurrence Classification: CHR_NPC Family

- Date: 2027-01-02
- Baseline commit: `0fdbc94f45e958cd146bb568bb7a39fc99cf5721`
- Scope: targeted `CHR_[A-Z0-9_]+` pass over ten current owner/consumer/audit documents.
- Status: **PARTIAL — one namespace tranche only; W7.5 remains OPEN.**

## 1. Owner and identity rules

`CHARACTER_BIBLE.md` owns the recurring-person roster. It defines exactly seven Proposed recurring person records, `CHR_NPC_001` through `CHR_NPC_007`. These are person identities, not faction IDs, dialogue-node IDs, player-control IDs, world instances, or guarantees that all seven appear in every starting scenario.

The same owner contract explicitly rejects a global `CHR_PLAYER_001` identity for the player avatar: `player_control_id` represents control identity, while `controlled_character_ref` points to the actual person record. It also rejects a parallel `CHR_LEADER_*` family; a leader remains a person with an existing person ID, while leadership/membership/obligations belong to Community/Faction records.

## 2. Occurrence/use-site classification

All selected CHR-token-bearing lines found in the ten inspected documents are listed below. Repeated mentions in audit and recovery files are history/evidence, not new definitions.

| File | Exact lines | Classification |
|---|---:|---|
| `CHARACTER_BIBLE.md` | 451 | Owner namespace rule: `CHR_NPC_###` is restricted to independently owned recurring person records; roster/status are controlled by this Character Bible and Content Roster. |
| `CHARACTER_BIBLE.md` | 452 | Owner negative rule: no global player-avatar `CHR_PLAYER_001`; control identity and controlled-person reference are separate. |
| `CHARACTER_BIBLE.md` | 453 | Owner negative rule: no `CHR_LEADER_*` family; leadership is a role on an existing person/community record. |
| `CHARACTER_BIBLE.md` | 547, 559, 571, 583, 595, 607, 619 | Seven owner definitions: `CHR_NPC_001`–`CHR_NPC_007`, respectively Mara Venn, Elias Rook, Niko Vale, Sera Hale, Tomas Reed, June Mercer, and Rowan Pike. |
| `MAIN_NARRATIVE_OUTLINE.md` | 330–335 | Narrative consumer role assignments. `ROLE-01`–`ROLE-06` are local narrative role labels; the CHR values point to existing people and do not define a second identity family. |
| `MAIN_QUEST_CATALOG.md` | 322 | Quest consumer reference to the three proposed community leaders; references existing person records and does not presume player leadership. |
| `FACTION_DOSSIERS.md` | 420 | Faction consumer note that the three proposed community leaders are person IDs owned by Character Bible. |
| `FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md` | 24 | Content-roster crosswalk: seven Proposed recurring characters; not guaranteed scenario participants. |
| `NARRATIVE_CONTENT_BIBLE.md` | 343 | Narrative identity-boundary rule: person IDs remain in Character Bible; player-control identity remains separate. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 2472, 2561, 2891, 3066 | Integration-review references to Proposed roster, owner and scenario-presence boundary. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 2490, 2585, 2589, 2779 | Historical cross-document identity/namespace audit evidence; no new CHR definition. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | 1232, 1286 | Historical quest/faction reconciliation references to existing leader person IDs. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | 6367, 6645, 6886, 6904, 7103 | Historical audit/checkpoint references to the seven-person roster and owner-scoped CHR namespace. |

## 3. Negative and boundary findings

- `GDD.md` and `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` contain no selected CHR token in the inspected snapshot; neither introduces a competing CHR family.
- `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md` was not part of this ten-file CHR tranche; its lack of a CHR mention is not asserted here.
- No player-avatar global CHR ID, leader-specific CHR family, or dialogue-node identity is approved by this evidence.
- The seven person records remain Proposed; this report does not promote them to Canon or guarantee scenario participation.

## 4. Coverage boundary and next work

This is a targeted namespace tranche, not a complete repository semantic transcript. It covers ten named Markdown files and the `CHR_[A-Z0-9_]+` grammar only. It does not classify other ID families, all remaining Markdown/JSON files, or exhaustive section endpoints. W7.5 remains OPEN.

Next semantic tranche: classify `VEH_*`, `CROP_*`, `ANM_*`, and `RCP_*` against their owning specialist documents and actual consumers, preserving the distinction between reusable definitions and world/runtime instances.
