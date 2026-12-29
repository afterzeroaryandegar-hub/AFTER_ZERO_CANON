# AFTER ZERO — Specialist Document Register & Cross-System Consistency Review

- Status: **WORKING PRODUCTION REGISTER — REVIEWED AGAINST CURRENT MAIN BRANCH**
- Review date: 2026-12-29
- Repository: `afterzeroaryandegar-hub/AFTER_ZERO_CANON`
- Source baseline: `main` at `564cb68042febf2968c268ed323515dad33486fa`
- Completion update branch: `design/full-game-design-completion-2026-12-29`
- Root inventory at review: 45 Markdown files (31 specialist documents and 14 core/operational documents).
- Purpose: maintain the authoritative document map, identify coverage and duplication, record cross-system invariants and separate design readiness from implementation evidence.
- This register does not approve Proposed documents, change product decisions or expand MVP 0.1.

## 1. Authority model

### 1.1 Product authority

- `GDD.md` — product identity, experience and product-level requirements.
- `DECISIONS.md` — approved product decisions and governance.
- `MVP.md` — approved MVP 0.1 scope and acceptance criteria.
- `OPEN_QUESTIONS.md` — unresolved Product Owner decisions and delegated production tasks.
- `GAME_IDENTITY.md` — concise identity summary.
- `ROADMAP.md` — high-level production stages.

### 1.2 Approved technical authority

- `TECHNICAL_ARCHITECTURE.md` — approved P0/MVP technical architecture under delegated technical authority.
- `P0_EXECUTION_PLAN.md` — P0 execution plan and recorded evidence.
- `MACHINE_ENVIRONMENT.md` — target hardware and environment constraints.

These documents do not supersede product scope or imply that all future systems are implemented.

### 1.3 Specialist design authority

All documents in Section 2 are **WORKING DRAFT — PROPOSED; NOT CANON**, unless an explicit later approval is recorded.

- A Proposed document may refine details only within approved product constraints.
- Conflicts with GDD, DECISIONS or MVP must be corrected or escalated.
- No proposal becomes Approved through repetition, cross-reference, commit or implementation.
- No specialist document expands MVP 0.1.
- The technical architecture remains authoritative for current P0 implementation.
- Document completion is not implementation, balance validation, test evidence or release approval.

## 2. Specialist document register

