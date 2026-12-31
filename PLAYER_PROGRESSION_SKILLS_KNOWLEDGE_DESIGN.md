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

Avoid turning basic survival into a set of arbitrary unlock gates. Essential actions should remain accessible; competence may improve efficiency, reliability or available options. Here, food/water handling means safe field handling and basic camp preparation; recipe-based cooking, preservation and processing belong to Crafting/Food Processing. Field awareness and route assessment concern personal environmental perception, not combat resolution or authoritative route/cargo state.

### 4.2 Medical care

Potential competencies:
- first aid;
- wound assessment;
- treatment preparation;
- medical diagnosis where the design supports it;
- treatment support and care coordination.

Medical skill must not alter approved infection rules. General medicine cannot cure Zombie Infection; special medicine follows its own approved treatment logic. Skill cannot invent medicine or bypass required treatment items. Doctor/staff eligibility remains owned by the Medical/Treatment Coordinator contract; a medical proficiency band alone does not certify a character as a doctor or authorize a treatment that requires one. Medical knowledge may support preparation or care only where the medical procedure explicitly permits it.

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
- animal handling and husbandry;
- harvest timing and handling.

These skills remain full-game proposals. Species, crop yields and production formulas belong to Agriculture content and balancing. Agriculture-domain preservation awareness covers post-harvest handling and recognizing suitable preservation needs; recipe-based cooking/preservation execution and its work orders remain Crafting/Food Processing-owned. Agriculture owns crop/animal process state and harvest claims, not downstream recipe execution.

### 4.6 Social and organizational competencies

Potential competencies:
- negotiation;
- mediation;
- leadership;
- teaching;
- logistics and planning;
- morale support.

These should influence the quality or options of an interaction only when the relevant system has a clear, testable contract. A high social skill must not mind-control NPCs or guarantee agreement. Logistics, transport/cargo handling and route scheduling competencies may improve planning or coordination only; Vehicle/Logistics owns actual journey, cargo custody and route execution.

### 4.7 Selected bounded skill-domain baseline — PROPOSED

Use the six broad domains already specified in GDD §5, under “Skill domains and proficiency bands”, as the full-game planning taxonomy:

1. **Survival & Fieldcraft** — awareness, route assessment, concealment, orientation, shelter/weather preparation and safe field handling.
2. **Medical Care** — first aid, wound assessment, treatment preparation and care coordination; never changes the approved infection state machine.
3. **Combat & Defense** — melee/firearm handling, defensive positioning, threat awareness and weapon maintenance; never grants automatic hits or removes stealth/escape viability.
4. **Crafting, Construction & Repair** — tool use, fabrication, mechanical/electrical repair, structural work, barriers, shelter maintenance and safehouse improvements; cannot bypass recipe inputs, tools, time or compatibility.
5. **Agriculture & Animal Care** — cultivation, soil/crop care, animal handling, harvest handling and post-harvest preservation awareness; recipe execution remains Crafting-owned.
6. **Social & Organization** — negotiation, mediation, teaching, leadership, delegation, morale support, logistics, transport/cargo handling, route scheduling and task coordination.

These six domains are the six candidate domains proposed in GDD §5; this document models them as independent planning tracks. Under this Proposed model, each character would have one human-readable proficiency band per domain. They are not mandatory classes and are not six permanent HUD meters; the detailed character profile may show the six domain bands, while moment-to-moment UI remains contextual. The listed competencies are internal capabilities/tags within their parent domain, not separate proficiency tracks by default. A separate sub-skill track requires a demonstrated player-facing decision and later approval. The taxonomy groups competencies for readability; it does not transfer authoritative state ownership from Agriculture, Crafting, Medical, Combat, Vehicle/Logistics, Character/Social or other domain systems. Each concrete effect still requires one defined owner and a specific, testable contract. Field food/water handling is not recipe processing; Agriculture owns crop/animal process and harvest handoff; post-harvest preservation awareness may sit within Agriculture, while recipe execution belongs to Crafting; social/logistics competence does not own cargo or journey state; perception/awareness does not write combat or world truth.

## 5. Skill representation

### 5.1 Proposed abstract proficiency bands

Use the following five human-readable bands as the selected full-game proposal rather than a long numeric ladder:

