# AFTER ZERO — Production, Demo, Early Access & Release Plan

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: approved GDD.md, MVP.md, DECISIONS.md, ROADMAP.md, TECHNICAL_ARCHITECTURE.md and P0_EXECUTION_PLAN.md.
- Scope: full-product production governance, content readiness, demo, Early Access, 1.0 release, post-launch support and limited mod support.
- Target platform: Windows PC, single-player, fully offline.
- This plan does not change approved product scope, pricing, release dates, platform commitments or MVP 0.1.

## 1. Purpose

This plan defines a controlled path from the current foundation through MVP validation, full-product production, a free Demo, Early Access and version 1.0.

It is intended to prevent three common failure modes:
- treating technical foundation completion as product completion;
- releasing before the game offers a coherent and stable experience;
- expanding content and systems faster than the team can integrate, test and support them.

The production model must remain compatible with the project's constraints: a small team, free/lightweight tooling where possible, Windows PC first, fully offline gameplay and a low-end target machine.

## 2. Approved release and business direction

The following are approved product-level constraints:
- Windows PC is the current production target.
- The game is single-player and fully offline.
- A free Demo is planned before Early Access.
- Early Access begins only after the product reaches a meaningful level of quality, stability and playable content.
- Version 1.0 follows completion and validation of the main product systems.
- The base business model is a one-time purchase.
- Early Access buyers receive the full 1.0 game and ordinary updates without paying again for the base game.
- Optional major expansions may be considered after release.
- Mandatory microtransactions, pay-to-win and intrusive monetization are outside the approved direction.
- Initial mod support is limited and controlled; broader tooling is a possible later expansion, not a first-release requirement.

This plan does not approve a price, exact release date, store, country-specific commercial terms, DLC content or launch campaign budget.

## 3. Release governance and authority

### 3.1 Product Owner

The Product Owner retains final authority over:
- product identity and core experience;
- MVP and release scope changes;
- pricing and commercial commitments;
- release timing and public promises;
- major content cuts or additions;
- platform expansion;
- changes to approved product decisions.

### 3.2 Project Director / production management

Within delegated authority, project management:
- maintains the production baseline and dependency graph;
- coordinates specialist work;
- manages documentation and risk;
- proposes scope sequencing and technical trade-offs;
- maintains evidence-backed readiness reports;
- escalates only decisions that materially affect product scope, identity, budget or release promise.

### 3.3 Specialist ownership

Each discipline owns its deliverables and evidence:
- design: rules, balance, content requirements;
- engineering: implementation, integration and technical correctness;
- art/animation: visual content and performance;
- audio: music, sound and rights;
- narrative: story, quests, dialogue and continuity;
- QA: test strategy, regression and acceptance evidence;
- release: packaging, distribution, documentation and support readiness.

No discipline may mark another discipline's deliverable complete without reviewing the relevant evidence.

## 4. Production stages and gates

The roadmap phases P0–P8 remain the high-level production sequence. This plan maps release readiness to evidence gates rather than assigning unsupported calendar dates.

### Stage 0 — Foundation (P0)

Purpose:
- establish reproducible project foundation;
- prove project startup and basic scene composition;
- validate core camera/movement approach;
- establish lightweight validation and target-machine measurement protocol.

Exit evidence:
- clean checkout and import;
- successful main-scene startup;
- player movement and collision proof;
- documented architecture and test harness;
- P0 completion gate reviewed.

P0 completion does not mean MVP implementation or product readiness.

### Stage 1 — MVP 0.1 vertical slice

Purpose:
- prove the approved core loop: movement, exploration, scavenging, threat response, Hunger/Thirst, Safehouse, save/load.

Exit evidence:
- all applicable MVP acceptance criteria pass;
- one complete end-to-end loop is playable;
- no open critical/high-severity defects;
- save/load recovery is reliable;
- target-machine performance is measured in the representative MVP scene;
- Product Owner reviews the slice's experience value and approves the next scope step.

