# AFTER ZERO — MVP 0.1 Acceptance Test Traceability

- Version: 1.0
- Status: **TEST DESIGN / TRACEABILITY — PROPOSED UNTIL IMPLEMENTED**
- Authority: `MVP.md`, `TECHNICAL_ARCHITECTURE.md`, `MVP_IMPLEMENTATION_EXECUTION_PLAN.md`, `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md`
- Purpose: connect every approved MVP acceptance criterion to its implementation ownership, test level, dependencies and required evidence.
- This document creates no new gameplay requirement and does not claim any test has run or passed.

## 1. Test-design state and execution-status semantics

The design state and execution evidence are separate:

- **Design state — Planned:** the test case, setup, expected result and evidence requirements are specified. This does not mean test code exists or has run.
- **Execution status:** use exactly the QA vocabulary in `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md`: **Not Run**, **Blocked**, **In Progress**, **Pass**, **Fail**, **Not Applicable** or **Superseded**.
- **Implementation evidence:** when test code exists, record its exact Game repository path and commit. Implementation alone does not change execution status to Pass.
- **Pass/Fail:** use the QA terms `Pass` and `Fail`, not `Passed` or `Failed`. A blocked test uses `Blocked`; a planned but unexecuted test uses `Not Run`.

All MVP acceptance cases below have design state **Planned** and execution status **Not Run**. Existing P0 tests remain separately scoped and do not count as MVP acceptance passes.

## 2. Acceptance traceability matrix

| MVP criterion | Acceptance case | Planned implementation owner | Required test level | Dependencies | Required evidence |
|---|---|---|---|---|---|
| 1. Start and complete a session | MVP-AT-01 | Main / SessionController / WorldRoot / UIRoot | Headless lifecycle integration + offline end-to-end | P1–P4 integrated | Build commit, offline launch, session start/end output, logs |
| 2. Controllable movement and readable camera | MVP-AT-02 | Player movement controller / CameraRig / World collision | Unit or focused scene test + target-machine play test | P0 foundation preserved | Direction/collision assertions, camera behavior observations, build/machine |
| 3. Building entry and scavenging | MVP-AT-03 | Interaction contract / World interactables / doors / containers / Inventory | Unit + scene integration | P1.1 and P1.2 | Entry/exit route, prompt/eligibility results, one-time item grant, invalid-interaction result |
| 4. Items recorded and consumable | MVP-AT-04 | Item definitions / Inventory / consumption transaction / Survival | Unit + transaction integration | P1.2 and P1.3 | Before/after quantities and needs, success/failure transaction output |
| 5. Zombie detects, pursues and damages player | MVP-AT-05 | Zombie controller / perception / navigation / authoritative damage and Health | Deterministic AI integration + scene test | P3.1 and P3.2 | Detection stimulus, last-known-location behavior, valid contact/damage log, no wall vision |
| 6. Combat, stealth and escape are viable | MVP-AT-06 | Combat/defense interaction / Zombie perception / Player movement and route graph | Encounter integration + structured play test | P3.3 and P3.4 | One repeatable successful route for each response; no forced combat |
| 7. Hunger and Thirst have understandable effects | MVP-AT-07 | Survival needs / SessionClock / consumption | Unit + deterministic time integration | P1.2 and P1.3 | Time-step inputs, before/after values, pause/rest clock assertions |
| 8. Player can return to Safehouse and rest | MVP-AT-08 | Safehouse interactable / SessionController / SessionClock | Scene integration + time test | P1.1 and P1.3 | Valid/invalid interaction, clock delta, return-to-play state |
| 9. Save/Load reliably preserves session | MVP-AT-09 | SaveCoordinator / MVP save schema / state owners | Unit + integration + failure injection | P2.1–P2.3; P1 state stable | Round-trip comparison, corruption/fallback output, unknown-version rejection, no partial mutation |
| 10. Vertical slice demonstrates value | MVP-AT-10 | Product Owner review; QA evidence pack | Structured human review | P4 playable loop and P5 evidence | Reviewer, build, play duration, observations, blockers and explicit disposition |

**Naming note:** owner labels above describe logical responsibilities, not pre-existing source filenames or approved class names. Implementation must preserve the ownership boundary while choosing concrete typed GDScript names.

## 3. Required transaction and persistence subtests

These subtests support MVP-AT-03, 04, 07, 08 and 09. They are test-design IDs, not claims of existing test scripts.