- **Unfamiliar:** no meaningful practical experience in the domain.
- **Basic:** can perform simple, low-risk domain tasks with clear guidance when the required knowledge and tools are available.
- **Practiced:** can perform routine domain tasks with reasonable reliability.
- **Competent:** can handle common complications within the domain and work more independently.
- **Specialized:** can perform selected advanced domain procedures or teach basic methods when the separate instructor/knowledge requirements are met.

The five-band structure and names are Proposed working baselines for consolidated review and align with GDD's one-band-per-domain model. Each character has one independent band in each of the six domains. Internal competencies and knowledge records may refine what a character can do, but they do not create separate sub-skill levels by default. Bands describe practical domain proficiency only: they do not represent possession of a specific procedure, credentials, role eligibility, physical condition or task availability. A character may hold a specific procedure from study while remaining low in practical proficiency in that domain. Numeric thresholds remain internal and require balance validation; do not expose false precision or add a global character level/XP bar.

### 5.2 Optional internal representation

If implementation requires numeric storage, use a bounded internal value mapped to the bands. Do not expose a false precision scale to the player. Numeric ranges and thresholds must be established through testing, not invented in this document.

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

### 5.4 Domain effect ownership and anti-overlap crosswalk — PROPOSED

| Competency domain | Bounded candidate effects | Hard boundary / owning system |
|---|---|---|
| Survival & Fieldcraft | Better preparation, safer handling, more useful field-assessment options | Survival/World owns actual needs, exposure and world state. Do not reveal hidden contamination/weather/threat data or gate essential basic survival actions. |
| Medical Care | Better first-aid execution, wound assessment, treatment preparation or recognition of a supported complication | Medical/Health/Treatment Coordinator owns eligibility, case truth and outcomes. Skill alone cannot confer doctor status, alter the approved treatment duration/deadlines, replace the facility-upgrade time modifier or cure infection. |
| Combat & Defense | More consistent handling, practiced recovery/reload execution and bounded defensive options | Combat owns action resolution; Health owns injury. No automatic hit, aim, damage, immunity or removal of stealth/escape alternatives. Equipment condition and physical condition are separate inputs. |
| Crafting, Construction & Repair | Explicit advanced procedure access, diagnosis, bounded quality/time/waste effects where a recipe defines them | Crafting/Construction owns recipe, work order and output. No bypass of tools, inputs, station, labor, time, compatibility or atomic transactions; no free material creation. |
| Agriculture & Animal Care | Better crop/animal issue recognition, planning and execution of explicitly authored specialist tasks | Agriculture owns crop/animal process and bounded output formulas. No implied yield multiplier or skill gate for basic gathering; no bypass of seed, water, feed, care or time. |
| Social & Organization | Additional negotiation/mediation options, better planning, teaching or coordination where a contract defines the interaction | Community owns governance, membership and obligations; Character/Social owns relationships/beliefs; Vehicle/Logistics owns cargo/journey. Skill cannot mind-control, guarantee agreement or directly mutate another system's state. |

Each concrete effect must specify one authoritative owner, the affected action/state, preconditions, player/NPC-visible consequence, cap, interaction with equipment/traits/condition/facilities, and a validation case. If no meaningful player decision or observable outcome exists, keep the competency internal or remove the effect.

Do not stack the same underlying advantage twice. For example, a facility upgrade, equipment quality, skill proficiency and physical condition may each be relevant, but the owning domain must define whether they are alternatives, sequential gates or bounded modifiers. No hidden additive multiplier is assumed. Numeric caps and curves remain OPEN.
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

### 6.6 Learning event and acquisition evidence contract — PROPOSED

Every applied learning outcome must derive from one identifiable, meaningful event. A learning event records a stable event ID, recipient character ID, target domain ID or knowledge ID and definition version, learning method, source/evidence references, world-time reference, relevant preconditions and the bounded outcome applied by Character/Progression. Reprocessing the same event cannot grant progress or knowledge twice.