| # | Document | Primary coverage | Status / boundary |
|---:|---|---|---|
| 1 | `AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md` | Crops, husbandry, food processing and food security | Proposed; no MVP expansion |
| 2 | `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` | Visual identity, environment/character art, animation, VFX and asset pipeline | Proposed; no MVP expansion |
| 3 | `AUDIO_MUSIC_SOUNDscape_BIBLE.md` | Music, ambience, sound events, zombie stimuli, accessibility and rights | Proposed; no MVP expansion |
| 4 | `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` | Building identity, interiors, access, occlusion, partial destruction and persistence | Proposed; no MVP expansion |
| 5 | `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` | Building/interior/landmark archetypes, room grammars and level briefs | Proposed; no MVP expansion |
| 6 | `CHARACTER_BIBLE.md` | Player/NPC identity, personality, memory, death and succession | Proposed; no MVP expansion |
| 7 | `COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md` | Combat, weapons, damage, injury, defense and balance | Proposed; no MVP expansion |
| 8 | `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` | Crafting, repair, construction, equipment and progression | Proposed; no MVP expansion |
| 9 | `CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md` | Sole-writer state ownership, transaction boundaries, persistence dependencies and compatibility | Proposed; no MVP expansion or schema change |
| 10 | `DIALOGUE_CONVERSATION_BIBLE.md` | Dialogue, NPC knowledge, tone, localization and VO | Proposed; no MVP expansion |
| 11 | `ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md` | Resources, scarcity, storage, trade and economy | Proposed; no MVP expansion |
| 12 | `FACTION_DOSSIERS.md` | Proposed faction identities, leaders and relationships | Proposed; no MVP expansion |
| 13 | `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md` | Community, factions, needs, work and autonomy | Proposed; no MVP expansion |
| 14 | `ITEM_RESOURCE_CONTENT_CATALOG.md` | Candidate item/resource roster, effects, provenance and integrations | Proposed; no MVP expansion |
| 15 | `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md` | Shared item schema, taxonomy, identity, stack/weight/condition and validation | Proposed; no MVP expansion |
| 16 | `MAIN_NARRATIVE_OUTLINE.md` | Main narrative structure, arcs, choices and endings | Proposed; no MVP expansion |
| 17 | `MAIN_QUEST_CATALOG.md` | Main quests and narrative lines | Proposed; no MVP expansion |
| 18 | `NARRATIVE_CONTENT_BIBLE.md` | Narrative principles, characters, factions, missions and endings | Proposed; no MVP expansion |
| 19 | `PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md` | Player/survivor skills, knowledge, training and succession interfaces | Proposed; no MVP expansion |
| 20 | `PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md` | Needs, health, injury, illness, infection and treatment | Proposed; no MVP expansion |
| 21 | `PRODUCTION_RELEASE_AND_LAUNCH_PLAN.md` | Demo, Early Access, 1.0, offline packaging and mod scope | Proposed; no MVP expansion |
| 22 | `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md` | Test strategy, MVP traceability, performance and quality gates | Proposed; no MVP expansion |
| 23 | `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md` | Cross-system save ownership, transactions, recovery and content compatibility | Proposed; no MVP expansion |
| 24 | `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` | Side quests and dynamic events | Proposed; no MVP expansion |
| 25 | `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` | Information architecture, HUD, input, accessibility, RTL and UI QA | Proposed; no MVP expansion |
| 26 | `VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md` | Driving, fuel, condition, cargo and logistics | Proposed; no MVP expansion |
| 27 | `WORLD_DISTRICT_BIBLE.md` | City structure, district families, buildings and resource context | Proposed; no MVP expansion |
| 28 | `WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md` | Weather, seasons, temperature, exposure and environment | Proposed; no MVP expansion |
| 29 | `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md` | Active/near/distant regional simulation | Proposed; no MVP expansion |
| 30 | `WORLD_TIMELINE_TRUTH_LEDGER.md` | Timeline, truth/knowledge/rumor boundaries | Proposed; no MVP expansion |
| 31 | `ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md` | Zombie perception, memory, pursuit, search and attack | Proposed; no MVP expansion |

## 3. Core and operational document register

| Document | Role | Authority |
|---|---|---|
| `README.md` | Repository purpose, governance and navigation index | Repository governance |
| `GAME_IDENTITY.md` | Concise product identity | Summary of approved GDD |
| `GDD.md` | Product design baseline | Product authority |
| `MVP.md` | MVP 0.1 scope and acceptance criteria | Approved |
| `DECISIONS.md` | Decision log | Approved decisions |
| `OPEN_QUESTIONS.md` | Open decisions and delegated work | Current issue register |
| `ROADMAP.md` | Production stages | High-level plan |
| `TECHNICAL_ARCHITECTURE.md` | P0/MVP technical architecture | Approved within delegated scope |
| `P0_EXECUTION_PLAN.md` | P0 work packages and evidence | Technical execution baseline |
| `MACHINE_ENVIRONMENT.md` | Target hardware/tool constraints | Environment reference |
| `SPECIALIST_DOCUMENT_REGISTER_AND_CONSISTENCY_REVIEW.md` | This index and cross-system review | Governance/reference only |
| `FULL_GAME_DESIGN_COMPLETION_BASELINE.md` | Integrated full-game design recommendations and production handoff; Proposed, not Canon | Delegated design baseline |
| `MVP_IMPLEMENTATION_EXECUTION_PLAN.md` | MVP implementation work packages and sequencing | Operational plan under MVP authority |
| `MVP_VERTICAL_SLICE_LEVEL_DESIGN_BRIEF.md` | Authored MVP vertical-slice space/layout requirements | MVP level-design brief |

## 4. Cross-system consistency review

This is a document-level review of authority boundaries and major system interfaces. It is not a line-by-line audit of every document, source-code audit or runtime test.

