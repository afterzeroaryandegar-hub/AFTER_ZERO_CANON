# AFTER ZERO — Specialist Document Register & Cross-System Consistency Review

- Status: **WORKING PRODUCTION REGISTER — REVIEWED AGAINST CURRENT MAIN BRANCH**
- Review date: 2026-12-29
- Repository: `afterzeroaryandegar-hub/AFTER_ZERO_CANON`
- Branch: `main`
- Purpose: identify the current document set, authority boundaries, coverage, cross-system dependencies and remaining production gaps.
- This register is an index and consistency review. It does not approve any Proposed document or change MVP 0.1.

## 1. Authority model

### 1.1 Canonical authority

The following files control product truth and approved scope:
- `GDD.md` — product identity, experience, product-level systems and requirements.
- `DECISIONS.md` — approved decisions and governance.
- `MVP.md` — approved MVP 0.1 scope and acceptance criteria.
- `OPEN_QUESTIONS.md` — unresolved decisions and delegated production tasks.
- `GAME_IDENTITY.md` — concise identity summary.
- `ROADMAP.md` — high-level production stages and evidence-backed status.

### 1.2 Approved technical authority

- `TECHNICAL_ARCHITECTURE.md` — approved P0/MVP technical architecture under delegated technical authority.
- `P0_EXECUTION_PLAN.md` — P0 execution plan and recorded evidence.
- `MACHINE_ENVIRONMENT.md` — target machine and environment constraints.

These documents do not supersede product scope or imply that all future systems are implemented.

### 1.3 Specialist design authority

All specialist design documents listed in Section 2 are **WORKING DRAFT — PROPOSED; NOT CANON**, unless a later explicit approval is recorded. They are production design inputs, not product approvals.

Rules:
- A Proposed document may refine implementation detail only within approved product constraints.
- Conflicts with GDD, DECISIONS or MVP must be corrected or escalated.
- No proposal becomes Approved by repetition, cross-reference, commit or implementation.
- No specialist document expands MVP 0.1.
- Technical details can be adopted only within delegated technical authority and the applicable approved architecture boundary.

## 2. Current specialist document register

The current root inventory contains 42 files. The following 31 are specialist design documents:

| # | Document | Primary coverage | Status / boundary |
|---:|---|---|---|
| 1 | `NARRATIVE_CONTENT_BIBLE.md` | Narrative principles, characters, factions, missions, events, endings | Proposed; full-game |
| 2 | `WORLD_TIMELINE_TRUTH_LEDGER.md` | Timeline, truth/knowledge/rumor separation | Proposed; full-game |
| 3 | `WORLD_DISTRICT_BIBLE.md` | City structure, district families, buildings, landmarks, resources | Proposed framework; geography unknown |
| 4 | `FACTION_DOSSIERS.md` | Proposed faction identities, leaders, relationships and claims | Proposed; names and leaders not Canon |
| 5 | `CHARACTER_BIBLE.md` | Player/NPC identity, personality, memory, death and succession | Proposed detail; approved player identity retained |
| 6 | `MAIN_NARRATIVE_OUTLINE.md` | Main narrative structure, arcs, choices and endings | Proposed; full-game |
| 7 | `MAIN_QUEST_CATALOG.md` | Main quests and narrative lines | Proposed; outside MVP |
| 8 | `DIALOGUE_CONVERSATION_BIBLE.md` | Dialogue, NPC knowledge, tone, localization and VO rules | Proposed; outside MVP |
| 9 | `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` | Side quests and dynamic events | Proposed; outside MVP |
| 10 | `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md` | Active/near/distant regional simulation | Proposed; distant simulation outside MVP |
| 11 | `FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md` | Community, factions, needs, work, relations and autonomy | Proposed; full-game |
| 12 | `ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md` | Resources, scarcity, storage, trade and economy | Proposed; full-game |
| 13 | `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` | Crafting, repair, construction, equipment and progression | Proposed; full-game |
| 14 | `COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md` | Combat, weapons, damage, injury, defense and balance | Proposed; MVP implementation remains limited by MVP.md |
| 15 | `PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md` | Needs, health, injury, illness, infection and treatment | Proposed; MVP only includes approved base survival slice |
| 16 | `ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md` | Perception, memory, pursuit, search, attack and movement | Proposed; MVP uses one bounded archetype |
| 17 | `WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md` | Weather, seasons, temperature, exposure and environment | Proposed; full weather/season simulation outside MVP |
| 18 | `VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md` | Driving, fuel, condition, cargo, passengers and logistics | Proposed; vehicles outside MVP |
| 19 | `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` | Information architecture, HUD, input, accessibility, RTL and UI QA | Proposed; MVP subset only |
| 20 | `AUDIO_MUSIC_SOUNDscape_BIBLE.md` | Music, ambience, sound events, zombie stimuli, accessibility and rights | Proposed; MVP essential audio only |
| 21 | `AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md` | Crops, husbandry, food processing, wild supply and food security | Proposed; outside MVP |
| 22 | `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` | Visual identity, environment/character art, animation, VFX and asset pipeline | Proposed; MVP/P0 placeholders remain bounded |
| 23 | `QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md` | Test levels, MVP traceability, performance, release quality gates | Proposed process; actual test evidence remains separate |
| 24 | `PRODUCTION_RELEASE_AND_LAUNCH_PLAN.md` | Demo, Early Access, 1.0, offline packaging, monetization and mod scope | Proposed; no release authorization |
| 25 | `SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md` | Save ownership, transactions, recovery, content versions and compatibility | Proposed; MVP architecture unchanged |
| 26 | `BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md` | Building identity, interior tiers, access, occlusion, partial destruction, persistence and level-design handoff | Proposed; MVP remains a small authored neighborhood |
| 27 | `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md` | Shared schema, taxonomy, stack/weight/condition rules, ownership, distribution and validation framework | Proposed framework; no final roster or numeric balance approved |
| 28 | `ITEM_RESOURCE_CONTENT_CATALOG.md` | Candidate item/resource roster, domain profiles, effects, provenance, integration and MVP candidate subset | Proposed; entries and IDs are not approved content |
| 29 | `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` | Building/interior/landmark archetypes, room types, points of interest and candidate level briefs | Proposed; no city geography or final location roster approved |
| 30 | `CHARACTER_SKILLS_LEARNING_PROGRESSION_DESIGN.md` | Player/survivor capabilities, skill learning, teaching, role suitability and generational knowledge | Proposed; no MVP skill tree or XP progression |