Method-specific evidence:
- **Practice:** the character meaningfully performs an action requiring the relevant competency and receives useful feedback. Harmless, cost-free repetition is not valid evidence.
- **Formal instruction:** follows the teaching-session contract in §12.1; each learner is explicit and independently eligible.
- **Manual/record study:** the character has actual custody or permitted access, sufficient time and any authored prerequisites. Possessing or merely seeing a manual is not studying it.
- **Observation:** the character could actually perceive the relevant action/event and attend to it; observation cannot reveal hidden facts or grant a procedure whose required context was not observable.
- **Experimentation:** requires an authored testable question or procedure, relevant tools/materials, time and a recorded result. Experimenting does not guarantee success or create a complete recipe from arbitrary trial-and-error.
- **Learning from failure:** the character must receive or derive a credible explanation of the cause. Repeating the same failure under unchanged conditions does not grant repeated learning; catastrophic injury is never an optimal progression loop.
- **Challenging task:** completion or failure may provide evidence only for the competencies actually exercised and the feedback the character could understand.

**Separate proficiency from procedural knowledge:** meaningful practice may advance proficiency without unlocking a new procedure. A procedural unlock requires an explicit authored knowledge definition and satisfied prerequisites/evidence. Conversely, studying a manual may grant a specific knowledge record without instantly raising broad skill proficiency. Neither outcome bypasses tools, resources, facility, condition, permission or time requirements.

Exact progress values, study duration, experimentation probabilities and thresholds remain OPEN for balance validation. No generic XP reward, universal technology tree or mandatory collectible-blueprint gate is introduced.
## 7. Knowledge and procedural unlocks

Knowledge records represent what a character has learned, not what they physically possess.

Knowledge sources may include:
- manuals and documents;
- direct instruction;
- observation;
- experiments;
- mission or world discoveries;
- community records.

A **knowledge definition** should declare:
- stable knowledge ID and definition version;
- topic/domain and the specific procedure or information it describes;
- explicit prerequisites and the procedure/information it makes available;
- valid acquisition methods and evidence requirements;
- whether it represents procedural knowledge or a factual claim requiring separate uncertainty handling.

A **holder/acquisition record** is separate from the definition. It identifies the exact character who acquired the definition, the acquisition event/source, provenance and world-time reference. It does not duplicate the definition or institutional source record. Procedural knowledge does not carry a generic confidence/reliability score; uncertainty belongs to factual claims, reports and beliefs.

### 7.1 Personal knowledge, institutional records and reports

These are separate record classes, not states of one shared community-knowledge object:

- **Character-held learned knowledge:** a named character's acquired procedure/topic. Character/Progression owns the personal KnowledgeState and its recipient-specific acquisition event.
- **Institution-held source record:** a manual, map, procedure or log held by an identified institution/community custodian. Community/Faction owns institutional custody/access policy; Inventory owns physical item custody. The source record does not itself grant competence.
- **Personal memory/belief:** Character/Social owns episodic memory and subjective belief, including a person's interpretation of a report or observed event.
- **Faction report/belief:** Community/Faction owns collective reports and beliefs, preserving source, provenance and uncertainty. Narrative/World owns authoritative world facts and quest truth.

Teaching or communication creates a separate acquisition only for each identified learner who actually receives and understands it. Studying an institutional record requires real custody/access, permission, time and authored prerequisites. Mere membership, proximity, seeing another person's manual, or receiving a faction-level report does not grant personal procedural knowledge.

A manual may remain a physical Inventory item while its institutional record and access policy are tracked by Community/Faction. Once studied, the character's learned procedure persists independently of that source unless an explicit authored rule says otherwise. Losing the manual does not erase already acquired personal knowledge; retaining the manual does not mean any survivor has studied it.

When a specialist dies, leaves or becomes unavailable, their personal skill and unshared learned knowledge are no longer available to the workforce. Institutional source records and other characters' independently acquired knowledge may remain. A work order can continue only if a present named actor independently meets its knowledge, competency, condition, access, tool, material and time requirements. No aggregate community score substitutes for a capable actor.

### 7.2 Reliability and truth boundaries

Uncertainty applies to factual claims, reports and beliefs—not to a procedural KnowledgeState by default. Character/Social owns personal belief and episodic interpretation; Community/Faction owns faction-level reports/beliefs; Narrative/World owns authoritative facts and quest truth. A skill or repeated report does not make a false claim true.

### 7.3 Knowledge record lifecycle and holder scope — PROPOSED

A knowledge definition describes a learnable topic or procedure; a holder record states who has actually acquired it. These are separate identities and must not be conflated with a physical manual, report, rumor or world-truth fact.

