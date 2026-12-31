# AFTER ZERO — Documentation Review & Production Order

- Version: 1.0
- Date: 2026-12-29
- Branch: `docs/documentation-organization-2026-12-29`
- Purpose: provide one practical reading/review order for the Canon repository, reduce duplicate work, and distinguish document coverage from approval and implementation.
- Authority: navigation and workflow guide only. This document does not approve product proposals, change GDD/MVP scope, or authorize implementation.

## 1. Authority order — read this before specialist documents

Use this scoped precedence when documents disagree:

1. `DECISIONS.md` and explicit Product Owner direction: approved product decisions and governance. No lower-level document can silently reverse them.
2. `MVP.md`: the exclusive authority for the approved MVP 0.1 scope and its acceptance criteria. It governs MVP scope only; it does not replace the full-game GDD.
3. `GDD.md`: full-game product identity, player experience, pillars, product-level rules and capability boundaries.
4. `TECHNICAL_ARCHITECTURE.md`: approved technical authority only within its delegated MVP/P0 boundary; it cannot expand or rewrite product scope.
5. Specialist design documents and catalogs: bounded system/content detail within the higher authorities. New material remains Proposed unless explicit approval is recorded.
6. `OPEN_QUESTIONS.md`: tracking of genuinely unresolved Product Owner decisions and delegated work; it records status but does not create authority.
7. `FULL_GAME_DESIGN_COMPLETION_AUDIT.md` and `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md`: design-coverage and recovery/status records only; neither approves product decisions.

`GAME_IDENTITY.md`, `GDD_READING_SUMMARY_FA.md`, `README.md`, `ROADMAP.md`, the Specialist Register and this guide are summaries/navigation/status aids; they do not supersede the controlling sources above.

## 2. Recommended reading and review sequence

This is a dependency-aware document review order, not a mandate to implement every full-game system before the MVP. For MVP work, `MVP.md` and the approved technical architecture remain the scope boundary.

### Stage A — Product and production boundary

1. `GAME_IDENTITY.md` — short identity reminder.
2. `GDD_READING_SUMMARY_FA.md` — quick orientation only.
3. `GDD.md` — complete product requirements.
4. `DECISIONS.md` — what is actually approved.
5. `MVP.md` — what belongs to MVP 0.1 and what is excluded.
6. `ROADMAP.md` — production stages.
7. `OPEN_QUESTIONS.md` — real Product Owner decisions and delegated work.
8. `MACHINE_ENVIRONMENT.md` — hardware and tool constraints.
9. `TECHNICAL_ARCHITECTURE.md`, `P0_EXECUTION_PLAN.md`, and `MVP_IMPLEMENTATION_EXECUTION_PLAN.md` — technical execution boundary and evidence.

### Stage B — Shared contracts and validation foundations

1. `CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md` — authoritative state ownership and cross-system transaction boundaries.
2. `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md` — proposed shared content identity/schema rules; do not treat as an approved runtime contract until approved.
3. `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md` — proposed full-product persistence design; the approved MVP/P0 authority remains `TECHNICAL_ARCHITECTURE.md`.
4. `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md` — how requirements and quality evidence should be tested.

### Stage C — World and playable-space foundations

1. `WORLD_TIMELINE_TRUTH_LEDGER.md` — known facts, character knowledge, rumor, and intentional unknowns.
2. `WORLD_DISTRICT_BIBLE.md` — compact fictional city structure and district logic.
3. `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` — building identity, access, interiors, occlusion, and bounded destruction.
4. `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` — candidate building/room/landmark archetypes.
5. `MVP_VERTICAL_SLICE_LEVEL_DESIGN_BRIEF.md` — the small MVP neighborhood only; it must not expand MVP scope.
6. `WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md` — environment and weather ownership.
7. `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md` — active, near, and distant simulation boundaries.

### Stage D — Player, threat, and survival systems

1. `PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md` — needs, health, injury, illness, and infection.
2. `ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md` — zombie perception, memory, pursuit, and behavior.
3. `COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md` — encounter, damage, weapons, defense, and injury interfaces.
4. `PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md` — skills and knowledge, including succession boundaries.

