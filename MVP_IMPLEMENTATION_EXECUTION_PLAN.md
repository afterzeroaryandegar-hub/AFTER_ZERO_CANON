# AFTER ZERO — MVP 0.1 Implementation Execution Plan

- Status: **WORKING EXECUTION PLAN — PROPOSED; NOT CANON**
- Date: 2026-12-29
- Product authority: `GDD.md`, `MVP.md`, `DECISIONS.md`
- Technical baseline: `TECHNICAL_ARCHITECTURE.md`, Godot 4.8 Stable, Compatibility Renderer, GDScript
- Foundation evidence: `P0_EXECUTION_PLAN.md` and private Game repository `AFTER_ZERO_GAME`
- QA authority: `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md`
- Purpose: turn the approved MVP 0.1 boundary into a dependency-ordered implementation program, with explicit gates and evidence requirements.
- This plan does not approve product features, modify MVP scope, or claim that any P1+ implementation has started or passed.

## 1. Current baseline

### 1.1 Completed foundation

P0 — Foundation is **COMPLETE for its defined scope**. The verified foundation includes:
- Godot 4.8 project bootstrap and clean-clone validation;
- Main composition root and session lifecycle;
- authored compact neighborhood blockout and static building collision;
- Player movement and elevated-oblique camera proof;
- input configuration;
- typed source/module-contract audit;
- headless validation harness;
- target-machine benchmark of the minimal P0 blockout;
- P0 integration and Reality Checker review.

The P0 benchmark is not representative of MVP content. Its results must not be used as an MVP performance claim.

### 1.2 Not yet implemented

The current Game repository baseline inspected for this plan is `AFTER_ZERO_GAME/main` at commit `3a5e58a05b677438a189d3cd8ce9fe7025c00026`. Its authored source tree contains the Main/SessionController composition root, Player movement/camera scripts, the P0 neighborhood and benchmark harness; `docs/ARCHITECTURE_CONTRACTS.md` explicitly labels interaction as a future contract, and the SaveCoordinator remains a reserved node. No interaction, inventory, survival, zombie or production persistence gameplay scripts/scenes appear in the inspected tree. The following MVP gameplay is therefore not yet implemented as an integrated playable loop:
- production interaction and building entry/exit;
- doors and searchable containers;
- item definitions, scavenging and inventory;
- Health, Hunger, Thirst and consumption;
- MVP zombie perception, pursuit and attack;
- viable combat/defense, stealth and escape responses;
- Safehouse gameplay/rest;
- production Save/Load;
- MVP HUD, Inventory/Pause UI and essential gameplay audio;
- complete offline MVP session and acceptance run.

A committed design document, source file, placeholder node or isolated test is not evidence that a feature is complete.

## 2. Execution principles

1. **MVP.md is the product boundary.** No specialist document may silently add features or acceptance criteria.
2. **Preserve P0.** Work incrementally on the current Game `main`; do not replace the composition root or rewrite the foundation without evidence and approval.
3. **One authoritative owner per mutable state.** Follow the Cross-System State Ownership Matrix and Architecture Contracts.
4. **Typed, small, testable modules.** Prefer direct references and explicit contracts over premature global buses, frameworks or service layers.
5. **Deterministic gameplay rules.** Game time, item transactions, damage and persistence must be testable without relying on frame rate.
6. **Offline by construction.** No required network service, paid API, remote account or online dependency.
7. **Low-end first.** Keep actor counts, draw calls, shadow casters, dynamic lights, allocations and per-frame work bounded.
8. **Evidence before status.** Every completed package requires a commit, repeatable validation, test output and reviewed limitations.
9. **No automatic canon promotion.** This plan and specialist design proposals remain Proposed unless the appropriate authority approves them.
10. **No user setup burden unless essential.** Delegate implementation and routine validation to available tools/agents; request Product Owner input only for product decisions or irreversible/high-risk actions.

## 3. Dependency graph

```text
P0 Foundation (complete)
        |
        v
P1 Core MVP gameplay primitives
        |
        v
P2 World state + production persistence
        |
        v
P3 Zombie encounter + response choices
        |
        v
P4 MVP integration, UX/audio and content pass
        |
        v
P5 Acceptance, target-machine performance and Product Owner review
```

