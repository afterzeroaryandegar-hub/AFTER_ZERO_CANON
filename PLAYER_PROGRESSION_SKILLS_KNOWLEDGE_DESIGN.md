# AFTER ZERO — Player Progression, Skills & Knowledge Design

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: approved `GDD.md`, `DECISIONS.md`, `MVP.md`; character and skill principles in `CHARACTER_BIBLE.md`; crafting/equipment interfaces in `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md`.
- Related systems: Survival/Medical, Combat, Economy, Crafting, Agriculture, Community Management, Narrative, UX/UI, Legacy/Succession and Persistence.
- Purpose: define a coherent, grounded progression model for the player and reusable competency model for survivors without introducing an unapproved RPG level/XP structure.
- Scope: competencies, skills, knowledge, traits, learning, practice, training, specialization, limits, NPC capability, inheritance/legacy boundaries, UI, persistence, balancing and QA.
- MVP boundary: this document does **not** add a skill tree, XP system, level progression, unlock economy or character advancement feature to MVP 0.1.
- All structures and effects below are proposals. Exact skill lists, thresholds, rates, bonuses and unlocks require playtesting and approval where they affect product direction.

## 1. Purpose and design philosophy

AFTER ZERO is about an ordinary survivor becoming more capable through experience, learning, preparation and relationships. Progression should make that journey tangible without turning the player into a superhero or replacing survival decisions with a numerical power curve.

The system must support:
- practical competence earned through meaningful use and learning;
- knowledge that can be acquired from people, records and observation;
- distinct strengths and limitations among survivors;
- useful specialization without mandatory classes;
- equipment and preparation as alternatives to raw character statistics;
- continuity of community capability when individuals are absent or die;
- readable and fair feedback about what a character can and cannot do.

### 1.1 Governing principles

1. **Competence over levels:** the player becomes better at defined activities, not globally more powerful.
2. **Use with purpose:** repeated meaningful practice may improve a skill; repetitive exploit loops must not.
3. **Knowledge is not capability:** knowing a procedure does not supply materials, tools, physical ability or time.
4. **Traits are not skills:** enduring tendencies and personal attributes should not be confused with learned proficiency.
5. **Bounded effects:** skill advantages improve reliability, options or efficiency within tested limits; they must not erase danger.
6. **Multiple paths:** equipment, preparation, assistance, knowledge and player tactics remain valid alternatives to specialization.
7. **No mandatory class:** character creation does not lock the player into a profession or role.
8. **Human limits:** injury, fatigue, exposure, stress and equipment condition can constrain performance.
9. **Community value:** survivor competencies create meaningful roles, but no NPC becomes an all-purpose solution.
10. **MVP restraint:** no full progression system is required to prove the MVP loop.

## 2. Authority and non-goals

### 2.1 Approved direction carried forward

- The player begins as an ordinary survivor without a mandatory heroic background.
- Character appearance can be customized; appearance does not itself imply mechanical skill.
- Survivors have physical, psychological, personality and skill characteristics at the design-direction level.
- Core character identity is relatively stable; some characteristics can change through experience.
- Community members can hold useful responsibilities and contribute to collective resilience.
- Death is permanent and may remove skills/roles, with social and practical consequences.
- Long-term play includes generational continuity and succession where eligible.

### 2.2 This document does not approve

- a universal character level;
- an XP bar or numeric XP currency;
- a mandatory skill tree;
- a class, profession or fixed background;
- exact skill names, number of skills or level caps;
- permanent stat inflation;
- supernatural abilities or combat superpowers;
- a requirement that all skills can be mastered by one character;
- a new MVP feature or expanded MVP scope.

## 3. Conceptual model

Keep four concepts separate.

| Concept | Meaning | Example |
|---|---|---|
| Trait | Relatively persistent personal tendency or attribute | cautious, patient, resilient |
| Skill | Practiced capability in a defined activity | first aid, maintenance, marksmanship |
| Knowledge | Information or learned procedure the character understands | a repair method, route information, recipe |
| Condition | Temporary or contextual state affecting performance | fatigue, injury, fear, exposure |

A character can know how to perform a procedure but lack the required tool. A skilled character can perform poorly while injured or exhausted. A trait may influence learning or behavior but must not replace a skill.

