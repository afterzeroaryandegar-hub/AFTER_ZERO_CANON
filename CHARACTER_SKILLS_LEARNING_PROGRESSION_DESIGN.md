# AFTER ZERO — Character Skills, Learning & Progression Design

- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: GDD.md, DECISIONS.md, MVP.md and CHARACTER_BIBLE.md.
- Related systems: Community Management, Crafting/Construction, Combat, Survival/Medical, Agriculture, Economy, Narrative and Persistence.
- Scope: player and survivor capability, skill representation, learning, practice, teaching, role suitability and generational knowledge transfer.
- MVP boundary: this document does **not** add a skill tree, XP system, character levels or progression UI to MVP 0.1.

> This document proposes a grounded capability model for the full game. It does not approve a final skill list, exact numerical levels, XP curves, perks, classes or mandatory progression gates.

## 1. Purpose

AFTER ZERO includes a large cast of survivors with different experience, capabilities, limitations and responsibilities. Skills should make people meaningfully different and allow learning over time without turning the game into a conventional level-grinding RPG.

The system should:
- represent practical capability in recognizable domains;
- support player and NPC differences;
- make practice and training meaningful;
- allow survivors to specialize without becoming one-dimensional;
- connect skill to task quality, time, risk and resource efficiency;
- support delegation and community autonomy;
- preserve character identity across death and succession;
- allow knowledge to benefit future generations without copying one person's personal skill state;
- remain readable and low-maintenance for the player.

## 2. Authority and constraints

### 2.1 Approved product foundations

- Survivors have individual physical, psychological and personality traits.
- Survivors have skills, needs, health, injuries, relationships and memory.
- The player may lead a community or delegate leadership to a capable survivor.
- NPCs generally cooperate; disobedience is exceptional and tied to serious risk or conflict.
- The player can delegate routine work and should not micromanage every task.
- Death is permanent; a qualified successor may continue the community's history.
- The next generation does not automatically inherit the previous character's personal skills and traits.
- Teaching, recorded knowledge, collective experience and training infrastructure may influence successor development.
- The product favors controlled realism and meaningful decisions over unnecessary simulation.

### 2.2 Not approved here

This document does not approve:
- a universal XP/character-level system;
- a fixed skill tree or perk grid;
- exact skill names, count, numerical ranges or progression rates;
- class/archetype locks;
- mandatory grinding;
- skill checks that block all alternate approaches;
- automatic skill inheritance across generations;
- exact survivor training schedules or instructor capacity;
- an MVP skill system.

## 3. Design principles

1. **Capability, not character level:** skills describe what a person can do, not an overall power score.
2. **Practice has context:** learning comes from relevant action, instruction or structured experience.
3. **Competence has limits:** a high skill does not remove tool, health, time, material or environmental constraints.
4. **Specialization creates trade-offs:** experts are valuable but remain human and dependent on others.
5. **No mandatory grind:** progress should emerge from meaningful play and community work.
6. **NPC capability is legible:** the player can understand who is suitable for a task and why.
7. **Delegation over micromanagement:** assign goals and priorities; the system handles routine work.
8. **Personal skill is not collective knowledge:** distinguish individual capability from community records and training.
9. **Generational continuity is earned:** institutions and teaching preserve knowledge, not a copied character sheet.
10. **Performance-aware simulation:** distant skill progression uses bounded aggregate updates.

## 4. Capability model

Proposed separation into four layers:

### 4.1 Attributes

Broad personal characteristics that influence multiple tasks. Candidate domains:
- physical capacity;
- coordination/dexterity;
- perception/attention;
- composure/stress tolerance;
- social communication.

These are broad descriptors, not a final attribute list. Avoid turning attributes into a large collection of hidden modifiers.

### 4.2 Skills

Learned practical capabilities tied to task families. Examples may include:
- field survival;
- medical care;
- melee/ranged handling;
- repair;
- construction;
- food production;
- negotiation/trade;
- leadership/coordination.

The final taxonomy should be compact and avoid splitting one intuitive capability into many tiny skills.

### 4.3 Knowledge