### Stage E — Community, resources, and logistics

1. `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md` — community state, governance, autonomy, and work.
2. `FACTION_DOSSIERS.md` — optional candidate group identities; not a requirement to ship six active factions.
3. `ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md` — resource supply, scarcity, trade, and custody.
4. `ITEM_RESOURCE_CONTENT_CATALOG.md` — candidate item/resource entries; the framework is its schema companion.
5. `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` — recipes, repair, construction, and equipment.
6. `AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md` — crops, animal care, food processing, and yields.
7. `VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md` — local driving, fuel, cargo, and regional transport.

### Stage F — Narrative and authored content

1. `NARRATIVE_CONTENT_BIBLE.md` — narrative principles and content boundaries.
2. `CHARACTER_BIBLE.md` — character identity and dossier format.
3. `MAIN_NARRATIVE_OUTLINE.md` — macro narrative structure and arcs.
4. `MAIN_QUEST_CATALOG.md` — main quest cards and outcomes.
5. `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` — optional side quests and systemic events.
6. `DIALOGUE_CONVERSATION_BIBLE.md` — voice, dialogue, and conversation rules.

### Stage G — Player-facing presentation and release

1. `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` — interface, input, accessibility, and localization.
2. `AUDIO_MUSIC_SOUNDscape_BIBLE.md` — audio identity and gameplay sound-event boundaries.
3. `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` — visual identity, animation, and art production.
4. `PRODUCTION_RELEASE_AND_LAUNCH_PLAN.md` — Demo/EA/1.0 gates; planning is not release approval.

## 3. Keep overlapping documents in their proper roles

| Related documents | Primary responsibility | Do not duplicate |
|---|---|---|
| GDD / Narrative Bible / Narrative Outline | Product-level narrative direction / detailed narrative rules / macro arc | Do not create competing story canon in all three. |
| Character Bible / Faction Dossiers / Community Simulation | Individual identity / candidate group profiles / systemic community behavior | A dossier does not define the whole simulation model. |
| World & District Bible / Building Access Design / Building Catalog | City topology / building mechanics and state / candidate archetypes and briefs | Do not turn the compact fictional city into an unbounded location encyclopedia. |
| MVP Vertical Slice Brief / full-game world documents | One small MVP neighborhood / full-game candidate world design | MVP remains limited by `MVP.md`. |
| Item Framework / Item Catalog / Economy / Crafting / Agriculture | Proposed content schema / candidate item entries / custody and scarcity / recipe operations / food production | Static item definitions and mutable inventory quantities must remain separate. |
| Cross-System Matrix / Save-Load Design / Technical Architecture | State ownership and transactions / proposed full-game persistence / approved MVP-P0 technical authority | Do not create a second owner or let a Proposed full-game design override MVP architecture. |
| Zombie AI / Combat / Audio / Environment | Perception and behavior / combat resolution / sound output / environmental context | One gameplay event must not be duplicated or have its simulation meaning changed by audio mix. |
| QA Plan / Roadmap / Release Plan | Quality evidence / production stages / release gates | A plan or checklist is not evidence that a gate passed. |

## 4. Status vocabulary and approval rules

Approval, design coverage and evidence are separate status axes; never collapse them into one label.

**Approval status**
- **Approved / Canon:** explicitly approved product decisions or approved technical authority within its delegated boundary.
- **Proposed:** a candidate design or director recommendation awaiting the Product Owner's final review; repetition, cross-linking, committing or documenting it does not make it approved.
- **Open / Unknown:** an intentionally unresolved fact or decision. It may be a delegated design task, not necessarily a question the Product Owner must answer now.

**Design-coverage status**
- **Not started / In progress:** the system or document has not yet been fully specified.
- **Design-specified:** product behavior, ownership, core states, dependencies and material starting values are documented. The underlying values may still all be Proposed; this label does not mean Canon approval, implementation or successful testing.