## 4. Competency domains

The following domains are candidate groupings, not a locked final skill roster.

### 4.1 Survival and fieldcraft

Potential competencies:
- field awareness and route assessment;
- shelter and weather preparation;
- safe water handling;
- food handling and basic preparation;
- navigation and orientation;
- concealment and noise discipline.

Avoid turning basic survival into a set of arbitrary unlock gates. Essential actions should remain accessible; competence may improve efficiency, reliability or available options.

### 4.2 Medical care

Potential competencies:
- first aid;
- wound assessment;
- treatment preparation;
- medical diagnosis where the design supports it;
- treatment support and care coordination.

Medical skill must not alter approved infection rules. General medicine cannot cure Zombie Infection; special medicine follows its own approved treatment logic. Skill cannot invent medicine or bypass required treatment items.

### 4.3 Combat and defense

Potential competencies:
- melee handling;
- firearm handling;
- defensive positioning;
- weapon maintenance;
- threat awareness.

Competence should support control, handling consistency or tactical options within bounded ranges. It must not grant implausible aim, automatic hits, immunity or a mandatory combat advantage over stealth/escape.

### 4.4 Crafting, construction and repair

Potential competencies:
- general fabrication;
- tool use;
- mechanical repair;
- electrical repair;
- construction;
- equipment maintenance;
- food processing.

Crafting owns recipe validation and resource transactions. Skill can affect eligible procedures or bounded outcome quality, but cannot create inputs, skip required tools or bypass work time.

### 4.5 Agriculture and animal care

Potential competencies:
- cultivation;
- soil and crop care;
- animal handling;
- food preservation;
- harvest and processing.

These skills remain full-game proposals. Species, crop yields and production formulas belong to Agriculture content and balancing.

### 4.6 Social and organizational competencies

Potential competencies:
- negotiation;
- mediation;
- leadership;
- teaching;
- logistics and planning;
- morale support.

These should influence the quality or options of an interaction only when the relevant system has a clear, testable contract. A high social skill must not mind-control NPCs or guarantee agreement.

### 4.7 Recommended player-facing skill set — Proposed

Keep the player's visible skill set to six broad competencies:
1. **Fieldcraft:** scavenging efficiency, route reading, practical stealth and safe field handling.
2. **Medical Care:** diagnosis and ordinary injury care; it never bypasses the approved zombie-infection treatment rules.
3. **Melee:** handling, spacing, consistent action recovery and safe use of close-range weapons.
4. **Firearms:** handling, recoil control and reload discipline; it never guarantees hits or removes ammunition/noise costs.
5. **Repair & Fabrication:** practical tool use, equipment repair and simple workshop procedures.
6. **Food Production:** cultivation, harvest, food processing and optional basic animal care.

Keep negotiation, leadership, teaching and logistics primarily as contextual character/NPC competencies and relationship outcomes—not a player-facing Charisma or leadership stat. Dialogue choices, evidence, commitments and prior behavior determine trust and cooperation.

**Stable skill IDs — Proposed:**

| Player-facing competency | Stable ID |
|---|---|
| Fieldcraft | `skill.fieldcraft` |
| Medical Care | `skill.medical_care` |
| Melee | `skill.melee` |
| Firearms | `skill.firearms` |
| Repair & Fabrication | `skill.repair_fabrication` |
| Food Production | `skill.food_production` |

These IDs are content identities, not unlock names or player-facing strings. Display names and translations may change without changing saved skill identity. No additional player-facing skill is implied by the internal sub-competencies above.

Do not add a character level, XP bar, class selection, attribute point allocation or large skill tree. The five proficiency bands in section 5.1 are sufficient for player communication; sub-competencies may remain internal to survivor simulation.

## 5. Skill representation

### 5.1 Proposed abstract proficiency bands

Use a small number of human-readable bands rather than a long numeric ladder:

- **Unfamiliar:** no meaningful practice or instruction.
- **Basic:** can perform simple, low-risk procedures with clear guidance.
- **Practiced:** can perform routine tasks with reasonable reliability.
- **Competent:** can handle common complications and work more independently.
- **Specialized:** can perform selected advanced procedures or teach basic methods.

