# AFTER ZERO — W7.5 Current-Inventory Lexical ID Discovery Snapshot

- Snapshot branch: `docs/documentation-organization-2026-12-29`
- Snapshot HEAD: `878c72fba8876eef249436978f190a0475f6a52c`
- Recursive tree SHA: `80b47d7ada9690ca50f96b757fbf5529b2430032`
- Inventory scanned: 64 Markdown files + 4 Proposed JSON exports = 68 files.
- Additional repository blobs at this snapshot: `validate_gdd_content_crosswalks.py` and `.github/workflows/gdd-static-crosswalk-validation.yml`; these are not Markdown/JSON content sources and were not included in this lexical content scan.
- Result: 4,021 matches across the selected lexical patterns; 53 of the 68 scanned files contained at least one match. The new Claude handoff file contained zero matches under these selected patterns.
- Status: **discovery evidence only — not a semantic occurrence ledger, not a closure certificate.**

## 1. Method

The recursive Git tree was read at the exact snapshot above. Every Markdown and JSON blob in that 68-file inventory was fetched by its exact Git blob SHA. The content was scanned line-by-line using these selected namespace/token patterns:

- Compact domain families: `FAC_*`, `CHR_*`, `VEH_*`, `CROP_*`, `ANM_*`, `RCP_*`.
- Narrative/content/governance families: `MQ-##`, `MN-##`, `SQ-###`, `DE-###`, `END-X`, `S01`–`S03`, `T-##`, `TR-###`, `D-###`, `O-###`.
- Architecture and validation namespaces: `TA-###`, `MVP-AT-##`, `QA-FT-*`, `RA-###`.
- Selected dotted definition namespaces: `item.*`, `building.def.*`, `building.graph.*`, `construction.module.def.*`, `construction.module.repair.def.*`, `art.*`, `sfx.*`, `amb.*`, `music.*`, `ui.feedback.*`, `landmark.def.*`, `poi.def.*`, `room.*`, and `level_brief.*`.

The count is a raw match count from these patterns. A match may be a definition, consumer reference, alias, sentinel, example, historical record, local QA label, or a substring that needs owner-specific interpretation. The dotted pattern is a discovery heuristic, not a complete grammar parser.

## 2. What this snapshot establishes

1. The current content inventory is 64 Markdown files and four Proposed JSON exports, not the earlier 62- or 63-Markdown snapshots.
2. A repeatable blob-SHA-based lexical discovery pass has now been run across the complete current Markdown/JSON inventory.
3. The pass identifies a large set of candidate occurrences for semantic classification and can be rerun against a later tree SHA.
4. The existing owner/consumer ledger remains useful as the family-level authority and exception index.

## 3. What it does not establish

- It does not classify every match by exact semantic role, canonical owner, alias target, lifecycle, or historical status.
- It does not prove every stable-ID occurrence is valid, uniquely defined, or correctly referenced.
- It does not scan every possible identifier grammar. Dialogue sample namespaces and other local/property strings require owner-specific grammars and separate treatment.
- It does not reconcile numbered section endpoints or validate semantic appropriateness of citations.
- It does not replace the focused Python checker, independent reviewer, or any product/runtime test.
- It does not authorize Proposed content, Canon changes, MVP expansion, schema changes, or implementation.

## 4. Required next pass

Use this snapshot as the candidate-discovery index. The next semantic pass must classify candidate occurrences by file and line/JSON path into owner definition, consumer reference, alias/merged identity, sentinel/example, historical record, test-local label, schema/property text, or unresolved. Record exact owner/target evidence and preserve unresolved cases. Do not mark W7.5 complete from the 4,021-match count.