MVP approval is not permission to release a public Demo automatically.

### Stage 2 — Core product systems

Purpose:
- expand from vertical slice to the approved full-game systems in dependency order;
- establish world, survival, combat, zombie, inventory/economy, community and persistence foundations;
- integrate systems incrementally rather than as disconnected prototypes.

Exit evidence:
- each system has an approved design basis and implementation owner;
- system integration and persistence tests pass;
- content and performance risks are understood;
- cross-system regressions are controlled;
- scope remains aligned with approved product identity.

### Stage 3 — Content and experience completion

Purpose:
- produce world districts, buildings, characters, factions, narrative, missions, art, animation, audio, UI and localization;
- integrate dynamic world and generational continuity;
- balance the full play experience.

Exit evidence:
- critical narrative and gameplay paths are complete;
- world and content continuity reviews pass;
- art/audio/UI quality gates pass;
- supported languages and RTL behavior are validated for the planned release scope;
- major progression and long-session risks are tested.

### Stage 4 — Demo readiness

Purpose:
- deliver a free, self-contained, high-quality introduction to the real game;
- communicate the approved identity and core gameplay honestly;
- ensure the Demo is representative rather than a disconnected marketing prototype.

Exit evidence:
- defined Demo content and boundaries;
- stable first-session flow;
- reliable save behavior appropriate to Demo;
- performance and offline installation verified;
- no misleading claims about unavailable features;
- legal, store, marketing and support materials reviewed;
- Product Owner explicitly approves public release.

### Stage 5 — Early Access readiness

Purpose:
- release only when the game already offers a coherent and worthwhile experience;
- make unfinished scope and known limitations transparent;
- establish a sustainable update and feedback process.

Exit evidence:
- minimum playable content and feature set defined and met;
- critical gameplay loops stable;
- save compatibility policy and backup/recovery tested;
- no unresolved release-blocking defects;
- performance measured on the target baseline and broader representative machines;
- support and issue triage operational;
- known issues and roadmap communication prepared;
- commercial/store requirements completed;
- Product Owner approves timing and public promise.

### Stage 6 — Version 1.0 readiness

Purpose:
- complete and validate the core product promise;
- resolve major Early Access limitations;
- deliver stable content, systems, performance and documentation.

Exit evidence:
- all 1.0 critical requirements trace to accepted tests;
- major narrative/system paths complete;
- save compatibility and upgrade path verified;
- no open S0/S1 defects;
- performance, accessibility, localization, offline and rights gates pass;
- release build and clean-install tests pass;
- support, patch and rollback plans are ready;
- Product Owner approves 1.0 release.

### Stage 7 — Post-launch maintenance and expansion

Purpose:
- maintain stability and address high-impact defects;
- evaluate player feedback and mod demand;
- consider major optional expansions only when capacity and product value justify them.

Post-launch work must not be used to excuse missing 1.0 essentials. Optional expansion scope requires separate approval.

## 5. Scope and content management

### 5.1 Release scope baseline

Maintain separate scope baselines for:
- MVP 0.1;
- Demo;
- Early Access;
- 1.0;
- optional post-launch expansions.

A feature may exist in GDD or a specialist design document without being scheduled for a particular release.

### 5.2 Feature readiness states

Proposed production states:
- Proposed;
- Designed;
- Approved for milestone;
- In implementation;
- Integrated;
- Content complete;
- QA verified;
- Accepted;
- Deferred;
- Rejected;
- Superseded.

Do not collapse these into one vague “done” status.

### 5.3 Scope change request

Any scope change should state:
- player value and reason;
- affected approved decisions;
- implementation and content cost;
- system dependencies;
- performance and memory impact;
- QA and localization impact;
- release risk;
- alternatives, including deferral;
- required Product Owner decision.

### 5.4 Content freeze

A milestone content freeze means:
- no new feature or content additions without explicit triage;
- only approved fixes, polish and release blockers proceed;
- localization and asset rights are checked;
- content IDs and save compatibility are stabilized;
- regression suite is rerun after changes.