Keep three separate record classes:
- **Character-held learned knowledge:** one identified character has acquired a specific procedure/topic through a valid source and meets its prerequisites. Character/Progression owns this personal KnowledgeState.
- **Institution-held source record:** a manual, map, procedure or log is held by an identified institution/community custodian and has actual custody, location and access rules. Community/Faction owns institutional custody/access; Inventory owns any physical item custody. This preserves source material, not member competence.
- **Report/belief record:** a character or faction has received or formed a claim. Character/Social owns personal belief/episodic interpretation; Community/Faction owns faction-level reports/beliefs; Narrative/World owns authoritative facts. These are not Character/Progression procedural KnowledgeState and do not grant competence.

A personal KnowledgeState preserves the stable knowledge ID and definition version, exact character ID, acquisition event ID, acquisition source, provenance reference and acquired world-time reference. Confidence/reliability belongs to uncertain factual claims or reports, not to a procedural knowledge definition by default. A report's source reliability, a recipient's confidence in the claim, and a character's skill proficiency are separate values.

A valid acquisition event must identify the recipient and source path. Teaching or direct communication creates a recipient-specific acquisition only for each actual learner; it does not broadcast to all members. Studying an institutional record requires real custody/access, permission, time and any authored prerequisites. Merely being a member, standing near a building, seeing a manual in another person's inventory, or receiving a faction-level report does not grant personal knowledge.

A learned procedure may remain with a character after the source manual is lost. Conversely, an institution may retain a manual after its former custodian dies, but no survivor gains competence until they independently study it. If an institutional record is lost, that does not erase knowledge already learned by individual holders. Faction reports and personal beliefs remain in their respective Character/Social or Community/Faction records; they are not converted into Character/Progression knowledge merely because they are stored or repeated.

### 7.4 Knowledge authority, reliability and task use — PROPOSED

- Character/Progression owns an individual's learned procedural/competency knowledge state. Character/Social owns personal relationships, episodic memories and subjective beliefs; it does not write proficiency or procedural-unlock state.
- Community/Faction owns its institutional record custody, access policy, collective policy and faction-level reports/beliefs. It cannot overwrite individual learned knowledge or private memory.
- Narrative/World owns authoritative world facts, authored discoveries and quest truth. A report or belief does not mutate world truth.
- A task may use personal knowledge only when the assigned actor has the required current knowledge and competency, and all other tools, facilities, materials, condition, time and access requirements pass.
- A faction-level report may inform a policy or task request, but it cannot satisfy a specialist's procedural prerequisite unless a named character actually studies or is taught the relevant procedure.
- Contradictory or outdated knowledge remains traceable to its source/version. New evidence may correct a belief or update a record through an explicit event; it must not silently rewrite the historical acquisition.
- Knowledge transfer, studying and correction must be idempotent: replaying the same acquisition event cannot grant duplicate progress or create a second holder state for the same event.

These are Proposed full-game ownership and lifecycle refinements. They do not add a skill tree, XP economy, omniscient faction memory or MVP 0.1 behavior.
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

Every character may improve across all six domains; no domain is permanently locked by class choice or an irreversible specialization decision. A character can build broad basic competence and choose selected domains for deeper specialization. Reaching the highest band in all six domains is possible in principle but should be exceptionally difficult and time/opportunity-intensive, as GDD requires. Specialization creates identity and trade-offs without making non-specialists useless; exact growth rates remain balance work.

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

Under the Proposed model aligned with GDD §5, each survivor would have a six-domain proficiency profile, plus only the supporting records that matter:
- one proficiency band per domain;
- character-held knowledge records actually acquired;
- personal traits where mechanically/narratively relevant;
- physical capability and current condition;
- current responsibilities, workload and availability.

Keep the six domain bands as a compact profile; do not create separate proficiency vectors for every internal competency. Store detailed knowledge/learning history only where needed for role requirements, durable character history or deterministic progression. Inactive survivors use bounded, event-driven abstract updates; do not simulate per-action practice for every background person or persist derived community capability scores.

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

### 11.4 Community capability and role continuity

Community capability is a current, evidence-based assessment of available people, their relevant competencies, accessible knowledge, tools, facilities, supplies and time. It is recalculated from those inputs; it is not a permanent faction stat. A community may retain the procedure for a task while losing the only person currently capable of performing it. This distinction must be visible in work-order availability and failure reasons.

### 11.5 Initial domain proficiency assignment — PROPOSED