These are descriptive bands. Retain exactly five bands. For a hidden normalized internal skill value of 0–100, use these Proposed thresholds: Unfamiliar 0–19; Basic 20–39; Practiced 40–59; Competent 60–79; Specialized 80–100. The player-facing UI shows only the band and relevant practical feedback, never a numeric XP bar.

### 5.2 Optional internal representation

Use a bounded internal value from 0 to 100 mapped to the Proposed bands above. The neutral default-scenario player begins at 25 (Basic) in all six visible competencies; no starting specialization or biography is implied. Character-specific NPC profiles may differ according to authored history and observed capability. Numeric thresholds and the neutral start value remain Proposed tuning defaults and may be adjusted only from repeatable progression tests.

### 5.2.1 Starting-state and progression safeguards — Proposed

- All six player-facing competencies start at the same neutral Basic baseline in the default scenario; the player does not receive a hidden class, profession or special destiny.
- A competency cannot unlock a recipe, medical treatment or combat action unless its owning system explicitly declares that requirement.
- Skill may modify only the specific task fields declared by that system. Do not apply a global all-actions speed bonus.
- Initial prototype ceiling for any one skill-derived efficiency bonus is 15%; initial prototype ceiling for skill-derived material waste reduction is 10%. These are aggregate caps across skill and related passive modifiers, not additive bonuses per sub-skill.
- Skill cannot override missing tools, missing materials, unavailable staff, unsafe conditions, invalid knowledge, route access, infection deadlines or player input.
- Training and teaching require a capable instructor, time, a valid learning method and the learner's availability. Reading a manual may grant procedural knowledge without automatically granting high practical proficiency.
- Repeating a zero-risk action cannot generate progress. Progress requires meaningful participation, a non-trivial outcome and a per-activity learning cooldown; exact gain and cooldown are prototype-tuned.

### 5.3 Skill effects

Possible effect categories:
- unlock a clearly justified advanced procedure;
- reduce error probability within a bounded range;
- improve diagnosis or identify a failure cause;
- reduce material waste only where a real process supports it;
- improve task duration within a capped range;
- allow instruction of another survivor;
- reveal additional interaction options;
- improve consistency under adverse conditions.

A skill should not grant all of these effects by default. Each skill needs a specific effect contract.

## 6. Learning and improvement

### 6.1 Learning sources

A character may improve through:
- meaningful practice;
- supervised training;
- instruction from a capable survivor;
- reading or studying a relevant manual;
- guided experimentation;
- completing a challenging task with feedback.

### 6.2 Meaningful practice

Practice counts only when:
- the action requires the relevant competency;
- the character meaningfully participates;
- the action is not trivially repeatable without cost or risk;
- the outcome provides useful evidence of learning;
- the character has the time and condition to learn.

Repeatedly activating a harmless interaction must not grant unlimited progress.

### 6.3 Diminishing returns

Improvement should become slower as competence increases. Advanced proficiency requires more varied, demanding or supervised experience than basic proficiency. Exact curves remain balancing work.

### 6.4 Learning from failure

Failure may teach something when the character can identify the cause. Repeated identical failure without changed conditions should not grant repeated progress. Critical injuries or catastrophic mistakes must not become the optimal training method.

### 6.5 Training

Training requires:
- an instructor or valid learning source;
- time and a safe/appropriate context;
- required tools/materials if practical exercises need them;
- trainee eligibility and attention;
- a bounded learning outcome.

Training must not instantly transfer mastery. It may improve fundamentals or unlock a supervised procedure.

## 7. Knowledge and procedural unlocks

Knowledge records represent what a character has learned, not what they physically possess.

Knowledge sources may include:
- manuals and documents;
- direct instruction;
- observation;
- experiments;
- mission or world discoveries;
- community records.

Use the Proposed stable ID form `knowledge.<domain>.<topic>` for reusable knowledge definitions; a character's acquisition is a separate `know.<character_id>.<domain>.<sequence>` record and an institution's acquisition is a `know.org.<faction_id>.<domain>.<sequence>` record, both referencing that definition. Personal belief records use `belief.<character_id>.<domain>.<sequence>`; institutional claims use `claim.org.<faction_id>.<domain>.<sequence>`. Do not use a character display name or localized topic label as the persistent key.