A freeze is a risk-control mechanism, not a promise that no defects will be found.

## 6. Demo strategy

### 6.1 Purpose

The free Demo should let a player judge:
- the visual and audio identity;
- the core survival loop;
- exploration and scavenging;
- the zombie threat and player response options;
- the quality and stability of the actual game.

It must be a coherent vertical slice of the real product, not a separate mode that overstates content or quality.

### 6.2 Content selection principles

Choose content that:
- demonstrates the core pillars;
- introduces controls and survival rules clearly;
- offers a meaningful player choice;
- shows the approved camera and art identity;
- can be completed without requiring unavailable full-game systems;
- has a controlled duration and a clear ending or stopping point.

Do not promise a specific Demo length, mission count, map size or save-transfer feature before those are tested and approved.

### 6.3 Demo boundaries

- Clearly label unavailable systems and content.
- Do not imply that a temporary placeholder represents final art.
- Avoid artificial paywalls inside the Demo.
- Do not use a fake progression system that misrepresents the full product.
- Explain whether progress transfers to Early Access only after that behavior is implemented and tested.
- The Demo must remain playable offline.

### 6.4 Demo quality gate

- clean install and first launch;
- complete intended Demo loop;
- correct save/exit behavior;
- no known critical/high defects;
- target-machine performance reviewed;
- user-facing controls and accessibility options work;
- audio and content rights verified;
- store page, trailer and screenshots represent the actual build;
- support and feedback route prepared.

## 7. Early Access strategy

### 7.1 Readiness principle

Early Access is not a funding substitute for an unplayable or unstable product. It begins only when a meaningful, coherent and reasonably polished experience exists.

### 7.2 Transparency

Before launch, publish:
- what is playable now;
- what systems are incomplete;
- known issues and limitations;
- expected update philosophy;
- save compatibility expectations;
- current performance characteristics;
- supported platform and offline behavior;
- what is explicitly not promised.

Avoid speculative release dates for features that have not passed integration and QA gates.

### 7.3 Update policy

Each update should include:
- version/build identity;
- concise change summary;
- new content/features;
- fixes and known regressions;
- save compatibility statement;
- required user action, if any;
- rollback or recovery guidance when necessary.

A patch must pass an appropriate regression suite before distribution.

### 7.4 Save compatibility

Early Access save policy must be explicit:
- which saves are supported across versions;
- whether breaking changes may require a new save;
- how backups are created;
- what happens when a save is incompatible;
- how users can identify build and save versions.

Do not promise universal save compatibility. Do not silently delete or overwrite user saves.

## 8. Version 1.0 product readiness

Version 1.0 must fulfill the core product identity rather than simply contain a large number of features.

Review:
- survival and exploration loop;
- dynamic world continuity;
- zombie ecology and threat fairness;
- survivor community and meaningful autonomy;
- leadership, death, succession and legacy;
- narrative coherence and consequences;
- economy, food, crafting and transportation;
- world scale, districts and building access;
- UI, controls, accessibility and localization;
- art, animation, music and sound;
- persistence and long-session stability;
- offline operation and performance;
- legal rights and release documentation.

The exact feature completion threshold and content volume require a milestone baseline and Product Owner approval. A feature's presence in GDD is not proof that it must ship in 1.0 if a scope review explicitly defers it; however, any such deferral must be transparent and consistent with the advertised product promise.

## 9. Pricing and monetization governance

Approved direction:
- one-time purchase for the base game;
- Early Access buyers receive the full 1.0 base game and ordinary updates without repurchasing;
- optional major expansions may be considered after release;
- no mandatory microtransactions;
- no pay-to-win;
- no intrusive monetization.

Unresolved commercial details:
- base price;
- regional pricing;
- discount policy;
- store and distribution terms;
- refund/support obligations;
- DLC scope and price;
- tax and legal requirements.