Every character begins with one initial proficiency band in each of the six domains. The profile is compact and domain-level; it does not assign a separate level to every internal competency.

Initial bands must be justified by credible prior-life experience, post-collapse activity, meaningful practice or valid instruction. Use the following rules:
- **Player character:** remains an ordinary survivor with no mandatory class, profession or heroic background. Starting domain bands should reflect the approved opening premise and basic lived experience; no Specialized band or rare professional credential is granted by appearance, player customization or an arbitrary origin label.
- **Named recurring NPC:** each band must be supported by the character's authored history, demonstrated experience and explicit limitations. A role title alone does not prove mastery or credential eligibility.
- **Background/generated survivor:** use a compact, deterministic profile based on a bounded background/experience record. Variation is allowed, but no profession class grants a fixed universal package and no background person requires a full internal sub-competency vector.
- **Uncertain or undocumented experience:** do not invent specialist competence. Use a conservative baseline and allow later learning through valid events.
- **Traits/aptitude:** personality traits and potential learning tendencies remain separate from current proficiency. Do not apply an unexplained hidden aptitude multiplier or treat a trait as a skill band.
- **Credentials and roles:** a domain band does not automatically grant a professional credential, job authority or access. Medical doctor/staff eligibility and other regulated/authorized roles follow their owning system's explicit rules.
- **Community capability:** aggregate available labor from actual members' domain bands, availability, condition, knowledge, tools, facilities, supplies and time. The aggregate is derived for planning; it is not a second community-owned skill score.

All six domains remain open to later growth. Initial profiles are starting evidence, not permanent class locks or an upper bound. Exact initial distributions remain scenario/content authoring and balance work; no arbitrary numeric allocation table is introduced here.

### 11.6 Task capability and availability evaluation — PROPOSED

A task's required capability is a conjunction of independent gates, not a single community skill score. Before assignment/start and whenever a paused task resumes, validate the named actor against:
- **Competence:** required skill/proficiency and character-held procedural knowledge, owned by Character/Progression.
- **Physical ability and condition:** injury, illness, fatigue and relevant physical limits, owned by Survival/Health. Apply these effects once; do not duplicate them as skill penalties.
- **Availability:** current location, assigned duties, workload, willingness and roster status, owned by Character/Social and Community/Faction under their respective contracts.
- **Tools and facilities:** actual tool custody/condition and supported facility capability, owned by Inventory and Building/World.
- **Authority and access:** permission, host/role eligibility and site access, owned by Community/Faction and Building/World.
- **Inputs and time:** valid materials/reservations and available world-time window, owned by Economy/Storage and Time.

A task is ready only when every required gate passes. A blocker must identify the failed requirement and owning system; missing information is not treated as success. Reassignment requires a fresh evaluation of the new actor and does not transfer personal skill or knowledge. Work progress belongs to the task/work-order owner and may continue across a worker handoff only when the task contract permits it; no individual learning or proficiency transfers with that progress.

Skill and condition are separate inputs to task suitability. A skilled but injured survivor may be unable to perform; a less-skilled survivor may perform a basic task with more time or assistance where the task definition permits it. Do not impose hidden checks or consume rare inputs before the player can understand a material prerequisite.

This is a Proposed evaluation contract. Exact thresholds, weights and UI detail remain subject to domain validation; it does not create a global competency score or change MVP 0.1.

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

### 12.1 Formal teaching-session contract — PROPOSED

A formal teaching session is a scheduled learning activity, not an instant knowledge transfer. Keep its contract bounded and separate orchestration from learning-state ownership.

**Minimum logical session record:**
- stable session ID and contract version;
- one identified instructor and one or more explicitly identified learners, within the authored maximum group size;
- knowledge/skill subject ID and exact definition version;
- instructor eligibility evidence and each learner's prerequisites/starting state;
- planned time window, required duration, location and access conditions;
- required tools/materials and owner-issued reservations where applicable;
- session state, completed valid progress, interruption reason and terminal outcome;
- stable event references for session start, valid progress and each learner's acquisition/result.

