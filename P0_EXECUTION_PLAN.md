# AFTER ZERO — P0 Execution Plan

- Date: 2026-12-28
- Status: **Technical execution baseline**
- Scope: P0 — Foundation only
- Product baseline: MVP 0.1 (D-012)
- Technology baseline: D-013 — Godot 4.8 Stable, Compatibility Renderer, GDScript
- Architecture baseline: TECHNICAL_ARCHITECTURE.md
- Target machine: Windows 10 Pro, Intel Core i3-1005G1, 4 GB RAM, Intel UHD Graphics, 1366×768
- **Document-creation boundary:** this plan did not claim implementation or test completion when first authored. Its later sections (§§3–15) now record the completed P0 implementation and validation evidence; the current P0 Foundation verdict is COMPLETE for the defined scope. This does not claim MVP 0.1 completion.

## 1. Purpose and boundary

P0 establishes a small, reproducible Godot project foundation and proves that the approved technology and core scene composition can run on the target machine.

P0 is **not** the full MVP implementation. It must not pull the following gameplay systems forward into the foundation phase: full survival rules, inventory gameplay, zombie AI/combat, full interaction content, or production Save/Load. P0 may define their interfaces and dependencies, but implementation belongs to the later roadmap stages.

P0 deliverable: a cleanly reproducible Godot project that opens and runs a small 3D neighborhood test scene, presents the approved elevated-oblique camera, and allows a placeholder player body to move and collide in the test space. It must include a lightweight automated startup/parse check and a documented target-machine performance measurement protocol. Placeholder geometry is technical blockout only, not the final art direction.

No project/repository is to be created until the Product Owner identifies or authorizes the code-repository destination. The Canon repository remains documentation-only.

## 2. Scope guardrails

### Included in P0
- Godot project bootstrap and reproducible project settings.
- Main composition root and explicit ownership/lifecycle.
- Small authored 3D test neighborhood with static collision.
- Placeholder CharacterBody3D movement and elevated-oblique camera proof.
- Input actions required by the test scene.
- Typed GDScript conventions and module boundaries.
- Lightweight smoke validation and evidence capture.
- Performance test protocol suitable for the target laptop.
- Interface and dependency notes for later MVP systems.

### Excluded from P0 implementation
- Health, Hunger, Thirst, injury, death, consumption, and rest rules.
- Production inventory, item catalog, scavenging, loot economy.
- Zombie perception, navigation, state machine, combat, stealth, and escape gameplay.
- Full doors/containers/Safehouse interactions.
- Production save slots, generation recovery, migrations, and complete restore.
- HUD, inventory UI, pause menu, audio content, final character/environment art.
- Procedural generation, streaming, multiplayer, online services, paid APIs, or Android support.

## 3. Dependency-ordered work packages

Each task should be small enough to implement and review independently. A task is complete only when its acceptance criteria and evidence are recorded.

### P0-00 — Code repository destination
**Depends on:** none  
**Status:** COMPLETE — `afterzeroaryandegar-hub/AFTER_ZERO_GAME` confirmed as the private game-code repository on `main`; write access verified.

- Confirm an existing code repository or explicitly authorize creation of a new one.
- Confirm the intended owner/name and visibility if a new repository is requested.
- Keep the Canon repository separate from game source.

**Acceptance**
- One explicit repository URL and target branch are recorded.
- The repository is confirmed as the game-code destination.
- No source files are written to the Canon repository.

### P0-01 — Project bootstrap
**Depends on:** P0-00  
**Status:** COMPLETE — clean clone at `e58125b58e1e24b6d49d07d97133f0fb14b28246` passed Godot 4.8 headless editor import/parse and main-scene startup checks (exit code 0); Compatibility renderer and main-scene resolution are confirmed by the committed project configuration and successful startup.

- Create the Godot 4.8 project in the approved code repository.
- Set Compatibility renderer and Windows PC project defaults.
- Configure the initial main scene and conservative display settings.
- Add only directories needed by the first real files; do not create empty scaffolding.
- Record the exact Godot version and project configuration.