A knowledge definition should declare:
- stable definition ID and version;
- topic/domain;
- acquisition source;
- character or community scope;
- prerequisites;
- procedures or information unlocked;
- confidence/reliability where uncertainty is meaningful;
- persistence and transfer policy.

### 7.1 Personal versus shared knowledge

Some knowledge is personal (a remembered route or observed event); some may become shared through teaching, records or community communication. The system must not automatically give every survivor every fact.

A manual may remain a physical inventory item while its contents, once studied, become a persistent knowledge record. Losing the manual does not automatically erase learned knowledge unless an authored narrative rule explicitly says otherwise.

### 7.2 Knowledge reliability

Information may be incomplete, outdated or mistaken. Narrative truth, rumors and character belief remain governed by the World Timeline Truth Ledger and Narrative systems. A skill does not make false information true.

### 7.3 Initial reusable knowledge-definition registry — Proposed

These definitions are available to personal and institutional records. They describe what a record means; they do not grant every character or faction the knowledge automatically.

| Definition ID | Scope | Transfer policy | Default freshness / limit |
|---|---|---|---|
| `knowledge.medical.basic_triage` | Personal; may be institutionally taught | Teachable with a capable instructor and valid practice | No automatic time expiry; capability may still be limited by skill/tools |
| `knowledge.infection.bite_case_correlation` | Personal or institutional observation | Shareable only with source and uncertainty preserved | Confidence capped at Medium; never implies knowledge of infection origin or cure |
| `knowledge.utility.local_pump_maintenance` | Local/site-specific | Teachable and recordable through a valid maintenance log | Stales when the relevant installation is modified or materially damaged |
| `knowledge.utility.generator_isolation` | Personal/site-specific | Teachable with a valid safety procedure | Stales when the generator/electrical configuration changes |
| `knowledge.route.old_bridge_last_seen` | Personal/local route observation | Shareable with timestamp, route and source | Stale after 2 world-days unless reverified |
| `knowledge.route.alternate_crossing_last_seen` | Personal/local route observation | Shareable with timestamp, route and source | Stale after 2 world-days unless reverified |
| `knowledge.community.public_needs` | Institutional/community | Shareable within declared community access policy | Revalidate after 1 world-day or any major stock/population change |
| `knowledge.community.active_agreements` | Institutional/community | Shareable to parties with a valid access path | Invalidated by agreement completion, breach, expiry or amendment |
| `knowledge.shelter.school_layout` | Personal/local building knowledge | Shareable by direct report or recorded map | Stales only after a structural/access change |
| `knowledge.repair.basic_tool_safety` | Personal/practical procedure | Teachable through supervised practice | No automatic time expiry; does not grant advanced repair competence |

**Registry rules**
- Each acquisition record references one definition ID and records its own source, scope, confidence, location and verification time.
- The same definition may be known by several characters/factions, but each acquisition is a separate record with its own provenance and freshness.
- A definition never stores current world truth, current inventory quantity or current route passability. Those facts remain with their authoritative owner systems.
- New knowledge definitions require a stable ID, clear scope, transfer policy, staleness rule and a testable player-facing consequence; do not create a definition for a vague rumor or flavor-only sentence.

## 8. Traits and personal attributes

Traits describe tendencies, not direct skill ranks. Candidate trait dimensions may include:
- patience;
- caution;
- confidence;
- sociability;
- adaptability;
- stress response;
- physical resilience.

Do not turn every personality descriptor into a hidden modifier. A trait should exist mechanically only if it changes a meaningful behavior or choice and can be explained through observation.

### 8.1 Trait change

Core identity is relatively stable. Traits may shift slowly after repeated, consequential experiences, but:
- no arbitrary trait flip after a single event;
- no opaque punishment for normal play;
- no constant trait micromanagement;
- changes require traceable causes;
- social and narrative effects should remain proportionate.

## 9. Physical capability and condition

Physical capability is not a skill. Strength, endurance, mobility, injury and fatigue should be owned by Character/Survival/Health systems.

A skilled character may still be unable to perform a task while severely injured. A less-skilled character may succeed with more time, assistance or a better tool. Do not duplicate condition penalties in both the skill and health systems.