| Test ID | Invariant | Minimum assertion |
|---|---|---|
| MVP-TX-01 | Pickup commits once | Repeating the same committed pickup cannot duplicate an item; source container and Inventory agree |
| MVP-TX-02 | Failed pickup is non-mutating | Invalid range/eligibility or missing item leaves both source and Inventory unchanged |
| MVP-TX-03 | Consumption commits once | One successful consume applies one effect and decrements one item exactly once |
| MVP-TX-04 | Failed consumption rolls back | Failed validation/effect leaves item quantity and needs unchanged |
| MVP-TIME-01 | One authoritative clock | Hunger, Thirst and rest use the same SessionClock; no parallel subsystem clock advances |
| MVP-TIME-02 | Pause is stable | Paused/focus-loss state does not advance gameplay time |
| MVP-SAVE-01 | Round-trip integrity | All approved MVP fields match after save/load |
| MVP-SAVE-02 | Newest-generation recovery | Damaged newest generation falls back to the prior valid generation without deleting it first |
| MVP-SAVE-03 | Validate before apply | Invalid snapshot never partially mutates the active session |
| MVP-SAVE-04 | Unknown versions fail closed | Unsupported schema/content version is rejected with a useful diagnostic |
| MVP-SAVE-05 | No duplicate grants after restore | Repeated load does not duplicate container contents or inventory items |
| MVP-REG-01 | P0 regression | Existing P0 headless, lifecycle and Player-isolation tests remain passing on the changed build |

## 4. Identity and catalog validation tests

These are required before persistent authored content is locked. They are not MVP gameplay acceptance criteria unless the selected MVP content depends on them.

| Test ID | Invariant | Minimum assertion |
|---|---|---|
| CONTENT-ID-01 | ID grammar | Every ID matches the exact registered grammar and owner scope for its namespace; global `item.*` IDs use lowercase dotted tokens, while owner-scoped families (for example `MQ-*`, `SQ-*`, `DE-*`, `CHR_NPC_*`, `FAC_*`, `VEH_*`, `CROP_*`, `ANM_*` and `RCP_*`) use their declared owner-specific grammar; never apply the global grammar universally or normalize malformed IDs silently |
| CONTENT-ID-02 | Definition uniqueness | Duplicate global definition IDs fail validation |
| CONTENT-ID-03 | Local-key uniqueness | Duplicate floor/room/portal/fixture keys fail within the same building definition/version |
| CONTENT-ID-04 | Reference integrity | Every required definition and portal endpoint resolves exactly once |
| CONTENT-ID-05 | Placement uniqueness | Building/landmark/POI placement keys are unique within a world |
| CONTENT-ID-06 | Stable identity | Reordering nodes, arrays or display labels does not change persistent identity |
| CONTENT-ID-07 | No unsafe auto-remap | Missing/retired required content is reported; validator never substitutes a similar ID |
| CONTENT-ID-08 | Version separation | Save schema, content definition, catalog and world-generation versions are not conflated |

The validator must be read-only. It reports file/entry, offending value, referenced target and rule ID. It must not rewrite catalog entries or silently normalize IDs.

## 5. Execution and evidence rules

For each test run, record:
- test ID and requirement;
- execution status (Not Run / Blocked / In Progress / Pass / Fail / Not Applicable / Superseded), using the exact QA vocabulary;
- exact Game repository commit and build/package identifier;
- Godot version and renderer;
- machine specification and operating system;
- steps/fixture/seed and expected result;
- actual output and logs/artifacts;
- known limitations and reviewer.

Do not mark a test Passed because its implementation plan exists, its script was committed, or another test at a different level passed. A P0 smoke test only satisfies its explicitly scoped P0 assertion.

For target-machine performance, record at least three comparable integrated-MVP runs, resolution, renderer, VSync/FPS cap, warm-up/capture duration, average FPS, frame-time percentiles, memory, process/physics time, render counters and route/scene conditions. The 40 FPS minimum and 50 FPS preferred targets remain goals, not assumed outcomes.

## 6. Current status and exit gate

- MVP-AT-01 through MVP-AT-10: design state **Planned**; execution status **Not Run**.
- MVP-TX and MVP-SAVE subtests: design state **Planned**; execution status **Not Run**.
- CONTENT-ID validator tests: design state **Planned**; execution status **Not Run**; validator implementation is outstanding.
- Existing P0 lifecycle, Player-isolation, architecture and blockout benchmark evidence remains P0-only.
- MVP 0.1 remains **NOT IMPLEMENTED** until the integrated build passes the approved acceptance cases and the Product Owner reviews the evidence.

This register is ready to guide implementation and QA. It is not an acceptance report.