### 4.1 Product scope and technical phase
- GDD describes the full intended game.
- MVP.md restricts MVP 0.1 to one small connected neighborhood and a compact survival loop.
- TECHNICAL_ARCHITECTURE.md and P0_EXECUTION_PLAN.md govern the current P0/MVP implementation boundary.
- Full-game documents are not authorization to implement full systems during P0 or MVP.

### 4.2 UX and survival
- UI reads authoritative survival state; it does not own or calculate it.
- MVP HUD and survival fields are restricted to MVP.md.
- Full-game Fatigue, Exposure, Infection and other panels are not automatically MVP requirements.
- Avoid persistent meters for every system; the GDD rejects exhausting micro-management.

### 4.3 Audio and zombie perception
- Gameplay sound stimuli and audible sound assets are separate outputs of a validated gameplay event.
- Volume, mute, mix ducking and playback failure must not alter zombie hearing.
- Zombie perception owns detection and investigation; environment supplies weather context.
- Vehicle, door and structural events must use one event identity and avoid duplicate stimulus emission.

### 4.4 Environment and survival
- Environment owns weather, season and ambient conditions; Survival/Health owns exposure and health effects.
- Approved human thresholds remain cold danger below 5°C and heatstroke danger above 30°C.
- Crop thresholds must be crop-specific; human thresholds are not agricultural rules.
- Avoid parallel weather clocks or duplicate environmental modifiers.

### 4.5 Economy, items, crafting and agriculture
- Item definitions are static content; quantity/custody is mutable inventory or storage state.
- Inventory remains weight/capacity-based, not grid/slot-based.
- Economy/storage owns quantities, reservations and custody; crafting, agriculture and trade request transactions.
- Food safety and infection treatment remain separate domain rules.
- No universal currency, exact prices, final loot tables or production yields are approved.
- ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md defines shared schema/validation; ITEM_RESOURCE_CONTENT_CATALOG.md proposes candidate IDs/entries.
- Candidate item IDs now follow the framework's lowercase dotted convention; they remain Proposed and are not approved for shipped code or saves.

### 4.6 Vehicles and regional simulation
- Local driving and regional travel are separate simulation scales.
- Cargo custody exists in one authoritative location or an explicit in-transit state.
- Vehicle noise is a gameplay event consumed by zombie perception; audio mix is not simulation truth.
- Local actor movement must not be duplicated by abstract regional travel.

### 4.7 Narrative, factions, characters and succession
- Truth, character knowledge, belief and rumor remain distinct.
- Proposed faction names, leaders, histories and locations are not Canon.
- Character identity, skills, traits and knowledge are distinct state concepts.
- A successor does not automatically inherit the deceased character's personal skills; shared knowledge and teaching may preserve selected capability.
- Eligibility thresholds and detailed legacy mechanics remain proposed design work.

### 4.8 Art, animation and gameplay state
- Stylized Realistic 3D identity and elevated-oblique camera remain approved.
- Visual animation reflects authoritative gameplay state; it does not independently apply damage or item transfer.
- Destruction is partial and purposeful, not universal physics simulation.
- P0 placeholders are technical blockout, not final art approval.

### 4.9 Buildings, interiors and navigation
- Building identity/layout, access state, collision, navigation, camera visibility, audio and persistence are distinct responsibilities.
- Visual fading/transparency never changes collision or gameplay perception.
- Door access, collision, audio event and saved state must agree.
- Partial destruction is bounded; no global collapse simulation is implied.
- MVP remains a small authored neighborhood with only approved entry/exit and interaction behavior.

### 4.10 Skills, knowledge and progression
- Skills, knowledge, traits and temporary condition are separate concepts.
- Competence cannot bypass tools, materials, time, health or domain-specific rules.
- No XP/level system, skill tree or training feature is added to MVP.
- Community knowledge is not equivalent to copying one character's personal skill state.