**Acceptance**
- A clean checkout opens in Godot 4.8 Stable without missing-resource or parse errors.
- Renderer is Compatibility.
- Main scene path resolves.
- No external runtime dependency, network service, or paid tool is required.

### P0-02 — Main composition root and lifecycle
**Depends on:** P0-01  
**Status:** COMPLETE — headless startup, interactive scene launch, and the focused Godot 4.8 headless lifecycle test are confirmed. The test passed session activation, idempotent begin, Main exit teardown, and idempotent end on the target Windows machine; exact evidence is recorded in Section 13.

Target tree:

```text
Main (Node)
├── SessionController (Node)
├── WorldRoot (Node3D)
├── ActorRoot (Node3D)
├── UIRoot (CanvasLayer)
└── SaveCoordinator (Node)
```

- Main owns composition and session lifetime.
- WorldRoot owns the active neighborhood instance.
- ActorRoot owns runtime actors.
- UIRoot owns presentation only.
- SaveCoordinator is a future persistence boundary; do not implement production saving in P0.
- Pass dependencies through explicit setup methods, exported references, or typed signals.
- No Autoload or global EventBus in the initial project.

**Acceptance**
- Main starts and tears down the test session deterministically.
- Child scenes do not rely on arbitrary parent/sibling paths.
- No gameplay rule is placed in UI or composition-root code.
- No unnecessary singleton/global state exists.

### P0-03 — Authored neighborhood test space
**Depends on:** P0-01, P0-02  
**Status:** COMPLETE — compact authored blockout is mounted under WorldRoot; the Product Owner reported a successful interactive check confirming the player collides with building geometry and does not pass through it.

- Build one compact, connected 3D blockout scene.
- Use simple static collision geometry and clear walkable routes.
- Keep the test scene deliberately small to reduce editor/runtime memory pressure.
- Do not implement streaming, procedural generation, building interiors, or world simulation.
- Navigation baking is deferred until the zombie navigation task requires it.

**Acceptance**
- The neighborhood scene instantiates under WorldRoot.
- Static geometry has collision where required.
- The player cannot pass through blocking geometry or fall through the test floor.
- Scene complexity remains bounded and inspectable.

### P0-04 — Player movement and camera proof
**Depends on:** P0-02, P0-03  
**Status:** COMPLETE — the Product Owner confirmed in an interactive run that the player is visible, responds to WASD, and is followed by the elevated-oblique camera with the intended angled view. Building collision is separately confirmed under P0-03.

Target Player scene:

```text
Player (CharacterBody3D)
├── CollisionShape3D
├── VisualRoot (Node3D)
├── MovementController (Node)
└── CameraRig (Node3D)
    └── Camera3D
```

- Use a temporary primitive visual and simple collision shape.
- Implement camera-relative horizontal movement using typed GDScript.
- Rotate the visual toward movement/action direction without rotating the camera around the player.
- Use an elevated-oblique Camera3D baseline with tunable distance, elevation, smoothing, and projection.
- Keep projection/framing parameters configurable so perspective and orthogonal presentation can be compared without restructuring Player.
- Do not treat placeholder geometry as final art.

**Acceptance**
- Movement is controllable with the configured input map.
- Camera framing keeps the player and nearby navigation space readable.
- Player collision behaves consistently against the test blockout.
- No camera or player behavior depends on a specific arbitrary parent path.
- Visual identity remains elevated third-person oblique; no first-person or over-the-shoulder substitution.

### P0-05 — Input and project configuration
**Depends on:** P0-01  
**Status:** COMPLETE — the four configured WASD movement actions were confirmed working in the interactive run; the 1280×720 window defaults remain configured.

- Define only the actions required by the foundation test (movement, optional camera zoom, and exit/pause test action if needed).
- Keep input action names stable and documented.
- Use conservative window/render settings appropriate to the target hardware.
- Do not add remapping UI in P0.

**Acceptance**
- Input actions are present in project settings and work in the test scene.
- No unrelated or unused actions are added.
- Default run resolution and window behavior are documented.