**Eligibility and outcome rules:**
- The instructor must personally hold the subject knowledge and meet the current competency threshold; community reputation or a stored manual alone is insufficient.
- Each learner must be named and independently eligible. A learner who is absent, incapacitated, unwilling or unable to access the session does not receive its outcome.
- The instructor and learners must remain available for the valid portion of the session. Injury, danger, competing duty, lost access or missing materials may pause or interrupt it.
- Only valid completed session progress contributes to learning. Interruption preserves already-earned bounded progress but does not award the uncompleted outcome; cancellation does not fabricate completion.
- Completion creates one recipient-specific learning/acquisition result per eligible learner. Replaying the same session or completion event cannot award it twice.
- Teaching may establish fundamentals or a supervised procedure. It does not copy the instructor's proficiency, judgment, personal memories or traits; specialized mastery still requires independent practice.
- Exact thresholds, session duration, group-size limits and progress rates remain OPEN for balance/prototype validation; do not invent numerical values here.

**Ownership:** The initiating task owner (normally Community/Faction for delegated teaching) owns the session assignment, schedule and lifecycle. Character/Progression owns instructor/learner eligibility, per-learner learning progress and recipient-specific outcomes. Time owns world time; Inventory owns reservations/consumption of carried item stacks, while Economy/Storage owns site-stock reservations and consumption; the source owner commits its debit and the destination owner its credit. Building/World owns location/access. No coordinator may directly write another owner's state.

**Failure/recovery:** a session may be planned, active, paused, completed, interrupted or cancelled. Re-evaluate eligibility before resumption. Release unused reservations through their owning systems. A completed learner outcome remains committed even if a later participant fails; each learner result is independently idempotent. Do not roll back a valid learner's completed result because another learner was absent.
## 13. Legacy, death and succession

The approved legacy direction allows continued play through an eligible successor and preserves community history. This progression proposal must support that without creating an automatic transfer of the deceased character's abilities.

On character death:
- the deceased's personal skills and traits remain part of the historical record;
- physical items and equipment follow world/inventory custody rules;
- institutional source records remain only while their owning custody/access records and physical items (where applicable) remain valid; a character retains only their own recipient-specific learned KnowledgeState, and other survivors retain only procedures they independently acquired through valid teaching/study events;
- the successor retains their own existing capabilities;
- the successor may learn from surviving people, records and facilities;
- no skill level is copied merely because the previous character was the leader.

The succession system owns eligibility and character control. This document only defines competency continuity.

### 13.1 Knowledge continuity after death or succession

- The deceased character's personal skill, traits, memories and private relationships remain part of that character's historical record; they are not copied to the successor.
- The successor retains their own capabilities and may learn from surviving instructors, accessible records, facilities and later experience.
- A community retains only knowledge that was recorded, taught or otherwise shared through a valid path.
- A record can preserve a procedure, but cannot preserve the deceased person's tacit judgment, reflexes, experience or personal memory.
- Institutional records and shared procedures remain subject to loss, damage, access restrictions, obsolescence and contradictory updates.
- NPC leadership succession transfers defined responsibilities and authority only; it does not transfer the former leader's personal skill, memory, relationships or beliefs.

## 14. UI and player communication

The character/progression interface should present:
- relevant competencies and proficiency bands;
- recent meaningful learning;
- procedures personally learned by this character;
- institutional records/manuals the character can currently access, clearly distinguished from learned knowledge;
- task requirements and reasons for failure;
- available instructors or training opportunities where appropriate.

Do not present a faction report, rumor, private belief or unstudied manual as a procedure the character personally knows. Where information is uncertain, preserve the source/confidence distinction in the owning information UI.

It should not present:
- unexplained hidden modifiers;
- excessive decimal precision;
- a mandatory XP bar;
- a large skill tree full of tiny percentage upgrades;
- traits as moral judgments or identity labels.

All text must use localization keys and support variable length, accessibility and RTL layouts. The UI should prioritize information relevant to the current action.

### 14.1 Progression and knowledge presentation states — PROPOSED

Present only information relevant to the current character, task or decision. Do not keep six permanent domain meters on the HUD or expose a full internal competency vector for every survivor. The detailed character profile may show the six domain bands required by GDD; moment-to-moment display remains contextual.