### 4.11 Persistence and content compatibility
- TECHNICAL_ARCHITECTURE.md remains the approved MVP/P0 save authority.
- SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md is the existing Proposed full-product cross-system persistence design.
- No additional persistence specification is needed at present; the existing design and ownership matrix cover the document-level persistence contract.
- Every persistent field must have one authoritative owner; snapshots must occur at consistent transaction boundaries.
- Unknown schema/content versions fail safely; migrations are explicit, version-specific and tested.
- No schema or migration is authorized by a Proposed document.

### 4.12 QA and release governance
- Design readiness, implementation, test evidence and release readiness are separate states.
- P0, MVP, Demo, Early Access and 1.0 are distinct gates.
- Performance claims require measurements on the target machine and documented settings.
- Offline product scope remains controlling; no cloud/account/network dependency is introduced.
- Public release, pricing and commercial commitments require Product Owner approval.

## 5. Remaining unknowns, content choices and evidence gates

### Product/world
- The country and real-world coordinates are intentionally unnamed; the town is fictional. Greybridge is a working name, not a confirmed in-world proper noun.
- The compact five-area town structure and one-river geography are the Project Director's recommended baseline; exact map dimensions, building count and traversal time are production parameters for blockout/benchmark.
- Default scenario opening is specified as day 12 of early autumn, approximately 17°C, dry and partly cloudy with light wind; the 360-day internal calendar is proposed. Alternate scenarios may vary.
- Cause of collapse, origin of infection and exact timeline.
- Final named faction leaders, scenario-specific locations and relationships remain content proposals; not every candidate group must appear in every scenario.
- Named character biographies and personal outcomes remain scenario-authored content; the core cast roles and narrative functions are defined in the completion baseline.

### Systems/content/balance
- Exact survival, injury, treatment, combat and zombie balance values.
- Final item roster, item weights, stack limits, prices, loot tables and scarcity values.
- Food/crop/animal species, yields and production schedules.
- Trade valuation model and any exchange medium.
- Recipe catalog, construction modules and final skill taxonomy.
- Successor eligibility thresholds.
- Vehicle roster and driving parameters.
- Final building/landmark roster and level briefs.

### UX/audio/art
- Final UI layout, typography, icons and controller mappings.
- Initial language order and Persian numeral/font policy.
- Music palette, composer, VO scope and licensed asset inventory.
- Final color scripts, character designs and measured art budgets.

### Technical/release
- Free Agency Agents/orchestration workflow.
- Complete MVP benchmark on target hardware and later representative full-game benchmarks.
- Final graphics settings/resolution for the 40 FPS minimum / 50 FPS preferred goal.
- Demo content, release dates, store, price and regional pricing.
- Limited mod schema and support policy.

## 6. Coverage assessment and remaining work

The repository now has specialist design coverage for the major categories called out by GDD section 19: narrative/content, timeline, world/districts, factions/characters, quests/dialogue, simulation, survival/combat/zombies/environment, economy/crafting/vehicles/agriculture, buildings/interiors/landmarks, item/resource content, skills/knowledge, UX/audio/art, persistence, QA and release.

**Document-category coverage is substantially established. This does not mean systems are implemented, balanced, content-complete or validated.**

Remaining work is primarily:
1. preserve the deliberate unknowns and keep all delegated recommendations visibly Proposed unless they restate an already-approved decision;
2. select and freeze the default-scenario subset from the existing proposed catalogs, without requiring every candidate quest, faction or event in the first full release;
3. create representative playable prototypes and gather balance evidence for values that cannot be responsibly finalized on paper;
4. reconcile detailed system schemas, stable IDs, event contracts and persistence fields against the technical architecture before implementation;
5. build executable requirement-to-test traceability and gather target-machine performance evidence;
6. define Demo/EA/1.0 milestone content only after playable builds and production capacity are known;
7. complete a line-by-line numeric/ID/event/persistence audit before content freeze.

No new Product Owner question is raised by this register. Existing unresolved items remain in OPEN_QUESTIONS.md.