### P0-06 — Typed code and module contracts
**Depends on:** P0-02 through P0-05  
**Status:** COMPLETE — all current P0 GDScript files, scenes, project settings, and architecture contracts received a static source audit. Typed declarations, module ownership, dependency direction, and P0 scope boundaries were reviewed; the audit record is `docs/P0_CODE_REVIEW.md` in AFTER_ZERO_GAME. A separate standalone Player scene runtime test was added and passed on the target laptop; evidence and final Reality Review are recorded in Sections 15.

- Use typed GDScript for production scripts, typed signal parameters, and typed collections.
- Prefer composition and shallow scene trees over inheritance hierarchies.
- Keep static definitions separate from mutable runtime state.
- Do not add empty scripts or speculative frameworks.
- Record future contracts without implementing the full systems:
  - Interactable: `can_interact(actor)`, `get_interaction_prompt(actor)`, `interact(actor)`.
  - Player components: movement, health, needs, inventory, and interaction remain separate responsibilities.
  - Zombie: one actor scene with a small state controller in its later implementation stage.
  - Save boundary: systems expose explicit capture/validate/restore data; SaveCoordinator owns file orchestration, not gameplay rules.
  - UI reads state and sends commands; it does not own gameplay rules.

**Acceptance**
- Public methods/signals have explicit types and documented ownership.
- No generic EventBus, ECS, dependency-injection container, or plugin framework is introduced.
- Future systems can be added without reversing dependency direction or moving gameplay rules into UI.

### P0-07 — Lightweight validation harness
**Depends on:** P0-01 through P0-05  
**Status:** COMPLETE — `tools/validate_godot.ps1` passed on a clean clone using Godot `4.8.stable.official.6b1d9928d`; both headless editor import/parse and main-scene startup checks completed with exit code 0. Exact run evidence is recorded below.

- Add a minimal headless project parse/startup check using the installed Godot 4.8 executable.
- Keep checks deterministic and short; do not install a heavy test framework in P0.
- Capture exit code, stdout/stderr, Godot version, and tested commit.
- Add richer unit/integration tests alongside the systems they validate in later phases.

**Acceptance**
- Clean checkout passes the headless parse/startup check.
- Main scene can be launched without script errors.
- The test command and expected output are documented.
- A passing smoke check is not represented as proof of visual quality or FPS.

### P0-08 — Target-machine performance protocol
**Depends on:** P0-03, P0-04, P0-07  
**Status:** COMPLETE for the current P0 blockout benchmark — three 60-second uncapped runs were captured on the target laptop at 1366×768, all on the same commit and with matching viewport. All three runs exceeded the 50 FPS preferred target by a wide margin. This result applies only to the current minimal P0 test scene, not production content or future gameplay loads.

Fixed measurement procedure:
- Test resolution: fullscreen 1366×768; the benchmark records the actual viewport and flags a mismatch.
- Renderer: Compatibility.
- Scene: the current authored P0 neighborhood and player, with no additional content or debug overlays.
- Route: deterministic repeating square movement using the existing WASD actions (one second per side).
- Per run: 10-second warm-up, 2-second camera-settle period, then 60 seconds of measurement.
- Frame pacing for the uncapped headroom diagnostic: VSync disabled and `Engine.max_fps = 0`; this measures available rendering headroom, not final VSync presentation behavior.
- Repetitions: three consecutive runs from the same commit and machine conditions.
- CSV records per-frame delta/frame time, instantaneous FPS, process/physics time monitors, static memory, object count, draw calls, rendered objects/primitives, and player position.
- JSON summary records Godot version, commit, OS/CPU, viewport, renderer, average FPS, average frame time, P99 frame time, P99-derived 1% low estimate, average process/physics time, peak static memory, and average render counters.
- Run with the laptop plugged in, unrelated applications closed, and no user input during measurement. Keep OS power mode and thermal conditions consistent across repetitions.
- Do not infer GPU frame time from CPU/process monitors. GPU utilization and temperature are not currently captured by this lightweight harness.
- Treat 40 FPS as the minimum design target and 50 FPS as preferred, not guaranteed. Evaluate all three runs; do not select only the best run.