## 10. Player progression experience

### 10.1 No forced class path

The player should be able to pursue exploration, combat, stealth, trade, community leadership, agriculture or crafting without selecting a mandatory class at character creation.

### 10.2 Breadth and specialization

A character may develop broad basic competence and selected specializations. Full mastery of every domain should not be assumed. Specialization creates identity and trade-offs without making non-specialists useless.

### 10.3 Avoid vertical power creep

Progression should primarily:
- improve reliability;
- expand practical options;
- reduce avoidable waste;
- improve preparation and diagnosis;
- enable teaching or delegation;
- support distinct play styles.

It should not make the player immune to common threats, remove survival pressure, or render equipment/resources irrelevant.

### 10.4 Progression feedback

The player should understand:
- what action contributed to learning;
- what has improved;
- what remains beyond current capability;
- whether a task requires knowledge, skill, tool, resource, time or assistance;
- why an attempted procedure failed.

Avoid constant pop-ups and XP notifications. Progression feedback should be contextual and low-noise.

## 11. Survivor competency model

### 11.1 Individual capability profile

Each survivor may have:
- a limited set of relevant skills;
- knowledge records;
- personal traits;
- physical capability and current condition;
- current responsibilities and workload;
- willingness/availability for teaching or assigned tasks.

Not every survivor needs a full skill vector across every domain. Use role-relevant data and abstract inactive survivors.

### 11.2 Specialist limits

A specialist should have meaningful expertise and limitations. No NPC should:
- solve all medical problems;
- repair every system;
- excel at all combat styles;
- produce unlimited resources;
- be available regardless of injury, fatigue, location or assigned work.

### 11.3 Community capability

Community capability is the aggregate of people, tools, facilities, knowledge, supplies and time. It is not a hidden global skill score that creates output without a responsible actor or process.

When a specialist dies or is absent:
- their individual skill is lost from active workforce;
- community records/manuals may preserve some knowledge;
- trained survivors may retain learned procedures;
- work orders may pause, reassign or fail according to capability requirements;
- the loss should be meaningful but not arbitrarily catastrophic.

## 12. Teaching and knowledge transfer

Teaching requires a capable instructor and a learner with time and access to the relevant materials. Teaching can transfer foundational knowledge and improve a skill gradually.

A teaching contract should define:
- instructor competency threshold;
- learner eligibility;
- subject/knowledge ID;
- session duration;
- required location/materials;
- maximum learner count;
- expected outcome band;
- interruption/failure behavior.

No instant duplication of specialized expertise. Teaching cannot transfer personal memories, traits, physical ability or unverified beliefs as objective truth.

## 13. Legacy, death and succession

The approved legacy direction allows continued play through an eligible successor and preserves community history. This progression proposal must support that without creating an automatic transfer of the deceased character's abilities.

On character death:
- the deceased's personal skills and traits remain part of the historical record;
- physical items and equipment follow world/inventory custody rules;
- community knowledge remains only if it was recorded, taught or otherwise shared;
- the successor retains their own existing capabilities;
- the successor may learn from surviving people, records and facilities;
- no skill level is copied merely because the previous character was the leader.

The succession system owns eligibility and character control. This document only defines competency continuity.

## 14. UI and player communication

The character/progression interface should present:
- relevant competencies and proficiency bands;
- recent meaningful learning;
- known procedures and manuals;
- task requirements and reasons for failure;
- available instructors or training opportunities where appropriate.

It should not present:
- unexplained hidden modifiers;
- excessive decimal precision;
- a mandatory XP bar;
- a large skill tree full of tiny percentage upgrades;
- traits as moral judgments or identity labels.

All text must use localization keys and support variable length, accessibility and RTL layouts. The UI should prioritize information relevant to the current action.

## 15. Persistence and versioning

### 15.1 Persist authoritative character data

Candidate persistent data:
- skill IDs and proficiency state;
- knowledge IDs and versions;
- trait state only where mechanically/narratively relevant;
- learning history only where required for deterministic progression or narrative;
- training/work order references;
- character ID and schema version.

Do not persist UI display state, transient learning notifications or derived aggregate community scores as authoritative facts.

### 15.2 Proposed SkillState