## 7. Change-control rules
- Keep specialist documents Proposed until explicit review/approval where required.
- Do not update DECISIONS.md merely to mirror a proposal.
- Update OPEN_QUESTIONS.md only for real Product Owner decisions or material unknowns.
- Update MVP.md only after explicit Product Owner approval.
- When a conflict is found, cite both source sections, describe impact and propose the smallest correction.
- Preserve historical decisions and supersede rather than silently erase.
- Record exact commit and content hash for significant accepted revisions.
- Maintain one primary specification per system; use catalogs/briefs as bounded companion deliverables, not duplicate authorities.

## 8. Review limitations

This review used the current root inventory and targeted reads of GDD, MVP, DECISIONS, OPEN_QUESTIONS, TECHNICAL_ARCHITECTURE, P0_EXECUTION_PLAN, README and specialist documents directly related to the latest deliverables. It is not a full line-by-line review of every paragraph in all 33 specialist documents, a source-code audit or a runtime test. The cross-system matrix is a coordination baseline; each system's exact field and event contracts still require implementation-time validation.

A deeper review should inspect all numeric rules, stable IDs, content references, persistence fields and event contracts before those schemas are implemented or content is locked.

## 9. Completion statement

The repository has a product authority layer, approved MVP and P0 technical baseline, and a broad Proposed specialist design set. Specialist documents remain distinct from implementation, balance validation, runtime tests and release approval.

No new product decision is approved by this register. **MVP 0.1 remains unchanged.**
| 32 | `MVP_VERTICAL_SLICE_LEVEL_DESIGN_BRIEF.md` | Compact MVP neighborhood topology, Safehouse, building/POI composition, zombie encounter routes and acceptance mapping | Proposed level brief; no MVP scope expansion |

| 33 | `MVP_IMPLEMENTATION_EXECUTION_PLAN.md` | Dependency-ordered P1–P5 MVP work packages, implementation gates, test mapping, risks and evidence ledger | Proposed execution plan; does not change MVP scope or phase status |


## 10. Design completion update — 2026-12-29

The prior sections 5–9 document the state before the delegated design-completion pass. The following update supersedes their Product Owner question and design-backlog interpretation where they conflict with the current completion baseline.

### 10.1 New integrated reference

`FULL_GAME_DESIGN_COMPLETION_BASELINE.md` consolidates the Project Director's recommended full-game design direction. It intentionally keeps the game compact and production-conscious. It does not replace the specialist specifications or amend approved product decisions.

### 10.2 Delegated design topics addressed

- Fictional setting: compact town of Greybridge (working name), unnamed country, one river, five broad areas and a limited landmark roster.
- Scenario set: three authored starts in one town—First Quiet Morning (default), Cold Shelter and Above the Market. Default opening is early-autumn day 12 in North Homes, approximately four months after collapse; internal calendar is 360 days.
- World scale: continuous, readable and intentionally bounded; no GTA-scale metropolitan sprawl.
- Narrative: five broad movements, a fragile local human network, four primary ending families plus succession and open-continuation overlays and player freedom to refuse involvement.
- History: concise collapse timeline; infection origin and definitive collapse cause remain intentional unknowns.
- Communities and cast: six reusable community concepts, a five-person proposed core cast with relationship/arc alternatives, and a default scenario with three substantial communities plus a loose courier network.
- Default content shortlist: 12 main-quest IDs, 8 side-quest candidates and 8 dynamic-event families selected from the existing proposed catalogs; remaining cards stay optional/alternate content.
- Gameplay: integrated direction for survival, infection, zombie behavior, combat, inventory, crafting, barter, agriculture, vehicles, community, legacy and regional simulation. Proposed first-release content is bounded to seven weapon roles, three vehicle roles (compact car, light utility van, rare heavy service vehicle), ten building archetypes, four crops, optional chickens/goats, eight practical crafting procedures, four facility types, six player-facing skills and roughly 25–40 persistent survivors across the default scenario.
- Presentation: minimal HUD, small primary screen set, early English/Persian localization planning, readable stylized-realistic art and gameplay-led sound.
- Experience defaults: 12x normal time, proposed 24x fast-forward and 60x sleep; three difficulty presets that do not alter infection rules; English/Persian first-localization recommendation; stylized-realistic visual direction; restrained adaptive cinematic-ambient music; text-first dialogue with limited contextual vocals.
- Production: bounded 12/8/8 default content shortlist, content priorities, balancing classifications, performance constraints and design-completion gates.