**Acceptance**
- Another run can reproduce the same scene, settings, and measurement route.
- Three results include machine, Godot version, commit, renderer, resolution, and measurement method.
- The target is met only if all repeated runs support the claim; report average and worst-run values rather than cherry-picking.
- No performance claim is made before evidence exists.
- Benchmark execution occurs only after the first runnable P0 deliverable exists.
- The 40 FPS minimum and 50 FPS preferred targets are met for the current minimal P0 blockout when all three uncapped runs exceed those thresholds; this is not a guarantee for production content, denser scenes, or final VSync presentation.

### P0-09 — P0 integration and reality review
**Depends on:** P0-01 through P0-08

- Review the clean-checkout path, scene composition, movement/camera proof, smoke test, and benchmark evidence.
- Verify claims against repository files and captured outputs.
- Separate pass/fail findings from deferred items.
- Default to NEEDS WORK when evidence is missing.

**Acceptance**
- P0 checklist is reviewed against the actual implementation.
- Any failure has a named task and corrective action.
- P0 is not marked complete solely because project files exist.

## 4. Later-stage dependency map

**Phase-label clarification:** this table uses the full-product P0–P8 stages defined in `ROADMAP.md`. These labels are distinct from the MVP-specific P1–P5 execution packages in `MVP_IMPLEMENTATION_EXECUTION_PLAN.md`. In the MVP plan, P4 means MVP content/presentation integration and P5 means MVP acceptance/performance; in the full-product roadmap, P4 means Survivor Community, P5 means Legacy & Succession, P6 means Art & Content, P7 means Integration & QA, and P8 means Release. Never infer that full-product community, legacy or release work is part of MVP 0.1 from a matching phase number.

| System / deliverable | Planned stage | P0 responsibility |
|---|---|---|
| Project bootstrap, composition root, player/camera technical proof | P0 | Implement and validate |
| Health, Hunger, Thirst, injury, death, game-time rules | P1 | Define ownership boundaries only |
| Inventory rules, item definitions, scavenging gameplay | P1 / MVP integration | Define data/runtime separation only |
| Persistent neighborhood/interactable state and production Save/Load | P2 | Define stable IDs and persistence boundary only |
| Zombie perception, navigation, state machine, combat/stealth/escape | P3 | Reserve actor ownership and integration point only |
| Survivor community, legacy, advanced world simulation | P4–P5 | Explicitly out of P0 and MVP |
| Final art/content and broad integration/release | P6–P8 | No production content in P0 |

The exact detailed sequence must be reconciled with the approved roadmap as implementation evidence accumulates. This table does not expand the MVP.

## 5. Cross-system contracts to preserve

- **Ownership:** Main composes; SessionController coordinates; WorldRoot and ActorRoot own instances; components own local rules.
- **Dependency direction:** gameplay rules do not depend on UI; UI issues commands and presents state.
- **Communication:** direct typed references/signals for local relationships; no global event bus until a demonstrated cross-scene lifetime requirement exists.
- **Data:** authored Resource definitions are immutable at runtime; mutable state belongs to runtime components/records.
- **Identity:** authored interactables and items receive stable IDs before persistence is implemented.
- **Persistence:** save JSON primitives, validate fully before mutating a live session, and retain a previous known-good generation. Windows rename/recovery behavior requires tests before reliability is claimed.
- **Performance:** profile the actual target machine before adding pools, threads, custom render paths, or broad optimization frameworks.

## 6. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| 4 GB RAM and Intel UHD limit editor/runtime headroom | Slow editor, memory pressure, unstable iteration | Small scenes, low-cost blockout assets, close unrelated apps, avoid heavy editor plugins, validate headless where useful |
| Camera/projection choice affects readability and performance | Rework or poor player navigation | Keep camera parameters configurable; compare only after a runnable scene exists |
| P0 scope expands into all MVP systems | Delayed first deliverable | Enforce phase boundary and later-stage dependency map |
| Save replacement semantics differ on Windows | Save corruption risk | Test generation write/rename/recovery behavior before production reliability claim |
| Code repository destination | Resolved: private `AFTER_ZERO_GAME` repository confirmed and writable | P0-00 complete; source bootstrap may proceed |
| Benchmark target may not be achieved | Visual/performance trade-offs | Measure early with fixed protocol; report actual results, tune within Compatibility renderer |