These are Product Owner decisions and must be researched against the actual store/platform terms before commitment. No price is proposed here.

## 10. Mod support strategy

The approved initial direction is limited, controlled mod support with a future extensible architecture.

### 10.1 Initial mod scope candidate

Potentially moddable data:
- selected item definitions;
- selected configuration values;
- selected content records;
- limited authored data extensions.

This is a candidate scope only. The exact boundary requires security, compatibility and support review.

### 10.2 Non-goals for initial release

- full visual editor;
- unrestricted runtime code injection;
- official multiplayer mod synchronization;
- user-generated executable plugins;
- guaranteed compatibility across all future versions;
- comprehensive mod marketplace or hosting service.

### 10.3 Mod compatibility

If initial mod support is shipped:
- each mod has stable identity and version;
- supported game/content versions are declared;
- invalid data is rejected safely;
- mods cannot corrupt base game files;
- load order and conflict behavior are documented;
- save files record relevant mod/content identity where needed;
- users can identify which mods are active;
- unsupported mods fail with a clear explanation.

### 10.4 Mod release gate

Mod support must have:
- a documented supported schema;
- sample content and validation tools;
- compatibility tests;
- save/load tests;
- clear user-facing warnings;
- a disable/recovery path.

If these cannot be supported safely, defer mod support rather than shipping an unstable partial system.

## 11. Store, packaging and offline installation

### 11.1 Build identity

Every release package should record:
- product version;
- build number or unique build ID;
- source commit;
- Godot version and renderer;
- build configuration;
- content version;
- save schema compatibility;
- package hash;
- release date;
- known limitations.

### 11.2 Offline requirements

The shipped game must:
- launch without a network connection;
- start and complete the intended single-player session offline;
- save and load locally;
- avoid mandatory account/login/cloud dependencies;
- avoid runtime API calls required for gameplay;
- include or clearly package all required runtime assets and dependencies.

Storefront ownership/installation may require platform-specific services, but once installed the game experience must remain fully offline as approved. Exact platform terms must be verified before release.

### 11.3 Clean-install matrix

Test:
- clean Windows installation on supported baseline;
- installation path with spaces and non-ASCII characters where supported;
- no network connection;
- first launch with default settings;
- user data directory creation;
- save creation and recovery;
- uninstall/reinstall behavior and preservation policy;
- update over a previous supported version;
- missing/corrupt user settings recovery.

### 11.4 Distribution artifacts

Maintain:
- release executable/package;
- version and compatibility notes;
- installation/first-run instructions;
- controls reference;
- accessibility and localization notes;
- known issues;
- support/feedback information;
- license/third-party notices;
- release QA report.

## 12. Marketing and public communication

Marketing must reflect the current build and approved product direction.

Potential materials:
- official game description;
- screenshots captured from representative builds;
- gameplay trailer;
- feature overview;
- Demo announcement;
- Early Access roadmap;
- accessibility and language information;
- system requirements and performance notes.

Rules:
- do not present planned features as already implemented;
- do not use concept art as if it were gameplay footage;
- label pre-alpha/prototype footage accurately;
- do not promise specific dates without a verified schedule and release approval;
- do not claim performance targets without measured evidence;
- do not imply Android, console, multiplayer or online features are committed.

## 13. Player feedback and support

Feedback should be structured and actionable.

A useful report includes:
- game version/build;
- operating system and hardware;
- relevant settings;
- steps to reproduce;
- expected and actual result;
- save/build context where relevant;
- logs or screenshots when available;
- whether the issue persists after restart.

Support process:
1. classify issue;
2. determine reproducibility;
3. assess severity and player impact;
4. identify affected version and save risk;
5. prioritize fix or communicate limitation;
6. verify fix in a new build;
7. publish clear release notes.

Do not promise individual feature requests or release dates in response to community feedback without product review.

## 14. Security, privacy and user data

The game is designed as a fully offline single-player product. This plan does not introduce accounts, cloud saves, online telemetry or network analytics.