### 10.3 Current status distinctions

| Area | Status after this pass |
|---|---|
| Product identity and approved decisions | Approved; unchanged |
| MVP 0.1 scope | Approved; unchanged |
| Integrated full-game design direction | Consolidated recommendation baseline |
| Specialist system details and content entries | Existing domain documents remain Proposed where marked |
| Numeric balance | Requires playable prototype and repeatable evidence |
| Performance target | Requires benchmark on representative hardware |
| UX/accessibility | Requires usability and localization QA |
| Save/restore and succession | Requires executable validation |
| Demo / Early Access / 1.0 readiness | Requires build, QA evidence and production review |

### 10.4 Remaining work is evidence-driven, not a new Product Owner questionnaire

The remaining work is to prototype and validate the proposed baseline, resolve actual contradictions discovered by deeper numeric/ID/event review, and gather performance, persistence, usability and QA evidence. The deliberate narrative unknowns are not defects and must not be filled with invented certainty.

No implementation, runtime test, benchmark, balance pass or release gate is claimed by this documentation update.

### 10.5 Additional delegated rules closed in this pass

- Survival/medical: proposed deterministic Fatigue interpolation; bounded injury-to-capability mapping; non-overlapping General Illness effects; one-doctor/one-station treatment capacity; two-step facility time reductions; strict same-timestamp infection/treatment ordering; two independent candidate opportunities for special medicine per valid World Seed.
- World/buildings: five-area compact town is the only default geography; medical/security/outskirts remain functions inside those areas. Ten building archetypes and 6–8 useful landmarks bound level production; exact placement and blockout remain production tasks.
- Narrative content: 12 main-quest candidates, 8 side-story candidates and 8 dynamic-event families selected for the default scenario. Selection means eligibility, not guaranteed appearance or mandatory completion.
- Community/economy: three substantial default communities plus a loose courier network; barter and recorded obligations rather than universal currency; emergency medical triage follows urgency and likely benefit, not wealth or membership.
- Content: seven weapon roles, three vehicle roles (compact passenger car, light utility van, rare heavy service vehicle), four crops, optional chickens/goats, eight practical crafting procedures, four facility types and six player-facing competencies.

Additional targeted cross-document closure in the current pass:
- Item/recipe identity: all eight recipe IDs were checked against the item catalog; reusable cooking-vessel and rain-collector container tools now have explicit catalog IDs; boiled water produces one canonical safe-water item rather than a duplicate treated-water ID.
- Combat and production identity: all seven weapon roles map to stable item IDs and exactly three ammunition compatibility families; four crop plots and two optional animal-group archetypes map to shared catalog outputs; all three vehicle archetypes consume the one shared `item.material.fuel` class.
- World/time: the Truth Ledger now describes the town as small and compact rather than medium; the 360-day calendar, season offsets, scenario day-of-year and days-since-collapse are explicitly separate.
- Scenario/narrative: three scenario start-state envelopes now define core player state, guaranteed support, relative stock/threat constraints and hard exclusions; the default quest catalog now has an explicit dependency graph, world-fact convergence rule for MQ-14 and scenario availability manifest schema.
- Economy/UX: local scarcity bands have proposed coverage-day thresholds; English/Persian language fallback and locale-specific numeral rules are defined as Proposed defaults.
- Combat/survival: combat now uses the approved Fatigue need plus transient action commitment/recovery; no separate persistent or regenerating Stamina pool is implied by weapon costs, overload penalties, skills or UI.