The UI must distinguish:
- **Proficiency:** the character's practical band in each of the six domains; show the relevant domain band contextually and the six-band summary in the detailed profile, using human-readable labels rather than false-precision decimals.
- **Personally learned procedure:** a knowledge definition the character has actually acquired and may use if all other task requirements pass.
- **Accessible record:** a manual/map/procedure the character is currently permitted to access but has not yet studied; it is not a learned procedure.
- **Report or belief:** a claim received or believed by a character/community, with source and uncertainty where relevant; it is not world truth or procedural competence.
- **Task blocker:** missing knowledge/skill, physical condition, unavailability, tool/facility, permission/access, input or time. Identify the blocker and its owning system rather than presenting one opaque failed skill check.
- **Training opportunity:** show only when a real eligible instructor, learner, location/access and required time/resources are available. A scheduled session is not a completed learning outcome.

Do not expose hidden NPC proficiency, private memories or faction beliefs as player knowledge without a valid observation/report path. Background survivors may be summarized by relevant role/capability and availability; do not expose their full internal competency state by default.

Progression feedback remains contextual and low-noise: explain a meaningful change or blocker when it matters, but do not issue repetitive XP pop-ups, level-up fanfare or constant notifications for routine practice. Keep uncertainty visible and preserve localization, accessibility and RTL requirements.

## 15. Persistence and versioning

### 15.1 Persist authoritative character data

Candidate persistent data:
- skill IDs and proficiency state;
- knowledge IDs and versions;
- trait state only where mechanically/narratively relevant;
- learning history only where required for deterministic progression or narrative;
- training/work order references;
- character ID and schema version.

Do not persist UI display state, transient learning notifications or derived aggregate community scores as authoritative facts. Institutional record custody/access and report/belief state are persisted by Community/Faction or Character/Social under their own contracts, not duplicated inside a character's procedural KnowledgeState.

### 15.2 Proposed SkillState

```text
SkillState
  character_id
  domain_id
  definition_version
  proficiency_state
  learning_progress
  applied_learning_event_cursor_ref
  last_meaningful_practice_reference
```

### 15.3 Proposed KnowledgeState

```text
KnowledgeState
  knowledge_id
  definition_version
  character_id
  acquisition_event_id
  acquisition_source
  provenance_ref
  acquired_world_time
```

Exact field requirements must be reconciled with the project's approved save architecture before implementation.

### 15.4 Determinism and restore

- Learning events must have stable identity or idempotent processing.
- Repeated restore must not grant the same learning twice.
- A missing skill/knowledge definition must fail safely and preserve recoverable state.
- Content updates must not silently reset character proficiency.
- Migration requires an explicit old/new mapping and regression tests.

### 15.5 Learning-event idempotency and bounded history — PROPOSED

Character/Progression is the sole writer of SkillState and character-held KnowledgeState. Each learning event has a stable event identity and a recipient-specific result. Replaying an already-applied event returns the existing result and does not add proficiency progress or create another knowledge record.

- The per-skill learning-progress accumulator is authoritative only if it cannot be deterministically reconstructed from retained event data. Do not persist both a duplicate accumulator and a second competing source of truth.
- Persist an owner-scoped applied-event cursor or deduplication reference sufficient to reject replay after restore. `applied_learning_event_cursor_ref` is a logical reference, not a prescribed serialization type.
- Keep detailed learning history only where required for deterministic progression, provenance, player feedback or narrative. Compact bounded history only when the remaining cursor/deduplication state still prevents old events from being applied again.
- A KnowledgeState's `acquisition_event_id` is the unique recipient-specific acquisition reference. Institutional record custody, faction reports/beliefs and private episodic memories remain in their respective owning systems.
- A teaching session's assignment/schedule/lifecycle is stored by its initiating task owner; Character/Progression stores only each learner's eligibility result, valid progress and committed acquisition/proficiency outcome.
- Inactive/background survivors use bounded role-relevant updates. Do not simulate or persist full per-action learning histories for every inactive person; any abstract progression must be deterministic, evidence-backed and preserve the same owner/identity boundaries.