## 7. P0 completion gate

P0 can be considered complete only when all are evidenced:

1. Approved code repository contains the project and can be cleanly cloned.
2. Godot 4.8 Stable opens the project with Compatibility renderer.
3. Main scene starts and owns the session through the defined composition root.
4. The authored test neighborhood loads with working static collision.
5. Placeholder player movement and elevated-oblique camera are usable and readable.
6. Lightweight headless validation passes on the recorded commit.
7. Target-machine performance is measured and reported honestly, or the unmet measurement is explicitly carried as an open blocker.
8. Reality review confirms the evidence and reports remaining work.

P0 completion does not mean the MVP is complete. MVP acceptance remains governed by MVP.md.

## 8. Specialist instruction sources used

Sequential specialist review in this conversation; no independent agent sessions were spawned.

Repository: https://github.com/msitarzewski/agency-agents  
Revision: `589a1bbd907d7f78dcd80a4a623fc637fedd67ff`

- Studio Producer — `project-management/project-management-studio-producer.md`
- Senior Project Manager — `project-management/project-manager-senior.md`
- Software Architect — `engineering/engineering-software-architect.md`
- Godot Gameplay Scripter — `game-development/godot/godot-gameplay-scripter.md`
- Technical Artist — `game-development/technical-artist.md`
- Reality Checker — `testing/testing-reality-checker.md`

Specialist findings were adapted to AFTER ZERO's Canon, Godot 4.8, MVP boundary, and target hardware. Generic web-stack, multiplayer, C#, Autoload/EventBus, or screenshot instructions from those source files were not adopted where they conflict with the approved project baseline.

## 9. Current status

- Architecture baseline: recorded in TECHNICAL_ARCHITECTURE.md.
- P0 execution plan: defined in this document.
- Project/code repository: `https://github.com/afterzeroaryandegar-hub/AFTER_ZERO_GAME` (private, `main`, write access verified); P0-00 complete.
- Project files: P0-01 bootstrap **COMPLETE** after clean-clone Godot 4.8 headless validation. P0-02 Main composition root and lifecycle **COMPLETE** — startup/interactive launch are confirmed, and `tools/p0_lifecycle_test.gd` passed on the target Windows machine under Godot 4.8; session activation, idempotent begin/end, and Main exit teardown are verified (Section 13). P0-03 authored neighborhood **COMPLETE** based on the Product Owner's interactive confirmation that building collision blocks the player. P0-04 player/camera proof **COMPLETE** based on the Product Owner's confirmation of player visibility, WASD movement, and elevated-oblique camera following. P0-05 input configuration **COMPLETE** based on confirmation that WASD works in the running game. P0-06 typed code and module-contract review **COMPLETE** — static audit is recorded in Game repo `docs/P0_CODE_REVIEW.md` (source audit commit `742f73a45f0b86b936c724c02cb50bb09e043bc8`). The standalone Player scene isolation test subsequently passed on the target laptop (Game `main` at `551545e7a0cd053d4ed2c630cedd757395fd0f3b`).  P0-07 validation harness **COMPLETE** after successful headless import/parse and main-scene startup; the same checks were repeated successfully on Game commit `1ca039c0fec40f53081e837b03e66af332f7798f` using Godot `4.8.stable.official.6b1d9928d` (exit code 0).
- Reality Checker review (sequential handoff; source: `testing/testing-reality-checker.md`, Agency Agents revision `589a1bbd907d7f78dcd80a4a623fc637fedd67ff`; source instructions reviewed at revision `e534cfbd20d3115d5265387f19db7d3b25649421`): **PASS**. The standalone Player scene test passed on the target laptop under Godot 4.8; the review reconciled the repository, clean-clone smoke test, user-reported interactive checks, lifecycle test, source audit, and three-run performance benchmark. No independent visual capture/recording was supplied; this is recorded as a limitation, not a blocker under the approved P0 evidence criteria. Browser-specific screenshot commands in the generic agent instructions do not apply to this Godot project and were not run.
- Godot validation evidence: Godot `4.8.stable.official.6b1d9928d`; tested commit `e58125b58e1e24b6d49d07d97133f0fb14b28246`; clean clone at `C:\\Projects\\AFTER_ZERO\\Game`; headless editor import/parse completed; main-scene startup completed; script output `PASS: headless import/parse and main-scene startup checks completed.`; PowerShell validation exit code `0`.
- Interactive user-reported checks: player/environment visible; WASD movement works; elevated-oblique camera follows the player; building collision blocks movement. No frame-rate or frame-time measurements were collected during this check.
- P0-08 benchmark: **COMPLETE for the current minimal P0 blockout**. Three uncapped 60-second runs were captured on Godot `4.8.stable.official.6b1d9928d`, Compatibility renderer, Windows target laptop (Intel Core i3-1005G1 / Intel UHD), viewport 1366×768, tested Game commit `1ca039c0fec40f53081e837b03e66af332f7798f`. VSync was disabled and `Engine.max_fps = 0` for the diagnostic.
- P0-08 results (runs 1/2/3): average FPS **395.76 / 399.66 / 395.82**; average frame time **2.527 / 2.502 / 2.526 ms**; P99 frame time **3.030 / 2.778 / 3.126 ms**; P99-derived 1% low estimate **330.00 / 360.00 / 319.94 FPS**; average process monitor **5.057 / 5.657 / 4.914 ms**; average physics monitor **1.423 / 1.586 / 1.340 ms**; peak static memory **57.32 MB** in every run. All three JSON summaries reported `resolution_match: true`, approximately 60 seconds measured, and `PASS_DATA_CAPTURED`.
- Aggregate interpretation: mean of the three run-average FPS values is approximately **397.08 FPS**; worst run average is **395.76 FPS**; worst P99 frame time is **3.126 ms**. Both 40 FPS minimum and 50 FPS preferred thresholds are exceeded in all three runs for this blockout only.
- Benchmark limitations remain: P99-derived 1% low is an estimate; no GPU frame-time/utilization, thermal, or power telemetry was captured. The scene is extremely small (about 5.94 average draw calls/render objects and 3,515 average primitives); do not extrapolate this result to production assets or full MVP gameplay.
- P0 completion: **COMPLETE** for the defined Foundation scope after P0-09 Reality Checker PASS. This does not mean MVP 0.1 or later production phases are complete.