## 3. Core and operational document register

| Document | Role | Current authority |
|---|---|---|
| `README.md` | Repository purpose, governance and index | Repository governance |
| `GAME_IDENTITY.md` | Concise product identity | Summary of approved GDD |
| `GDD.md` | Product design baseline | Product authority |
| `MVP.md` | MVP 0.1 scope | Approved |
| `DECISIONS.md` | Decision log | Approved decisions |
| `OPEN_QUESTIONS.md` | Open decisions and delegated work | Current issue register |
| `ROADMAP.md` | Production stages and status | High-level plan |
| `TECHNICAL_ARCHITECTURE.md` | P0/MVP technical architecture | Approved within delegated scope |
| `P0_EXECUTION_PLAN.md` | P0 work packages and evidence | Technical execution baseline |
| `MACHINE_ENVIRONMENT.md` | Target hardware and tool constraints | Environment reference |

## 4. Cross-system consistency review

This review checks the main boundaries represented in the current documents. It is a document-level consistency check, not an implementation audit.

### 4.1 Product scope and technical phase

**Consistent boundary:**
- GDD describes the long-term game.
- MVP.md restricts MVP 0.1 to one small connected neighborhood and a compact survival loop.
- TECHNICAL_ARCHITECTURE.md uses a single authored neighborhood and bounded single-zombie architecture.
- P0_EXECUTION_PLAN.md excludes production gameplay systems and full save/load from P0.

**Required rule:** no full-game system document may be interpreted as authorization to implement that system during P0 or MVP unless MVP.md explicitly includes it.

### 4.2 UI and survival state

**Consistency rule:**
- UI reads authoritative survival state; it does not calculate or own it.
- MVP HUD includes Health, Hunger and Thirst as required by MVP.
- Full-game UI candidates such as Fatigue, Exposure and Infection details are not automatically MVP requirements.
- GDD's full-product HUD direction must be reconciled with the MVP boundary at implementation time.

**Risk to watch:** do not surface a persistent meter for every system and recreate the micro-management burden the GDD explicitly rejects.

### 4.3 Audio and zombie perception

**Consistency rule:**
- Gameplay sound stimuli and audible sound assets are separate outputs of one validated gameplay event.
- Audio volume, mute, mix ducking and playback failure must not change zombie hearing.
- Zombie perception owns detection and investigation rules.
- Environment supplies wind/rain/fog context under approved rules.
- Vehicle design's engine/alarm behavior and Audio Bible's event architecture must use the same event identity and single-writer contract.

**Risk to watch:** duplicated stimulus emission from both an actor animation event and an audio emitter.

### 4.4 World environment and survival

**Consistency rule:**
- Environment owns weather, season and ambient conditions.
- Survival/health owns player exposure and resulting health effects.
- Approved human temperature boundaries remain below 5°C for cold danger and above 30°C for heatstroke danger.
- Crop suitability, if implemented, uses crop-specific rules and must not reuse human thresholds as crop thresholds.
- Fog affects sight; wind and heavy rain can mask hearing according to the approved design; thunder is not a targeted zombie lure.