Information a character has learned or recorded:
- known recipes/procedures;
- route and location knowledge;
- medical or technical instructions;
- faction/world information;
- task-specific discoveries.

Knowledge is not automatically equivalent to skill. Knowing a procedure does not guarantee the ability to perform it safely or efficiently.

### 4.4 Traits and preferences

Personality, motivation, habits, relationships and preferences belong to the Character Bible. They may influence willingness, stress response or preferred work, but must not be duplicated as skill values.

## 5. Skill representation

### 5.1 Proposed skill record

A skill record may contain:
- stable skill ID;
- current capability band or value;
- confidence/recency where relevant;
- experience basis or practice history;
- known special procedures;
- training eligibility;
- version.

Exact numeric range is unresolved. The design should prefer a small set of readable bands if continuous values do not improve player decisions.

### 5.2 Skill bands

A proposed qualitative model:
- Unfamiliar;
- Basic;
- Capable;
- Skilled;
- Expert.

These labels are candidates only. They should map to clear, tested performance differences and not become arbitrary status labels.

### 5.3 Avoid false precision

The player usually needs to know whether a survivor is suitable for a task, not whether their skill is 63.7 or 64.2. Exact numeric values may remain internal if they improve simulation, while UI shows meaningful bands and task outcomes.

## 6. Task capability evaluation

A task should evaluate multiple factors:
- required capability;
- skill level;
- relevant attribute;
- health and injury;
- available tool and condition;
- materials and location;
- time pressure;
- environmental conditions;
- task complexity and risk;
- assistance or supervision.

Skill is one factor, not an override for all constraints.

### 6.1 Outcomes

A task may produce differences in:
- completion time;
- quality or reliability;
- resource waste;
- injury or failure risk;
- ability to perform advanced variants;
- need for supervision.

Do not make low-skill characters fail trivial tasks repeatedly. Basic survival actions should remain broadly accessible unless the task is genuinely specialized or dangerous.

### 6.2 Transparent task assignment

When assigning a survivor, the UI should communicate:
- whether the task is possible;
- whether the person is suitable;
- the major known constraint;
- expected time or quality band if the system can estimate it;
- whether another worker or tool would materially help.

Avoid exposing opaque AI scores or a large matrix of hidden modifiers.

## 7. Learning and practice

### 7.1 Learning sources

Proposed sources:
- performing relevant tasks;
- supervised practice;
- formal instruction by a capable survivor;
- studying recorded manuals or notes;
- repeated exposure to a specific procedure;
- learning from a meaningful failure or discovery.

### 7.2 Practice quality

Progress should depend on:
- relevance of the action;
- task difficulty;
- success and feedback;
- instructor quality, if present;
- available equipment and safe practice conditions;
- repetition diminishing returns.

Do not grant large skill increases for trivial repeated actions that can be automated or exploited.

### 7.3 Learning without grinding

- A single task should not be repeated solely to fill a bar.
- Progress should be gradual and contextual.
- The player should not need to monitor individual XP.
- The game may summarize meaningful growth at suitable moments.
- Some advanced procedures may require knowledge, tools or instruction rather than endless practice.

### 7.4 Failure and learning

Failure may provide information or limited learning when it is meaningful, but it must not reward reckless repeated failure more than successful practice. A failed task does not automatically increase skill.

## 8. Teaching and community training

### 8.1 Instructor model

A potential instructor must:
- possess sufficient capability;
- have time and availability;
- be in a suitable location;
- have access to required materials or tools;
- be willing/authorized to teach under community rules.

Teaching consumes time and may reduce the instructor's availability for other tasks.

### 8.2 Training work order

Proposed lifecycle:
1. requested;
2. eligibility validated;
3. instructor/learner assigned;
4. scheduled;
5. in progress;
6. completed or interrupted;
7. resulting capability/knowledge committed once.

Training state must persist and must not duplicate progress after save/load.

### 8.3 Community training capacity

Training capacity may depend on:
- number of capable instructors;
- suitable facilities;
- learning materials;
- available time;
- community priorities;
- security and environmental conditions.

Avoid requiring a formal school for every basic skill. Informal mentorship should remain possible where the setting supports it.

### 8.4 Player participation