## 10. Recorded validation run

- Result: **PASS** (smoke validation only)
- Godot: `4.8.stable.official.6b1d9928d`
- Tested commit: `e58125b58e1e24b6d49d07d97133f0fb14b28246`
- Checkout path: `C:\\Projects\\AFTER_ZERO\\Game`
- Checks: headless editor import/parse; headless main-scene startup
- Output: `PASS: headless import/parse and main-scene startup checks completed.`
- Exit code: `0`
- Limitations: this headless run does not validate interactive behavior, session teardown, visual quality, or frame rate. Interactive movement, camera following, and building collision were separately confirmed by the Product Owner in a manual run.


## 11. Interactive foundation check (Product Owner report)

- Result: **PASS — user-reported interactive check**
- Machine: target Windows 10 laptop (Intel Core i3-1005G1, 4 GB RAM, Intel UHD Graphics, 1366×768 display)
- Game repo commit launched: `e58125b58e1e24b6d49d07d97133f0fb14b28246`
- Confirmed: player and environment visible; WASD movement works; elevated-oblique camera follows the player; player collides with building geometry and does not pass through it.
- Evidence type: direct Product Owner report in conversation; no screenshot, recording, or numeric telemetry supplied.
- Not measured: FPS, frame time/1% lows, CPU/GPU utilization, memory usage, long-session stability, or deterministic session teardown.


## 12. P0 performance benchmark harness

- Game repository files:
  - `scenes/benchmarks/p0_performance_benchmark.tscn`
  - `scripts/benchmarks/p0_performance_benchmark.gd`
  - `tools/run_p0_benchmark.ps1`