The phase labels below are an execution decomposition of the approved MVP, not a change to the high-level full-product roadmap. Full-product P4/P5 community and legacy systems remain outside MVP 0.1.

## 4. P1 — Core MVP gameplay primitives

**Objective:** turn the static foundation into a controllable player-world loop before adding zombie complexity.

### P1.0 — Baseline preservation and project hygiene
- Confirm current Game `main` head and clean working tree before implementation.
- Re-run existing P0 headless validation, lifecycle and Player isolation checks.
- Capture the exact Godot version, renderer and baseline commit.
- Confirm generated editor/import files remain excluded.
- Do not modify or delete P0 evidence.

**Gate:** existing foundation checks pass on the exact baseline commit.

### P1.1 — Interaction contract and authored interactables
- Define a typed interaction interface with explicit eligibility, range and result.
- Implement the smallest MVP door interaction and building entry/exit path.
- Implement searchable containers with stable authored IDs.
- Implement the Safehouse interaction anchor without adding construction/base-management systems.
- Keep interaction prompts/UI separate from authoritative gameplay state.
- Ensure invalid interactions do not mutate state.

**Gate:** player can enter/exit the required authored space and interact with doors/containers/Safehouse; repeated/invalid calls are safe.

### P1.2 — Item definitions, inventory and scavenging
- Implement only the current MVP item subset in `ITEM_RESOURCE_CONTENT_CATALOG.md` §6.1: basic food (`item.food.basic.ration`) and safe water (`item.water.safe.drink`). A physical weapon item is not required by the approved MVP item loop; `item.weapon.melee.improvised` may be selected only if the accepted basic combat method explicitly requires a physical weapon. A basic defense/shove/escape action does not authorize a new item ID. Do not add other catalog candidates to MVP.
- Use stable, language-independent item IDs and typed definitions.
- Implement weight/capacity-based inventory, stack rules and deterministic add/remove transactions.
- Implement container search and one-time item transfer.
- Implement consumption as an atomic transaction: validate, apply effect, decrement item only on success.
- Do not implement crafting, economy, trading, equipment progression or full loot generation.

**Gate:** collected item appears exactly once, inventory totals are correct, consumption applies once, and failed consumption preserves the item.

### P1.3 — Player Health, Hunger, Thirst and session time
- Implement only MVP needs: Health, Hunger and Thirst, with the minimum injury/death feedback required by MVP.
- Use one authoritative session/game clock.
- Define deterministic update order and bounded time-step behavior.
- Ensure pause/rest do not create independent clocks or duplicate time advancement.
- Use simple, readable feedback; avoid importing the full medical/infection/exposure design into MVP.

**Gate:** controlled time advancement changes needs predictably; consumption changes the correct authoritative values; death/session behavior is stable.

### P1.4 — P1 integration
- Connect player movement, interaction, container, inventory, consumption and survival.
- Add only the essential temporary HUD/Inventory/Pause presentation needed to test the loop.
- Create isolated tests for state transactions and integration tests for the complete P1 flow.
- Keep all data authored locally and the build fully offline.

**P1 exit gate:**
- P1.1–P1.3 gates pass;
- no duplicate item grants or consumption;
- no competing clocks;
- no regressions in P0 tests;
- a short player → interact → scavenge → consume → return loop works without zombie AI.

## 5. P2 — World state and production persistence

**Objective:** make the MVP session reliably restorable before adding the final threat encounter.

### P2.1 — Stable world/interactable identity
- Define stable IDs for authored MVP doors, containers and Safehouse state.
- Separate definition identity from world-instance identity.
- Do not use scene-tree paths, node names, array order or localized display names as persistent IDs.
- Validate that every saveable interactable has exactly one owner and stable resolution.

### P2.2 — MVP save schema and generation protocol
Implement only the approved MVP payload:
- Player transform and relevant runtime state;
- Health, Hunger and Thirst;
- Inventory stacks;
- session/game time;
- changed MVP interactables (doors, containers, Safehouse state);
- active MVP zombie state when the zombie phase is integrated.

Use the envelope and restore order already specified in `TECHNICAL_ARCHITECTURE.md`. Do not add full-game fields or migrate future systems into MVP.