**Risk to watch:** parallel weather clocks or duplicate environmental modifiers in several systems.

### 4.5 Economy, crafting, agriculture and storage

**Consistency rule:**
- Economy/storage owns item quantity, custody, reservations and spoilage.
- Crafting and agriculture request validated transactions; they do not directly mutate stock.
- Harvest, processing, trade, animal feeding and transport must be idempotent.
- Food production uses multiple complementary sources and is not mandatory.
- No universal currency or exact market price has been approved.

**Risk to watch:** separate spoilage clocks or duplicate food stock in farm, settlement and inventory state.

### 4.6 Vehicles, world simulation and logistics

**Consistency rule:**
- Local driving is a full-game system outside MVP.
- Longer group travel may be represented through regional simulation, but must not duplicate local actor movement.
- Cargo custody must exist in exactly one location or in-transit state.
- Vehicle noise is emitted by vehicle state and consumed by zombie perception; the sound mix is not the simulation source.

**Risk to watch:** simultaneous local and abstract travel completion, causing duplicated movement or cargo.

### 4.7 Narrative, factions, characters and succession

**Consistency rule:**
- Truth, character knowledge, belief and rumor remain distinct.
- Proposed faction names, leaders and locations are not Canon.
- Character memory and relationship state must survive death/absence according to the narrative and persistence rules.
- The successor is selected from eligible survivors under the approved hybrid model; eligibility thresholds remain open design work.
- Personal skills/traits are not copied automatically to the next generation; collective knowledge and training may influence growth.

**Risk to watch:** a quest or faction document silently turning a Proposed character or world-history claim into a fact.

### 4.8 Art, animation and gameplay state

**Consistency rule:**
- Approved Stylized Realistic 3D identity and elevated-oblique camera remain controlling.
- Visual damage and animation must reflect authoritative gameplay state.
- Animation events must not independently apply damage, item transfer or other gameplay effects.
- Destruction remains partial and purposeful.
- P0 placeholders are technical blockout, not final visual direction.

**Risk to watch:** visual animation showing a hit or destruction that gameplay did not validate.

### 4.10 Content catalog and persistence compatibility

**Consistency rule:**
- Static item definitions are separate from mutable runtime inventory/stock.
- Stable IDs and content versions are language-independent and do not depend on display names.
- Inventory remains weight/capacity-based; no slot-grid model is introduced.
- Economy/storage owns stock quantity, custody and spoilage; producers request transactions.
- The approved MVP save envelope remains unchanged.

**Risk to watch:** item IDs or balance fields copied independently into recipes, loot tables, UI and save records.

### 4.11 Persistence and content compatibility

**Consistency rule:**
- TECHNICAL_ARCHITECTURE.md remains the approved MVP save baseline.
- Full-game persistence proposals cannot add schema fields or migrations to MVP by implication.
- Every persistent field has one authoritative owner; snapshots occur at consistent transaction boundaries.
- Unknown versions fail safely; migration is explicit, version-specific and non-destructive.
- Preferences and gameplay saves remain separate.

**Risk to watch:** a system document inventing its own save clock, duplicate stock field or restore side effect.

### 4.12 Building, interior access and destruction

**Consistency rule:**
- Building identity and authored layout are content; access, collision, navigation, visibility, audio and destruction remain separate owned concerns.
- Visual fading/transparency never changes collision, line of sight or gameplay access.
- Door state, interaction, sound, collision and persistence must resolve to one authoritative state.
- Partial destruction is bounded and purposeful; no universal collapse simulation is implied.
- MVP remains limited to the small authored neighborhood and approved entry/exit interactions.

**Risk to watch:** a visual-only wall fade being mistaken for a gameplay opening, or a destructible component invalidating a required route.

### 4.13 Character skills and succession

**Consistency rule:**
- Character skills, knowledge, traits and attributes remain distinct concepts.
- Practical capability informs task suitability but does not override health, tools, time or materials.
- The next generation does not copy the previous character's personal skill state; collective records and teaching may support learning.
- No XP/level system or skill screen is added to MVP.

**Risk to watch:** duplicate skill values in Character, Crafting and Community records, or progression that makes succession meaningless.

### 4.14 Content catalog and building brief overlap

The repository currently contains parallel Proposed building/landmark catalog documents and more than one Proposed item catalog/framework. They are not separate approvals. Before production data authoring, compare schemas, choose one primary source per domain, merge useful unique material and mark superseded drafts clearly. Do not allow duplicate IDs or conflicting content rosters.

### 4.15 QA and release governance

**Consistency rule:**
- QA evidence is separate from design readiness.
- P0 completion, MVP completion, Demo readiness, Early Access readiness and 1.0 readiness are separate gates.
- Performance claims require measurements on the actual target machine and documented settings.
- The product remains offline; no cloud/account/network dependency is introduced.
- Public release and commercial commitments require Product Owner approval.