- The benchmark is isolated from the normal main scene and does not alter gameplay scripts or project defaults.
- Default launcher behavior: three fullscreen runs at expected viewport 1366×768; current recorded run verified the exact viewport in all three summaries.
- The benchmark script disables VSync and the engine FPS cap for an uncapped headroom diagnostic; the ordinary game project defaults are unchanged.
- Per run: 10 s warm-up, 2 s settle, 60 s capture; automated square movement route.
- Outputs: per-frame CSV and summary JSON in the Godot user data directory. Exact paths are printed by the benchmark.
- Metrics: average FPS, average frame time, P99 frame time, P99-derived 1% low estimate, process/physics time, static memory, object count, draw calls, rendered objects/primitives.
- Recorded evidence (Game commit `1ca039c0fec40f53081e837b03e66af332f7798f`): three 60-second runs at 1366×768, uncapped, produced average FPS of 395.76, 399.66, and 395.82; P99 frame times of 3.030, 2.778, and 3.126 ms; all three summaries confirmed `resolution_match: true`. The 40/50 FPS thresholds pass for the current blockout only.
- Limitations: no GPU frame-time, GPU utilization, thermal, or power telemetry. P99-derived 1% low is an estimate. The blockout's very low render complexity means this measurement must not be generalized to production content.
- Code review handoffs (sequential, not independently spawned): Godot Gameplay Scripter reviewed typed GDScript/scene composition; Technical Artist reviewed performance metrics and budget observability; Reality Checker reviewed the run evidence against P0-08 acceptance. **Historical status at the time of this Section 12 entry:** Full P0 remained NEEDS WORK pending lifecycle verification and full source review. This interim status was subsequently superseded by the evidence and final PASS recorded in Sections 13–15; the current P0 verdict is COMPLETE, not NEEDS WORK.


## 13. Session lifecycle test (target-machine execution)

- Result: **PASS**
- Game repository: `afterzeroaryandegar-hub/AFTER_ZERO_GAME`, branch `main`
- Game commit containing the test: `742f73a` (short SHA as reported by the successful fast-forward pull; the full commit SHA was not included in the terminal output)
- Test: `tools/p0_lifecycle_test.gd`
- Runtime: Godot `4.8.stable.official.6b1d9928d`, headless
- Machine/environment: user's Windows PowerShell environment on the configured target laptop; exact hardware was established in the project environment record.
- Output: `PASS: session activation, idempotent begin, Main exit teardown, and idempotent end.`
- Exit status: PowerShell continued to the prompt without the failure guard firing; the test's PASS output was observed. The terminal excerpt did not explicitly print a numeric exit code.
- Verified behaviors: Session activation after Main enters the SceneTree; repeated `begin_session()` remains active; removing Main from the SceneTree triggers session teardown; repeated `end_session()` is safe.
- Evidence type: direct user-supplied terminal output in the project conversation.
- Scope: this closes the P0-02 lifecycle acceptance item. It does not certify the full source code, P0-06 module contracts, or the complete P0 gate.


## 14. P0 typed source and architecture review

- Result: **PASS — static source audit**
- Game repository reviewed: `afterzeroaryandegar-hub/AFTER_ZERO_GAME`, branch `main`, commit `742f73a45f0b86b936c724c02cb50bb09e043bc8`.
- Review record: `docs/P0_CODE_REVIEW.md` (Game repository).
- Reviewed source set: `project.godot`; all current scripts under `scripts/app`, `scripts/player`, and `scripts/benchmarks`; all authored scenes under `scenes/app`, `scenes/player`, `scenes/world`, and `scenes/benchmarks`; P0 PowerShell/GDScript validation tools; and `docs/ARCHITECTURE_CONTRACTS.md`.
- Specialist handoffs were sequential in this conversation, not independently spawned:
  - Software Architect — source `engineering/engineering-software-architect.md`.
  - Godot Gameplay Scripter — source `game-development/godot/godot-gameplay-scripter.md`.
  - Reality Checker — source `testing/testing-reality-checker.md`.
  - Agency Agents revision: `589a1bbd907d7f78dcd80a4a623fc637fedd67ff`.