### P2.3 — Atomic save/load and recovery
- Validate a complete snapshot before mutating the active session.
- Use temporary write, integrity check and atomic promotion where supported.
- Keep a valid prior generation for recovery.
- Reject unknown/incompatible versions safely.
- Restore world/interactables before Player/Inventory, then active actors, then session time and UI.
- Prevent duplicate container contents and item grants after repeated load.

**Gate:** round-trip preserves all current MVP state; damaged newest save falls back safely; invalid snapshot never partially mutates the session.

## 6. P3 — Zombie encounter and player response choices

**Objective:** implement one fair, bounded encounter that proves detection, pursuit, attack and meaningful response choice.

### P3.1 — Single MVP zombie archetype
- Implement one archetype only.
- Use a small explicit state machine: idle/patrol or authored initial state, investigate/search, pursue, attack, recover/return as required.
- Perception must be causal and bounded by MVP-supported vision/hearing.
- Use the authored neighborhood navigation and collision.
- No horde simulation, regional migration, survivor combat AI or advanced senses.

### P3.2 — Attack and damage integration
- Validate attack range/contact and cooldown.
- Apply damage through the authoritative Health/damage transaction.
- Provide minimal readable hit feedback.
- Avoid damage through walls, duplicate hits or frame-rate-dependent damage.

### P3.3 — Combat/defense, stealth and escape
- Implement the minimum approved defense/combat interaction.
- Ensure stealth can avoid or reduce detection using only supported MVP rules.
- Ensure escape and route change remain viable.
- Do not introduce advanced weapons, skill trees, stealth subsystems or special zombie variants.

### P3.4 — Encounter fairness and determinism
- Use repeatable encounter setup for QA.
- Test line-of-sight breaks, navigation corners, attack reach and loss-of-target search.
- Ensure the encounter can be completed by combat, stealth and escape routes.
- Avoid forced combat or unavoidable damage.

**Gate:** MVP-AT-05 and MVP-AT-06 pass with repeatable evidence; all three response options are viable.

## 7. P4 — MVP content, UX/audio and full-loop integration

**Objective:** integrate the small neighborhood into a coherent vertical slice.

- Implement the compact layout from `MVP_VERTICAL_SLICE_LEVEL_DESIGN_BRIEF.md` only to the degree needed by MVP acceptance.
- Add the minimum enterable buildings, doors, containers and route choices.
- Add final-enough placeholder art only where readability and test value require it; do not block gameplay on a full art pipeline.
- Add essential HUD, Inventory and Pause behavior.
- Add minimum essential ambient, interaction and zombie threat audio.
- Verify mute/volume controls do not affect gameplay hearing stimuli.
- Verify all core interactions and feedback work offline.
- Do not add vehicles, agriculture, crafting/building, factions, dynamic events, advanced weather, full city streaming or Android.

**Gate:** one coherent start-to-return loop is playable with no debug-only intervention required for normal completion.

## 8. P5 — MVP acceptance, performance and review

Run the ten required acceptance cases from the QA plan, using [MVP_ACCEPTANCE_TEST_TRACEABILITY.md](MVP_ACCEPTANCE_TEST_TRACEABILITY.md) as the requirement-to-test evidence register:
- MVP-AT-01 complete offline session;
- MVP-AT-02 movement and camera;
- MVP-AT-03 building entry and scavenging;
- MVP-AT-04 inventory and consumption;
- MVP-AT-05 zombie perception, pursuit and attack;
- MVP-AT-06 combat, stealth and escape;
- MVP-AT-07 Hunger and Thirst;
- MVP-AT-08 Safehouse return and rest;
- MVP-AT-09 Save/Load reliability;
- MVP-AT-10 structured vertical-slice value review.

For every run record build commit, Godot version, machine, steps, output, result, logs/artifacts and limitations.

### Performance protocol
- Benchmark the integrated MVP on the actual target laptop.
- Use repeatable scenes and at least three runs.
- Record average and percentile frame time, FPS, memory, process/physics time, render counters and resolution.
- Keep 40 FPS minimum and 50 FPS preferred as goals, not assumed outcomes.
- Compare like-for-like resolution, renderer, VSync/cap settings and content.
- Profile the bottleneck before optimizing; do not remove required MVP behavior merely to inflate FPS.