**Risk to watch:** using a successful smoke test or a documentation milestone as proof of release readiness.

## 5. Known open decisions and unknowns

**Additional content-schema consistency risk:** `ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md` proposes lowercase dotted IDs, while `ITEM_RESOURCE_CONTENT_CATALOG.md` currently uses uppercase category-prefixed IDs. Both remain Proposed. A single convention must be selected and validated before any IDs are used in source code, shipped content, or saves; no convention is approved by this register.


The following remain open or unknown in the current reference set; this register does not resolve them:

### Product/world
- exact city, country, geography and real-world climate;
- city map scale, final district boundaries and landmark roster;
- exact starting season, date and opening weather;
- cause of collapse, origin of infection and exact historical timeline;
- final names, leaders, locations and relationships of major factions;
- exact main character roster and narrative canon.

### Systems/balance
- exact values and curves for survival, injury, treatment, combat and zombie perception;
- item catalog, loot distribution and scarcity values;
- exact food/crop/animal roster, yield and production schedule;
- trade valuation model and whether any shared exchange medium is useful;
- crafting recipe catalog, skills and construction modules;
- exact successor eligibility thresholds and failure path;
- exact vehicle roster and driving parameters.

### UX/audio/art
- final UI layout, typography, icons and controller mappings;
- initial language order and Persian numeral/font policy;
- final music palette, composer and VO scope;
- final color scripts, character designs and measured art budgets.

### Technical/release
- orchestration tool choice and free workflow;
- target-machine benchmark results for the complete MVP and later full game;
- final graphics settings/resolution used for the 40 FPS minimum / 50 FPS preferred target;
- Demo content, release dates, store, price and regional pricing;
- final limited-mod schema and support policy.

## 6. Coverage assessment and remaining document work

The current set covers the major specialist output categories explicitly called for by GDD section 19, including dedicated building/interior, persistence, item/resource, and character progression design contracts:
- narrative and content;
- timeline and world knowledge;
- city, districts and faction/character design;
- quest and dialogue content;
- world simulation;
- survival, combat, zombie behavior and environment;
- economy, crafting, construction and vehicles;
- agriculture and food production;
- UX/UI, accessibility and localization;
- audio and music;
- art, animation and visual production;
- QA and performance;
- production and release planning.

This means the **document-category coverage is substantially established**, not that the game systems are implemented or balanced.

### 6.1 Remaining work is primarily evidence/content production

The next deliverables should focus on:
1. a versioned item/resource/content catalog with stable IDs and ownership;
2. a building/interior/landmark catalog and level-design briefs;
3. a compact player progression/skills specification if the full-game design confirms it adds value beyond the existing character and crafting documents;
4. detailed save/content schemas and compatibility policy that reconcile proposed system state with the approved MVP save architecture (a cross-system persistence design baseline now exists);
5. executable test traceability and real target-machine benchmark evidence;
6. milestone-specific Demo/EA/1.0 scope baselines after playable builds exist.

These are identified as candidate gaps, not as evidence that any specific feature has already been approved.

## 7. Change-control rules

- Keep all specialist documents Proposed until reviewed and explicitly approved where required.
- Do not update DECISIONS.md merely to mirror a proposal.
- Update OPEN_QUESTIONS.md only when a real Product Owner decision or material unknown needs tracking.
- Update MVP.md only after explicit Product Owner approval.
- When a conflict is found, cite both source sections, describe impact and propose the smallest correction.
- Preserve historical decisions and supersede rather than silently erase.
- Record the exact commit and content hash for significant accepted document revisions.

## 8. Review limitations

This review is based on the current repository inventory and the authority/section-level contents retrieved for the core sources and the new specialist deliverables. It is not a line-by-line re-review of every paragraph in all 24 specialist documents, nor a source-code audit or runtime test.

A later deep consistency pass should inspect every cross-reference, numeric rule, stable ID, persistence field and system event contract after the relevant implementation schemas exist.

## 9. Completion statement

The current Canon repository has a defined product authority layer, approved MVP and P0 technical baseline, and a broad specialist design set. The documents remain distinct from implementation, test evidence, balance validation and release approval.

No new product decision is approved by this register. MVP 0.1 remains unchanged.


| 29 | `CHARACTER_SKILLS_LEARNING_PROGRESSION_DESIGN.md` | Practical skills, learning, training, delegation and generational knowledge | Proposed; no XP tree or MVP skill system |
| 30 | `BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md` | Building/interior/landmark archetypes, room grammars and level briefs | Proposed; overlaps with row 31; consolidate before production |
| 31 | `BUILDING_LANDMARK_CONTENT_CATALOG_AND_LEVEL_BRIEFS.md` | Building/landmark content taxonomy, stable IDs and level briefs | Proposed; overlaps with row 30; consolidate before production |