```text
SkillState
  character_id
  skill_id
  definition_version
  proficiency_state
  learning_progress
  last_meaningful_practice_reference
```

### 15.3 Proposed KnowledgeState

```text
KnowledgeState
  knowledge_id
  definition_version
  holder_scope
  holder_id
  acquisition_source
  confidence_state
  acquired_world_time
```

Exact field requirements must be reconciled with the project's approved save architecture before implementation.

### 15.4 Determinism and restore

- Learning events must have stable identity or idempotent processing.
- Repeated restore must not grant the same learning twice.
- A missing skill/knowledge definition must fail safely and preserve recoverable state.
- Content updates must not silently reset character proficiency.
- Migration requires an explicit old/new mapping and regression tests.

## 16. Balance and validation

### 16.1 Balance principles

- A skill advantage must be noticeable but not mandatory.
- Equipment, tools, preparation and assistance should remain competitive alternatives.
- Basic survival remains accessible without specialist progression.
- Specialization should create choices, not permanent punishment.
- The strongest skill effect should not remove the core risk of its domain.
- The system must not demand repetitive grinding.
- Player and NPC skill models should share concepts without forcing identical simulation cost.

### 16.2 Required tests

| Area | Test |
|---|---|
| Meaningful practice | Repetitive no-risk action cannot farm unlimited progression |
| Learning | Valid practice/instruction grants one bounded learning event |
| Failure | Repeated identical failure does not farm progress |
| Knowledge | Manual acquisition and studying are separate from physical inventory |
| Skill/condition | Injury/fatigue penalties are applied once, not duplicated |
| Crafting | Skill cannot bypass inputs, tools, time or transaction validation |
| Medical | Skill cannot bypass infection treatment rules |
| Combat | Skill does not create automatic hits or remove tactical choices |
| NPC | Specialist capability is limited by location, condition, tools and workload |
| Teaching | Knowledge transfer is gradual and requires a valid instructor |
| Death | Personal capability is not automatically inherited |
| Succession | Successor retains their own state and can learn from community sources |
| Save/load | Repeated restore does not grant duplicate learning |
| UI | Progression is understandable without excessive notifications |
| Performance | Inactive characters use bounded/abstract updates |

## 17. MVP 0.1 boundary

No skill progression, XP, training, specialization, player class, skill tree, knowledge-unlock economy or survivor competency simulation is required for MVP 0.1.

MVP uses only the direct player controls, movement, interactions, survival needs, basic threat responses and inventory behavior specified in `MVP.md`. Do not add skill modifiers to the MVP merely because this document defines a full-game framework.

If a test requires a deterministic player action, use a fixed baseline rather than an unapproved skill progression layer.

## 18. Open design work

The proposed player-facing progression model is defined:
- Six competencies: Fieldcraft, Medical Care, Melee, Firearms, Repair & Fabrication, and Food Production.
- Five descriptive proficiency bands: Unfamiliar, Basic, Practiced, Competent and Specialized.
- No character level, XP bar, class selection, attribute point allocation or large skill tree.
- Social/leadership/logistics competencies remain contextual NPC capabilities, not player-facing Charisma stats.
- Personal skill is not automatically inherited. Knowledge may transfer only through teaching, records or direct experience; shared community capability belongs to institutions and available people.

Remaining validation work:
- Tune practice/teaching pace and proficiency thresholds through representative playtests.
- Validate that low proficiency remains usable and that specialization creates options rather than mandatory power.
- Validate UI readability and notification frequency.
- Measure CPU and save-data costs for the intended survivor population.

These are prototype/evidence gates, not unresolved Product Owner questions. Escalate only if a proposal changes the ordinary-survivor premise, removes class freedom, changes approved legacy/succession rules or expands MVP scope.

## 19. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain authoritative.
- `CHARACTER_BIBLE.md` owns character identity, personality, relationships and narrative continuity.
- This document proposes the player/NPC competency framework.
- `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` owns crafting/equipment procedure interfaces and must not independently invent a conflicting skill system.
- Survival, Combat, Medical and Community systems own their domain effects.
- All proposed skill lists, bands and effects remain Proposed until reviewed.
- No change to code, save schema or MVP is authorized by this document.

---

**End of document.**
