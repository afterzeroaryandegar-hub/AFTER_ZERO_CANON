# AFTER ZERO — Claude Code Web Independent W7.5 Review Handoff

- Purpose: obtain a genuinely separate, read-only review of the current GDD documentation closeout.
- Repository: `afterzeroaryandegar-hub/AFTER_ZERO_CANON`
- Required branch: `docs/documentation-organization-2026-12-29`
- Baseline HEAD at handoff creation: `17181d80a75a54a02809408531b806a4505a08a9`
- Authority: `GDD.md`, `DECISIONS.md`, `MVP.md`; W7 acceptance evidence: `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md`, `FULL_GAME_DESIGN_COMPLETION_AUDIT.md`, `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md`, and `OPEN_QUESTIONS.md`.
- Scope: documentation-only review. Do not implement the game or run product/runtime tests.

## Instructions to the independent reviewer

Act as an independent documentation assurance reviewer. You are not the author of the current W7.5 work. Review the repository at the exact baseline commit above (or explicitly record the actual HEAD if it differs). Do not modify, create, delete, format, or commit any repository files. Do not accept the prior assistant's completion claims without independently checking the source evidence.

### Hard constraints

1. Read-only review. No edits, commits, branch changes, generated files, or automated "fixes".
2. Preserve authority boundaries: GDD and DECISIONS are product authority; MVP.md controls MVP scope. Proposed material must remain Proposed.
3. Do not reinterpret an occurrence of an ID as a definition merely because it appears in prose, examples, historical logs, aliases, sentinels, test-local handles, or JSON property names.
4. Do not treat the existing Python checker as a whole-repository semantic validator. Its documented scope is 18 Markdown inputs and four Proposed JSON exports.
5. Do not run Godot, GDScript, gameplay, simulation, balance, geometry, save/load, playtest, benchmark, or production-readiness tests. Those are explicitly outside this closeout.
6. If the checkout cannot be pinned to the baseline commit, stop and report the exact observed HEAD and limitation. Do not silently review a moving branch.

## Review gate A — stable-ID occurrence/use-site classification

Inspect all current root Markdown files and all four Proposed JSON exports at the pinned commit. Confirm the exact inventory from the Git tree; the expected snapshot is 63 Markdown files and four Proposed JSON exports (plus the checker and workflow).

Assess whether `STABLE_ID_OCCURRENCE_AND_USE_SITE_LEDGER.md` provides a complete semantic classification for every stable-ID occurrence. It currently describes itself as an owner/consumer/alias/sentinel reference index, not a per-line transcript. Therefore, do not award PASS merely because the family owners and principal consumers are documented.

For each ID family and each occurrence class, determine whether the occurrence can be resolved to:
- canonical owner and active roster definition;
- consumer/reference use;
- alias/merged/retired identity;
- sentinel or example-only value;
- historical checkpoint/log;
- test-local or QA-local handle;
- schema/property text that is not an ID;
- unresolved or ambiguous occurrence.

Record exact file path, line number (or JSON path), literal token, classification, canonical owner/target, and evidence. Flag unresolved, conflicting, or apparently orphaned occurrences. Check for IDs introduced only in consumers, duplicate definitions, stale aliases, incorrect active counts, and accidental promotion of Proposed IDs. If exhaustive coverage cannot be proven, return DEFERRED rather than PASS.

## Review gate B — numbered-section endpoint reconciliation

Inspect every current Markdown document and reconcile all explicit numbered-section references, including references written as `GDD §...`, `§...`, `§§...`, named-document section references, and internal Markdown links that target headings/anchors.

For each reference, record source file and line, referenced document, requested section/anchor, whether the endpoint exists in the current version, and whether the target is semantically appropriate (not merely a matching number). Distinguish historical references that are intentionally historical from live normative references. Check duplicate or ambiguous section numbers, renumbered sections, stale references, malformed anchors, and links that resolve to the wrong section.

The known navigation-link spot-check totals (README 57/57, GDD Reading Summary 5/5, Open Questions 19/19, Roadmap 1/1) are not proof of exhaustive endpoint correctness. The historic W7.1 count of 464 endpoints applies only to its original 56-file snapshot and must not be generalized to the current inventory.

If full semantic endpoint reconciliation is not completed, return DEFERRED and enumerate exactly what remains.

## Review gate C — static documentation checker evidence

Independently inspect `validate_gdd_content_crosswalks.py`, its workflow, its input scope, and the latest workflow run attached to the pinned HEAD. Verify:
- exact commit SHA tested;
- workflow/run/job identifiers and status;
- command executed and exit status;
- actual files and crosswalks covered;
- limitations and any known false-positive/false-negative boundaries.

The latest reported evidence before this handoff is Actions run `53265124756`, job `164952726648`, on HEAD `17181d80a75a54a02809408531b806a4505a08a9`, command `python validate_gdd_content_crosswalks.py`, result success. Verify it from GitHub rather than relying on this statement. A PASS here is only a focused static crosswalk PASS, not a whole-GDD or gameplay test.

## Required output

Return a concise but evidence-rich report with:

1. **Reviewed snapshot:** repository, branch, exact HEAD, inventory counts, and whether the checkout was pinned.
2. **Gate verdicts:** A, B, and C separately marked PASS / FAIL / DEFERRED.
3. **Evidence table:** each material finding with file path, line or JSON path, exact identifier/reference, classification, and rationale.
4. **Blocking findings:** every unresolved or contradictory item, with exact location and a recommended documentation-only resolution. Do not make the changes.
5. **Non-blocking observations:** clearly separated from gate blockers.
6. **Overall W7.5 conclusion:** PASS only if A, B, and C all meet their stated criteria and the evidence is independently reproducible; otherwise FAIL or DEFERRED. Explain precisely why.
7. **Coverage-score recommendation:** state whether the existing 99/100 score should remain. Do not recommend 100/100 based on the checker alone, file counts, or a partial sample.
8. **Reviewer independence statement:** identify the reviewing model/tool and state that no repository changes were made.

Do not edit the repository. Return the report in the Claude session for the project owner to review. The project owner/maintainer will decide whether any follow-up documentation changes are accepted.