- Findings: current scene composition, typed script declarations, module boundaries, dependency direction, and P0 scope guardrails are consistent with the approved technical architecture. No architectural rewrite is indicated by the reviewed source.
- Non-blocking hardening observations: `SessionController.configure()` has no explicit configured-state flag; `CameraRig` assumes its authored Camera3D child exists. Neither is an observed failure in the current authored Main/Player scenes.
- Runtime isolation: the focused test `tools/p0_scene_isolation_test.gd` was added in Game commit `223060671689df6edb9c136d0343d73065b2c0f3` and subsequently **PASSED** on the target laptop under Godot 4.8 headless; the observed output and final reconciliation are recorded in Section 15.
- P0-06 static source audit is complete. P0-09 is **COMPLETE — PASS** after target-machine Player isolation test and final evidence reconciliation (Section 15).


## 15. P0-09 final integration and Reality Checker review

- Result: **PASS — P0 Foundation completion gate satisfied**.
- Game repository: `afterzeroaryandegar-hub/AFTER_ZERO_GAME`, branch `main`.
- Latest Game commit confirmed by GitHub branch API and fast-forward pull: `551545e7a0cd053d4ed2c630cedd757395fd0f3b`.
- Standalone Player test: `tools/p0_scene_isolation_test.gd`; executed by the Product Owner after pulling the above commit, using Godot `4.8.stable.official.6b1d9928d` on the target Windows laptop.
- Observed output: `PASS: Player scene loads, enters the SceneTree, initializes movement/camera references, activates its camera, and exits cleanly.` The script calls `quit(0)` on success; PowerShell reached the prompt without the failure guard firing. The excerpt did not separately print a numeric exit code.
- Reality Checker reviewed all eight completion-gate criteria: approved code repository/clean-clone path; Godot 4.8 Compatibility project startup; Main composition and lifecycle; neighborhood static collision; interactive player movement and elevated-oblique camera; headless validation; target-machine benchmark; final evidence reconciliation.
- Evidence sources: clean-clone smoke test on Game commit `e58125b58e1e24b6d49d07d97133f0fb14b28246`; Product Owner interactive report; lifecycle test output; static source audit on `742f73a45f0b86b936c724c02cb50bb09e043bc8`; three 60-second uncapped benchmark runs on `1ca039c0fec40f53081e837b03e66af332f7798f`; and standalone Player test output after pulling Game `main` at `551545e7a0cd053d4ed2c630cedd757395fd0f3b`.
- Later Game commits relevant to this final review added the standalone test and review documentation; no runtime project source changed after the recorded clean-clone smoke test commit.
- Non-blocking limitations: no independent screenshot/video capture; no long-session stability test; no GPU frame-time/utilization, thermal, or power telemetry. The performance result applies only to the minimal P0 blockout and is not generalized to production content or MVP.
- Specialist method: sequential handoff in this conversation, not independently spawned agent sessions. Reality Checker source: `testing/testing-reality-checker.md`, Agency Agents revision `589a1bbd907d7f78dcd80a4a623fc637fedd67ff`.
- Verdict: **PASS**. All eight P0 gate items are supported by evidence at the scope defined in this plan. P0 Foundation is **COMPLETE**; MVP 0.1 and P1–P8 remain separate work.


## 16. Current code-repository metadata check (2027-01-01)

- Repository: afterzeroaryandegar-hub/AFTER_ZERO_GAME (private).
- The GitHub branch API returned only the remote main branch at this check.
- Current remote main HEAD: fb0aeaaa078b4ceb157d36b6b0527b37aa569708 (2026-12-29, “docs: reconcile README with completed P0 evidence”).
- Comparing the P0 final-review commit 551545e7a0cd053d4ed2c630cedd757395fd0f3b with the current HEAD shows two later commits and changes only to README.md and docs/P0_CODE_REVIEW.md. No runtime project source file changed after the P0 final-review commit.
- This metadata check supports the existing P0 Foundation COMPLETE verdict and does not show P1–P5 MVP implementation on remote main. It does not make MVP 0.1 complete or certify any later local/unpushed work.
- Evidence boundary: GitHub repository metadata and commit comparison only. No Godot, Python, GDScript, build, test, benchmark or local project execution was performed for this update.