The player may learn from others and teach where their capability supports it. The system should not require the player to manually schedule every lesson. High-level priorities and meaningful training choices are sufficient.

## 9. Specialization and role suitability

Skills should help communities distribute work:
- medical care;
- security and watch;
- repair and maintenance;
- construction;
- food production;
- scouting and navigation;
- trade and negotiation;
- logistics and leadership.

These are role families, not rigid classes. A survivor may perform multiple roles, but time, capability and availability constrain simultaneous work.

### 9.1 No hard class lock

- No survivor is permanently locked to one profession.
- A person may perform basic tasks outside their specialty.
- Specialized work may require a minimum capability or supervision.
- Tools and context matter alongside skill.
- The player can choose a different path from their starting capabilities.

### 9.2 Skill scarcity

A community may lack an expert in a critical domain. This should create planning choices:
- recruit or protect a specialist;
- train an existing survivor;
- seek outside services;
- use a lower-quality but valid method;
- defer the task.

Do not create a hard softlock where a single dead NPC permanently removes all access to a core system without alternatives.

## 10. Leadership and social capability

Leadership and negotiation may be represented through a mix of skill, traits, relationships, reputation and current legitimacy.

Do not reduce leadership to a single skill score. Authority depends on:
- trust;
- demonstrated competence;
- responsibility history;
- relationships;
- community values;
- current crisis and decision context.

A technically skilled leader may still lack legitimacy. A respected mediator may not be the best logistics planner.

## 11. Health, injury and skill performance

Health and injury systems remain authoritative for physical capability. Skills do not override physical limits.

Rules:
- an injury may restrict specific actions where the health system defines that consequence;
- fatigue or stress effects must follow approved survival/character rules;
- skill should not arbitrarily reduce injury consequences;
- recovery does not automatically erase skill;
- temporary incapacity is distinct from permanent loss of learned capability;
- visual/animation feedback must match the actual restriction.

Do not create additional medical penalties in this skill document.

## 12. Death, succession and generational knowledge

### 12.1 Personal capability does not transfer

The next player character does not inherit the previous character's exact personal skills, attributes, personality or relationships automatically. This is an approved product constraint.

### 12.2 Collective knowledge

The community may preserve:
- written manuals;
- recipes and procedures;
- maps and route notes;
- training records;
- institutional routines;
- workshop and medical infrastructure;
- teaching capacity.

These can influence learning and successor development, but do not grant instant mastery.

### 12.3 Successor development

A successor may benefit from:
- access to teachers;
- community knowledge;
- established facilities;
- recorded procedures;
- prior investment in training;
- relationships with capable survivors.

The successor's personal capability remains their own. Exact inheritance bonuses or starting bands are unresolved and must be tested.

### 12.4 Loss of specialists

When an expert dies or leaves:
- active work orders must reassign, pause or fail according to explicit rules;
- unique knowledge may be lost if it was never recorded or taught;
- the community should retain valid records and shared infrastructure;
- a replacement path should exist for essential functions where reasonable.

Do not make every expert's death irrelevant; loss must matter without creating arbitrary dead ends.

## 13. UI and player feedback

The full-product UI should show capability in context:
- survivor summary;
- task suitability;
- relevant skills;
- training/teaching availability;
- knowledge records;
- active training or work orders.

Rules:
- show only skills relevant to the selected task or character review;
- use clear qualitative bands where possible;
- distinguish known knowledge from practical capability;
- explain why a survivor is unavailable;
- do not create a permanent XP bar or daily training checklist;
- surface meaningful growth through concise feedback.

MVP 0.1 does not require skill screens or training UI.

## 14. Persistence and versioning

Persist only durable capability and learning state:
- stable character ID;
- skill IDs and values/bands;
- learned knowledge IDs;
- active training work orders;
- instructor/learner references;
- training progress basis;
- relevant history needed for continuity.

Rules:
- static skill definitions are versioned content;
- runtime skill state is owned by the character/progression system;
- community records own shared knowledge repositories;
- UI does not own or save skill state;
- unknown skill IDs fail safely;
- migrations are explicit and non-destructive;
- training completion is idempotent;
- the approved MVP save schema is unchanged.