This is a logical persistence contract only. Exact field serialization, event compaction strategy and performance budgets remain technical validation tasks; no save-schema change is authorized.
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
| Learning provenance | Practice, instruction, study, observation, experimentation and failure each require a valid source/evidence event; replaying one event cannot grant duplicate progress |
| Skill/condition | Injury/fatigue penalties are applied once, not duplicated |
| Crafting | Skill cannot bypass inputs, tools, time or transaction validation |
| Medical | Skill cannot bypass infection treatment rules |
| Combat | Skill does not create automatic hits or remove tactical choices |
| NPC | Specialist capability is limited by location, condition, tools and workload |
| Task readiness | Competence, knowledge, condition, availability, access, tools, inputs and time are checked through their authoritative owners; failed gates block start/resume and reassignment revalidates the new actor |
| Effect ownership | Skill, equipment, facility, trait and physical-condition effects are applied only through the owning domain's explicit contract and are not double-stacked |
| Teaching | Instructor must hold the subject knowledge and meet current competency; each learner is individually eligible; interruption preserves only valid progress; completed outcomes are recipient-specific and idempotent |
| Death | Personal capability is not automatically inherited |
| Succession | Successor retains their own state and can learn from community sources |
| Save/load | Repeated restore does not grant duplicate learning |
| UI | Progression is understandable without excessive notifications |
| Domain tracks | Each character retains one independent band in each of the six GDD domains; internal competencies do not create separate progression tracks by default |
| Breadth/specialization | All six domains remain learnable; no permanent lock; highest band in all six is possible but exceptionally time/opportunity-intensive |
| Performance | Inactive characters use bounded/abstract updates |

## 17. MVP 0.1 boundary

No skill progression, XP, training, specialization, player class, skill tree, knowledge-unlock economy or survivor competency simulation is required for MVP 0.1.

MVP uses only the direct player controls, movement, interactions, survival needs, basic threat responses and inventory behavior specified in `MVP.md`. Do not add skill modifiers to the MVP merely because this document defines a full-game framework.

If a test requires a deterministic player action, use a fixed baseline rather than an unapproved skill progression layer.

## 18. Open design work

### 18.1 Documentation-level baseline now reconciled

The following are documented cross-system baselines and are no longer unresolved authoring questions:
- Six independent domain proficiency tracks and five human-readable bands aligned with GDD §5.
- Internal competencies remain task/effect tags, not separate sub-skill progression tracks by default.
- All domains remain learnable; no permanent class/specialization lock; full six-domain highest-band mastery remains possible but exceptionally demanding.
- Ownership boundaries for learned knowledge, institutional records, reports/beliefs, teaching sessions and task readiness.
- Evidence-based learning sources, idempotent acquisition, bounded persistence and low-noise UI information states.

### 18.2 Remaining prototype, balance and production validation

- Validate each domain band against representative gameplay tasks in its domain; confirm that band differences create observable choices without turning essential actions into arbitrary gates.
- Balance the five-band thresholds, diminishing returns and the time/opportunity cost of deep specialization; verify that highest-band mastery across all six domains remains possible but very difficult.
- Validate pace and outcomes for practice, instruction, manual study, observation, experimentation and learning from failure; prevent no-risk farming and avoid mandatory repetitive study.
- Validate each domain's concrete effects and anti-stacking behavior against equipment, tools, facilities, traits and physical condition. Keep effects without a meaningful player decision internal or remove them.
- Prototype the detailed six-band character profile and contextual feedback; validate readability, accessibility, localization and RTL without permanent HUD meters or notification spam.
- Measure CPU and save-data costs for the six-band profile, role-relevant knowledge records and event-driven abstract progression across the intended survivor population.
- Validate learning-event cursor/idempotency, teaching-session interruption/resumption and restore behavior through deterministic tests before any implementation is accepted.

These are prototype, balance, usability and technical validation tasks—not permission to add more skill tracks, XP economy, a class system, permanent locks or MVP progression. Product Owner escalation is required only if a proposal changes the ordinary-survivor premise, mandatory class freedom, legacy/succession rules or MVP scope.

## 19. Change governance

- `GDD.md`, `DECISIONS.md` and `MVP.md` remain authoritative.
- `CHARACTER_BIBLE.md` owns character identity, personality, relationships, episodic memory and narrative continuity; Character/Progression owns learned proficiency and procedural knowledge.
- This document proposes the six-domain player/NPC proficiency framework and learning contracts.
- `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` owns recipe/work-order interfaces and must not independently invent a conflicting skill system.
- Survival, Combat, Medical, Agriculture, Community and Vehicle/Logistics systems own their domain state/effects; Progression supplies read-only proficiency/knowledge where explicitly required.
- All proposed skill lists, bands and effects remain Proposed until reviewed.
- No change to code, save schema or MVP is authorized by this document.

---

**End of document.**