**Evidence status**
- **Needs Validation:** a rule or value requires prototype, measurement, automated checks or documented evidence.
- **Implemented / Tested:** use only when the relevant code/build and test evidence exist. A completed document is not implementation evidence.

A specialist document may quote approved constraints while its new content remains Proposed. Under G-006, the design director may complete and reconcile Proposed recommendations without item-by-item approval pauses; the Product Owner reviews the consolidated package later. A full-game design package can be 100% design-specified while recommendations remain Proposed pending that review. Proposed status must never be represented as Approved Canon. Full-game design completion is not implementation, balance proof, QA completion or release approval.

## 5. Initial repository inventory and static checks

At the initial repository-organization baseline review (2026-12-29):

- 33 specialist documents are present: 31 full-game specialist documents and 2 MVP support documents.
- 16 core/operational documents are present, including the Persian GDD reading summary, this guide, the content identity contract, production readiness report and MVP acceptance traceability register.
- The root inventory contains 56 Markdown files: 33 specialist documents (31 full-game specialist documents and 2 MVP support documents), 16 core/operational documents, 4 full-game audit/roster/recovery/review records, 2 director/Product Owner review packets and 1 legacy audio overview retained for traceability.

**Current inventory update (2026-12-31):** the active branch contains 62 root Markdown files. The separate paragraph-level assurance effort is tracked in `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md`; DG-42 records 14/62 files complete and 48 remaining. The historical 56-file organization baseline above is retained for traceability and must not be confused with the current 62-file inventory or the separate historical W7.1 scan.

**Current execution status (DG-60 review, 2027-01-01):** DG-42's 14/62 and 48-remaining figures above are a historical checkpoint, not the current progress count. The latest verified checkpoint before this review is DG-59. Current documented design coverage is 99/100; W7.5 independent whole-package closure remains OPEN at 2/3. The active documentation-only work is the bounded W7.5 stable-ID occurrence/use-site inventory and exhaustive citation/section-endpoint reconciliation. Do not interpret the historical §6 work order as authorization to run validators, Godot, production simulations or implementation work; those remain separate gates and require their own approved scope.

- The 33 specialist files have been checked for presence, title/section structure and common unresolved-marker terms. Multiple focused semantic-audit passes have reconciled identified cross-document conflicts; the latest W7 source-to-target ledger remains explicitly partial.
- Source-level checks have confirmed the bounded 50-item and 18-building rosters and added checks for other domain-owned ID families. The focused Python validator now covers catalog and stable-ID crosswalks, but it has not yet been executed against a local repository checkout. Legacy candidate IDs and room/visual variants remain excluded from active building counts.

These checks are not yet a paragraph-by-paragraph proof of every system rule, a full executed repository validator result, a source-code audit, a runtime test, a balance test, or approval of Proposed content.

## 6. Work order after organization

1. Complete the remaining numeric and event review. The documentation-level identity/reference model is now in CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md; run the focused catalog and stable-ID validator against a repository checkout, reconcile any reported errors, and record its exact result before production data is locked.
2. Resolve only actual conflicts. Prefer the smallest correction in the lowest-authority document; escalate product identity/scope changes to the Product Owner.
3. For the current full-game GDD completion task, complete and reconcile the bounded full-game catalogs and system contracts now, using director recommendations where needed and retaining Proposed status for consolidated Product Owner review. Keep the fictional city compact and avoid unnecessary worldbuilding.
4. Preserve the separate implementation boundary: completing full-game design does not authorize full-game implementation or change the approved MVP 0.1 scope.
5. Validate with prototypes, automated checks, runtime tests, usability tests, and target-machine benchmarks when those activities are authorized and available.
6. Update the register and open-questions list with evidence, exact status, and links after each review.

## 7. Change-control boundary

This guide and its reading order do not:
- approve any Proposed content;
- change the GDD, Canon decisions, MVP scope, technical architecture, or production phase;
- authorize merges, runtime tests, or release actions;
- require all 33 specialist documents to be completed before MVP work.

The original GDD and specialist documents remain intact. Use this guide to navigate and prioritize review, not as a replacement specification.