## 15. Performance and simulation

- Skill evaluation should be event-driven, not recalculated expensively every frame.
- Distant survivors use aggregate capability and scheduled task outcomes.
- Do not simulate detailed learning ticks for every NPC continuously.
- Practice progress may be accumulated from completed work events.
- Instructor/learner matching should be bounded and cached where safe.
- Avoid a large global skill graph if a compact taxonomy solves the gameplay need.
- Profile community-scale task assignment and training with representative populations.

## 16. Balance and validation

Balance should test:
- generalist vs specialist communities;
- loss of a key expert;
- training a novice while maintaining routine work;
- successor with limited personal skill but strong community records;
- survivor injury or temporary absence;
- scarcity of tools and instructors;
- task quality vs time trade-offs;
- player who focuses on exploration rather than management.

Acceptance goals:
- skills create meaningful differences;
- low skill does not make basic play tedious;
- specialization is valuable but not mandatory;
- training is understandable and not grind-heavy;
- succession preserves collective progress without copying personal mastery;
- no essential path is permanently blocked by one character's loss.

## 17. QA strategy

### 17.1 Unit tests
- skill ID and definition validation;
- capability band mapping;
- task requirement evaluation;
- practice eligibility;
- diminishing returns;
- knowledge unlock/availability;
- training progress and completion idempotency.

### 17.2 Integration tests
- skill effects with crafting/repair task;
- skill effects with medical/security task where implemented;
- survivor availability with community scheduling;
- instructor/learner assignment;
- work order interruption and reassignment;
- death/absence of a specialist;
- succession and shared knowledge restoration.

### 17.3 Persistence tests
- save/load skill state;
- save/load knowledge records;
- save during active training;
- save after training completion;
- verify no duplicate progress;
- verify unknown content ID fails safely.

### 17.4 Usability tests
- player can identify suitable survivor for a task;
- UI explains the main reason for task suitability;
- training can be requested without micromanaging every step;
- skill display does not imply false precision or guaranteed outcomes.

## 18. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Conventional XP grind | Repetitive play | Contextual practice and no mandatory bar-filling |
| Too many micro-skills | UI and balance complexity | Compact task-oriented taxonomy |
| Skills override all constraints | Unrealistic outcomes | Combine skill with tools, health, time and context |
| NPC capability opaque | Poor delegation decisions | Task-specific suitability feedback |
| Expert death softlocks a system | Campaign dead end | Teaching, records and alternate paths |
| Succession copies old character | Death loses meaning | Separate personal capability from collective knowledge |
| Distant NPC learning is expensive | Performance failure | Aggregate scheduled progress |
| Training becomes daily chore | Management burden | High-level priorities and exception reporting |

## 19. Open production tasks

Delegated work:
- define a compact skill taxonomy from actual task families;
- map each skill to concrete task outcomes;
- identify which attributes are truly needed;
- prototype qualitative bands vs internal numeric values;
- define practice and training without grind;
- connect task suitability to community scheduling;
- define knowledge records and successor continuity;
- build test scenarios for specialist loss and training;
- review UI complexity with the UX/UI specification.

Product Owner review is required if the system introduces conventional RPG levels, mandatory grinding, class locks, or changes the approved succession/character identity rules.

## 20. MVP protection and change control

- Skills, XP, training, progression screens and survivor specialization are not MVP 0.1 requirements.
- MVP scope remains exactly as defined in MVP.md and D-012.
- No skill check may be added to the MVP loop unless MVP acceptance requires it and the Product Owner approves the change.
- Full-game progression proposals remain Proposed.
- The approved character and succession principles remain controlling.

## 21. Definition of completion

This design is ready for production breakdown when:
- each skill maps to meaningful tasks and measurable outcomes;
- skill and knowledge ownership are separate;
- practice and training rules are bounded and non-grindy;
- NPC delegation can use capability without constant player micromanagement;
- generational knowledge transfer preserves continuity without copying personal mastery;
- persistence and performance behavior are testable;
- the MVP boundary is maintained.

Document completion is not skill-balance approval, implementation, or product acceptance.