### P5 exit gate
- All mandatory MVP acceptance cases pass or have explicit Product Owner disposition.
- Save/Load corruption and recovery behavior is verified.
- Target-machine benchmark is captured and honestly interpreted.
- No known critical blocker remains.
- Product Owner completes MVP-AT-10 review and accepts or requests changes.

## 9. Cross-cutting implementation requirements

### 9.1 Architecture
- Main remains the composition root.
- Keep player, world, interactables, inventory, survival, zombie and persistence responsibilities separated.
- Prefer explicit typed references and narrow contracts.
- Introduce a global event bus only if a demonstrated cross-system need justifies it.
- Avoid premature ECS, dependency injection, service locator or generic plugin frameworks.

### 9.2 State ownership and transactions
- Inventory owns item quantities/weight.
- Survival owns Health/Hunger/Thirst.
- World owns authored interactable state.
- Zombie owns its own runtime AI state; damage is applied through the authoritative damage/health contract.
- Persistence serializes authoritative state; it does not become a second gameplay owner.
- Every cross-system mutation is validated and committed once.

### 9.3 Data and IDs
- Keep stable IDs independent of display text and scene-tree order.
- Definitions are immutable within a released content version.
- Do not use Proposed full-game catalogs as runtime data until the MVP subset is explicitly selected and validated.
- Avoid broad schema expansion to anticipate systems outside MVP.

### 9.4 Offline and security
- No network requirement or paid API.
- Treat save files as untrusted input: validate schema, bounds, IDs and integrity before restore.
- Never execute content or code deserialized from a save.

### 9.5 Performance
- Bound active actors and interaction scans.
- Avoid per-frame work on static content.
- Prefer static collision and baked/authored navigation for the compact MVP scene.
- Use low-cost materials, limited dynamic lights and bounded VFX/audio.
- Measure before optimizing.

## 10. Risk register

| Risk | Impact | Mitigation / gate |
|---|---|---|
| P0 architecture rewritten prematurely | Regression and wasted work | Preserve baseline; require evidence and review |
| Cross-system duplicate state | Save/load and gameplay corruption | Single-writer ownership and transaction tests |
| Scene paths used as persistent IDs | Broken restores after scene edits | Stable authored IDs and compatibility tests |
| Inventory item duplication | Economy/consumption exploits | Atomic transfer and idempotency tests |
| Multiple game clocks | Pause/rest/time desynchronization | One authoritative clock and deterministic tests |
| Zombie AI added before navigation/interaction stable | Unreliable encounters | P1/P2 exit gates before P3 |
| Save restore partially mutates session | Corrupt runtime state | Validate snapshot before mutation |
| Performance inferred from P0 blockout | False confidence | Re-benchmark integrated MVP |
| Proposed full-game systems leak into MVP | Scope growth | MVP.md gate and explicit exclusions |

## 11. Change control and Product Owner escalation

Escalate only when:
- a choice changes player-facing behavior or product identity;
- two approved sources conflict and no safe technical resolution exists;
- a change adds a feature or acceptance criterion beyond MVP.md;
- an irreversible/destructive repository action is proposed;
- a trade-off materially changes the target hardware or performance goal.

Do not escalate routine code organization, test fixture design, internal naming, deterministic implementation details or other reversible technical choices inside the approved scope.

## 12. Status and evidence ledger

At creation:
- P0 Foundation: **COMPLETE**, evidence recorded in `P0_EXECUTION_PLAN.md`; Game `main` baseline inspected at `3a5e58a05b677438a189d3cd8ce9fe7025c00026`.
- P1: **NOT STARTED / NOT VERIFIED**.
- P2: **NOT STARTED / NOT VERIFIED**.
- P3: **NOT STARTED / NOT VERIFIED**.
- P4: **NOT STARTED / NOT VERIFIED**.
- P5: **NOT STARTED / NOT VERIFIED**.
- MVP 0.1: **NOT IMPLEMENTED**.

Update this ledger only after the corresponding source commit and required validation evidence exist. A plan, issue, document, placeholder or unexecuted test does not change phase status.

---

**End of document.**