- Local save data should be stored in the platform-appropriate user data location.
- Logs should avoid unnecessary personal information.
- Crash reports, if any are ever considered, require a separate privacy and consent review.
- Mods and external content require validation before loading.
- Release packages should be scanned and tested through the chosen distribution workflow.
- No user data should be transmitted without an explicit approved product and privacy policy.

## 15. Release risk register

| Risk | Impact | Mitigation |
|---|---|---|
| Early Access too early | Poor trust and negative first impression | Explicit readiness gates |
| Demo misrepresents product | Loss of credibility | Use representative real gameplay |
| Scope expands during production | Schedule and integration collapse | Milestone baselines and change control |
| Save compatibility breaks | Player progress loss | Version policy, backups and recovery tests |
| Performance claims unsupported | Misleading marketing and poor reviews | Target-machine evidence |
| Offline promise violated | Core product identity failure | Network-disabled release tests |
| Unlicensed assets ship | Legal and distribution risk | Asset provenance gate |
| Mod support creates instability | Save/content corruption | Limited schema and validation |
| Updates regress existing systems | Player trust and stability loss | Release regression gates |
| Unsupported platforms implied | Misaligned expectations | Clear Windows PC-first communication |

## 16. Release metrics and evidence

Do not use vanity metrics as substitutes for product quality. For each milestone, report:
- scope items accepted / deferred;
- acceptance tests passed/failed/blocked;
- open defects by severity;
- save/load and recovery results;
- performance evidence and tested settings;
- stability and crash observations;
- localization/accessibility coverage;
- asset rights completeness;
- known limitations and release risks.

No single aggregate percentage should hide critical failures. Any overall progress percentage must state its scope denominator and evidence method.

## 17. Milestone decision record

Every public milestone decision should record:
- milestone name and version;
- scope baseline;
- build/commit identity;
- QA gate results;
- performance evidence;
- save compatibility statement;
- known issues;
- platform/offline validation;
- legal/content readiness;
- Product Owner approval;
- release date and public communication approval.

A milestone cannot be declared released solely because its documentation or branch is complete.

## 18. Open production decisions

Delegated planning tasks:
- define Demo candidate content after MVP and core content are stable;
- create a release readiness checklist for each milestone;
- define build/package automation compatible with free tools;
- define save compatibility and update policy before Early Access;
- establish issue intake and triage process;
- prepare legal/asset-rights register;
- research actual store terms and requirements before choosing distribution;
- propose limited mod data schema only after core content IDs stabilize;
- prepare public communication templates and evidence standards.

Product Owner decisions:
- approve Demo content and public release;
- approve Early Access readiness and timing;
- approve 1.0 readiness and timing;
- approve price, store and commercial commitments;
- approve platform expansion;
- approve any major DLC or change to the one-time-purchase direction;
- approve any scope change that alters the core product promise.

No immediate Product Owner decision is requested by this document.

## 19. MVP protection and change control

- This plan does not expand MVP 0.1.
- P0 completion, MVP completion, Demo readiness, Early Access readiness and 1.0 readiness are separate gates.
- A free Demo is planned but not authorized for release until its own gate passes.
- Early Access is conditional on quality and content readiness.
- Android and console remain future evaluation topics, not commitments.
- Mod support remains limited and controlled in the initial direction.
- No release date, price, store or DLC promise is created here.
- Proposed release details remain Proposed until the appropriate approval.

## 20. Definition of completion

This plan is ready for milestone execution when:
- each release stage has a scope baseline and exit criteria;
- Demo, Early Access and 1.0 have distinct quality gates;
- packaging and offline installation are testable;
- save compatibility and update policy are explicit;
- asset rights and public claims are reviewed;
- player feedback and defect triage are operational;
- commercial and platform decisions are routed to the Product Owner;
- each release decision is supported by build and QA evidence.

Document completion is not release authorization, public launch approval or commercial commitment.
