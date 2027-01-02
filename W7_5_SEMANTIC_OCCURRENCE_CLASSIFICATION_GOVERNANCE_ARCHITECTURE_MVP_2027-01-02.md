# W7.5 — Semantic Stable-ID Occurrence Classification: Governance, Architecture and MVP Acceptance

- Date: 2027-01-02
- Immutable baseline HEAD: `43d1df1f5dfc304c550846a78aeb8f67f99f3ba8`
- Scope: bounded classification of `D-*`, `G-*`, `O-*`, `TA-*`, and `MVP-AT-*` owner/use-site references in the named authority, architecture, acceptance, QA, and integration-review documents.
- Status: **PARTIAL — governance/architecture/acceptance tranche; W7.5 remains OPEN.**

## 1. Canonical owners and semantics

| Family | Owner | Classification / disposition |
|---|---|---|
| `D-*` | `DECISIONS.md` | Product, MVP, and technology decision records. D-001–D-014 are not a continuous sequence: D-012 and D-013 are separately scoped MVP/technology approvals, D-014 is the fictional-city decision. Preserve the intentional gap; never renumber. |
| `G-*` | `DECISIONS.md` | Governance authority records G-001–G-006. G-006 authorizes autonomous documentation drafting/reconciliation but does not approve Proposed content, change Canon, expand MVP, or authorize implementation. |
| `O-*` | `DECISIONS.md` with open-question consumer `OPEN_QUESTIONS.md` | O-002 and O-003 are unresolved operational/production-evidence decisions. W7 lines 2009–2025 explicitly treat them as not withholding a GDD design-coverage point. |
| `TA-*` | `TECHNICAL_ARCHITECTURE.md` | Ten P0/MVP technical architecture decision labels (TA-001–TA-010), not runtime object IDs, gameplay content IDs, or save-schema versions. Their status is technical architecture baseline and scope-limited to MVP/P0. |
| `MVP-AT-*` | `MVP_ACCEPTANCE_TEST_TRACEABILITY.md` | Ten acceptance criteria (MVP-AT-01–10). Design state is Planned and execution status Not Run. References in QA and implementation planning do not constitute test execution or a pass. |

## 2. Owner-side occurrence index

| File | Exact lines | Semantic role |
|---|---:|---|
| `DECISIONS.md` | 8–19, 24–28, 33, 40, 47–48, 64 | Owner definitions for D-001–D-014 (with intentional numbering gaps), G-001–G-006, and O-002/O-003. |
| `TECHNICAL_ARCHITECTURE.md` | 25–34 | Owner definitions for TA-001–TA-010. Line 6 is a consumer reference to D-013, not a second definition. |
| `MVP_ACCEPTANCE_TEST_TRACEABILITY.md` | 24–33, 39, 91 | Owner acceptance matrix for MVP-AT-01–10; supporting subtest labels remain test-design IDs, not proof that test scripts exist. |
| `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md` | 287–417 | QA procedure/use-site definitions for MVP-AT-01–10; these mirror the acceptance owner and do not change execution state. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 31, 36–40, 87, 1841, 2009–2025, 2589, 2611, 2636, 2757, 2894, 2971–2975 | Integration/authority consumers and explicit scope checks. Historical review entries remain review evidence, not new owner records. |
| `OPEN_QUESTIONS.md` | 71, 79 | Consumer references to D-014 and D-013; no independent decision definitions. |

## 3. Cross-document semantic findings

1. `DECISIONS.md` remains the sole approval/governance register. Decision references in GDD, MVP, W7, and specialist documents do not create new decision records.
2. D-012 approves the MVP product scope; D-013 separately selects Godot 4.8 Stable, Compatibility Renderer, and GDScript for Windows PC MVP/P0. The technology choice does not expand product scope.
3. D-014 establishes the compact fictional-city constraint. Its references in Open Questions and W7 are consumers; the prior geography-unknown wording was already reconciled.
4. G-006 is a process authorization only. It cannot be interpreted as blanket Canon approval or permission to implement.
5. O-002 (tooling/orchestration choice) and O-003 (target-hardware benchmark evidence) remain Open. The latter requires later production validation; neither is silently converted to a design decision.
6. TA-001–TA-010 are architecture decision labels. Their presence in plans or W7 does not prove a Godot project, scripts, saves, performance, or runtime behavior exist.
7. MVP-AT-01–10 are acceptance requirements with Planned / Not Run status. Test procedures and traceability are documentation; they are not execution evidence.

## 4. Limits and unresolved audit work

- This report classifies only the listed families and selected named documents. It is not a per-line transcript of every occurrence across the repository.
- Historical progress-log occurrences and references in all remaining documents still require classification against the exact immutable snapshot.
- QA-FT labels and other local test namespaces are deliberately excluded from this tranche.
- Dotted content namespaces, remaining world/building/vehicle/agriculture/recipe families, exhaustive current numbered-section endpoint reconciliation, and independent reviewer conclusion remain open.
- Do not infer a test pass from MVP-AT or TA references. No Godot/GDScript/runtime tests or implementation were performed.

**Disposition:** this tranche adds traceable semantic evidence only. W7.5 remains OPEN and documented design coverage remains **99/100**.