Further delegated details closed in the same pass:
- Water/crafting: the small rain collector is bounded to 20 L, installs one rigid 20 L container as a consumed structural component, and stores untreated water until a valid treatment transaction. Boiled water uses one canonical safe-water ID; the reusable cooking vessel is a tool, while the installed rigid container is a separate consumed structural material.
- Calendar/persistence: scenario time now has one explicit `world_year_index` + `world_day_of_year` + `days_since_collapse` contract under SimulationClock ownership. The three scenario pairs (192/120, 318/246, next-year 35/323) now share one implied collapse anchor at year 0, day 72.
- Progression: six player-facing skills use five proposed bands on a hidden 0–100 scale; the neutral player starts at 25/100 in each skill, with no class or specialization. Skill-derived efficiency and waste effects have proposed caps.
- Community scale: the 25–40 unique survivor budget is allocated across three communities and unaffiliated residents; Relay Network contacts and five core cast members are counted within that population, not added twice.
- World/UX: the compact town has a 6–9 minute edge-to-edge walking blockout target; English is the proposed source language, Persian the first-class initial localization, with locale-aware numerals and OS-locale fallback.
- Economy: local scarcity bands have explicit Proposed coverage-day thresholds and exclude reserved/in-transit stock.
- Quest content: the eight selected side quests now have explicit default resource/transaction contracts mapped to catalog IDs and owning systems; no quest may create free stock, bypass treatment capacity, or invent a generic repair cost.
- Dynamic events: all eight selected event families now have minimum causal payload schemas, owner boundaries, resolution/expiry conditions and shared idempotency/notification rules; per-instance actor/location/resource records remain content authoring.
- Character identity: the five proposed core cast members now use the Character Bible's stable `CHR_NPC_001`–`CHR_NPC_005` records, and narrative/quest/faction references use those IDs rather than display names as persistent keys.
- World identity: the five compact-town areas now have stable `district.def.*` definitions, the seven landmark instances use stable placement keys, and quest/event location contracts reference world IDs rather than localized labels.
- Route identity/persistence: the six base town connections now have stable `route.def.*` IDs and per-world `route.inst.*` instances; mutable access state, cause and version are owned by Navigation/World and persisted without saving derived navmesh.
- Agriculture data: crop seed units now map to 10 m² plot increments; cabbage/carrot have narrow early-autumn windows for SCN-01; poultry/goat feed IDs, daily ration defaults and shared safe-water consumption are explicit.
- Food data: the approved +35 Hunger ration and +40 Thirst/L safe-water anchors are preserved; other food items now have Proposed use profiles, fresh/staple substitution groups and one normalized simple-meal recipe input contract.
- Scenario stock: all three starts now have explicit carried-item IDs plus bounded home/container stock manifests, including freshness/safety states and exclusions for guaranteed firearms, ammunition, special medicine and high-tier loot.
- Character content: the five proposed core characters now have compact dossiers covering motivation, limitations, knowledge boundaries, relationships, arcs, death/absence handling and initial competency bands; the canonical CHR_NPC_001–005 IDs are used consistently.
- Narrative continuity: the central narrative hypothesis is selected as a Proposed production baseline (personal survival → human network/community → future/legacy) without adding a definitive collapse cause, villain or forced leadership path. The five-character start-availability matrix now covers SCN-01/02/03.
- Knowledge provenance: reusable knowledge definitions now distinguish personal acquisition (`know.*`), personal belief (`belief.*`), institutional knowledge (`know.org.*`) and institutional claim (`claim.org.*`). Ten proposed character seed records and eight default network/community seed records are mapped to explicit knowledge definitions, confidence and freshness rules; scenario-specific source/location instance IDs and timestamps remain content data.
- Dynamic-event content: the eight selected event families now have default-scenario seed templates with causal eligibility, actor requirements, location anchors, resource owners and outcome boundaries. Exact world-seed instance IDs and resource/actor payloads remain to be populated from actual scenario state.
- Quest availability: SCN-01/02/03 now share an explicit initial manifest: MQ-01 eligible, MQ-02 replaced by MQ-01, MQ-03/04/05/06/07/08/09/10/11/12/13/14/15 delayed until their own causal facts, and MQ-16 always player-choice-only.
- Dialogue: the proposed production defaults now specify a compact text-first dialogue panel, vertical choices rather than a radial wheel, normal 12x time during dialogue, explicit time costs only for committed actions, limited contextual VO/barks and durable memory categories.
- Localization: the Dialogue Bible now defines stable `LOC_<DOMAIN>_<OWNER_ID>_<CONTENT_ID>_<FIELD>` keys, named variables, per-release version/status and English fallback rules; Persian remains first-class with RTL/bidi validation. Per-string assignment and translation are production content.
- Numeric consistency: the 360-day calendar's early-autumn crop windows now use year-days 181–195; fuel supports 0.05 L fractional quantities so 0.25 L recipes and vehicle consumption/refueling share one exact volume model.
- Time control: the proposed 24x fast-forward tier is documented as safe/low-pressure only, disabled by combat/immediate danger; sleep/rest remains 60x and is interrupted by a credible threat.
- Combat/health: the Combat document now uses the same Minor/Serious/Critical injury taxonomy, capability penalties and treatment durations as the Survival/Health authority; the conflicting Moderate/Severe tiers and automatic-death wording were removed.
- Zombie AI: a first-playtest envelope now bounds sight, footstep/impact/gunfire/vehicle/alarm hearing, weather attenuation and last-known search duration; all values remain Proposed and require fairness/performance playtests.
- Inventory: the proposed 25 kg normal carry capacity (15 kg base +10 kg standard pack), 30 kg pickup ceiling and single overloaded penalty model are aligned across the completion baseline, item catalog and UX display.
- Static identity audit: all 45 Markdown files in the Canon repository were scanned across 22 ID families; the scan found zero unresolved literal references and closes the repository-wide stable-ID reference pass. The checked definitions include 70 catalog item IDs/references, comprising 62 physical full-game item definitions with proposed mass/stack/condition data and 8 non-instantiable MVP placeholders or category/fallback references, one separate searchable-container identity and two non-item food recipe profiles, 8 recipes, 5 named characters, 6 factions, 16 main quests, 16 side quests, 16 event families, 8 narrative threads, 7 narrative roles, 3 scenarios, 14 Truth Ledger entries, 6 ending IDs, 5 districts, 6 route definitions, 27 building archetypes, 9 landmark definitions, 6 player skills, 4 crops, 2 animal groups and 3 vehicle archetypes. The remaining persistence work is field-level owner/record validation and executable save/restore evidence, not unresolved literal ID references.
- Controls/performance: UX now has a Proposed remappable keyboard/mouse and controller default map. QA now defines a reproducible 1280×720 Low / Godot 4.8 Compatibility benchmark profile, 40 FPS minimum / 50 preferred, 30 FPS 1% low and p95 ≤33.3 ms proposed gates; no benchmark result is claimed.
- Persistence ownership: the Cross-System Matrix and Save/Load registry now use explicit single-writer boundaries for Building vs Construction, Vehicle vs Logistics, personal vs institutional knowledge, Narrative vs character belief, gameplay sound stimuli vs Audio playback, and Combat hit resolution vs durable Health outcomes. Character personal knowledge/belief and faction institutional knowledge/claim now have separate stable record-ID schemas, provenance fields, and explicit no-automatic-propagation rules.
- Regional simulation: a proposed compact-town cadence is now defined: Level A 1-second active simulation, Level B 5 in-game-minute relevant/nearby updates, and Level C 1 in-game-hour macro updates, with exact deadline processing and no double-advancement across fidelity transitions.
- Food/economy: proposed Hunger restoration is now assigned to ration (+35 approved), packaged meal (+40), preserved portion (+25), prepared meal (+35) and safe raw produce/fresh ingredient (+10 per 0.25 kg); dry staples/raw animal products use the existing preparation conversion and do not create a second nutrition system. The proposed full-game snapshot manifest also lists durable records and transient/derived exclusions for every major owner; executable schema and restore validation remain evidence gates.

These are proposed production defaults, not new approved Canon. MVP.md, DECISIONS.md and GDD-approved anchors were not changed. The design package is more fully specified at the content-contract level, but the remaining work is exact per-container and per-event data authoring, a complete line-by-line ID/persistence audit, prototypes, usability, performance and release evidence.
