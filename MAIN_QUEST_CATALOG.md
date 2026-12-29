# AFTER ZERO — Main Quest Catalog

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Owner: Narrative / Quest Design; final Canon approval remains with the Product Owner.
- Scope: Full-game authored main-story mission framework only.
- Authority: `GDD.md`, `DECISIONS.md`, `MVP.md`, `MAIN_NARRATIVE_OUTLINE.md`, `NARRATIVE_CONTENT_BIBLE.md`, `WORLD_TIMELINE_TRUTH_LEDGER.md`, `WORLD_DISTRICT_BIBLE.md`, `CHARACTER_BIBLE.md`, and `FACTION_DOSSIERS.md`.

> **Canon and scope warning:** Every quest, title, event, character assignment, community appearance, location use, trigger, and outcome in this catalog is a production proposal. Nothing here establishes a new historical fact, named city, country, collapse cause, infection origin, named character, named leader, or mandatory player destiny. The six faction dossiers and character roles remain proposed design references. Unknowns in the Truth Ledger remain unknown. This catalog is not an MVP 0.1 deliverable and does not authorize adding campaign content or systems to the MVP.

---

## 1. Purpose and design contract

This catalog translates the eight narrative threads (`MN-01`–`MN-08`) and five narrative movements into a first-pass set of authored quest cards. It is a planning skeleton for later scenario writing, dialogue, level design, implementation, and QA—not a locked campaign sequence.

The proposed set contains **16 quest concepts**. This is a planning estimate, not a production commitment or a required number of missions. Quests may be combined, split, replaced, omitted in a scenario, or delivered through systemic events after content-cost and playtest review.

### 1.1 Non-negotiable design rules

1. The player remains an ordinary survivor; no quest assumes a heroic destiny, special immunity, unique authority, or obligation to lead.
2. The main narrative is not a mandatory linear chain. Threads can overlap, appear in different orders, remain unresolved, or be declined.
3. The player is never required to join, unite, or permanently serve every proposed faction.
4. Combat is one possible approach, not the default solution. Use stealth, negotiation, trade, delegation, alternate routes, observation, or refusal when credible in context.
5. A quest must not punish the player for information that was unavailable or reasonably undiscoverable.
6. Failure, refusal, expiry, abandonment, death, and absence create coherent world states; they are not merely hidden synonyms for “reload.”
7. Consequences must be proportional, attributable, persistent where appropriate, and communicated through the world.
8. Character roles and faction IDs are references to proposed content frameworks, not proof that those people or organizations exist in every scenario.
9. Do not invent a definitive answer to any Truth Ledger UNKNOWN.
10. No card in this catalog expands MVP 0.1. Only the small survival-loop narrative explicitly permitted by `MVP.md` may be authored for that slice.

### 1.2 Narrative movement mapping

| Movement | Working title | Quest concepts |
|---|---|---|
| I | The First Safe Place | MQ-01, MQ-02 |
| II | Signs of Other Lives | MQ-03, MQ-04, MQ-05 |
| III | The Cost of Connection | MQ-06, MQ-07, MQ-08, MQ-09, MQ-10 |
| IV | What We Choose to Preserve | MQ-11, MQ-12, MQ-13, MQ-14 |
| V | The Future After the Turning Point | MQ-15, MQ-16 |

The movements are thematic groupings, not chapter locks. A scenario may reorder, omit, delay, or re-contextualize a card without contradicting objective history.

### 1.3 Main-thread mapping

| Thread | Function | Primary cards |
|---|---|---|
| MN-01 — The First Safe Place | Personal survival becomes a deliberate, sustainable routine | MQ-01, MQ-02 |
| MN-02 — The Missing Link | Discovering incomplete connections and missing information | MQ-03, MQ-05, MQ-06 |
| MN-03 — Terms of Trust | Establishing, testing, or declining human cooperation | MQ-04, MQ-07, MQ-10 |
| MN-04 — The Cost of a Route | Understanding the cost and fragility of movement and exchange | MQ-05, MQ-06, MQ-08 |
| MN-05 — A Place Worth Keeping | Deciding what to repair, share, defend, repurpose, or leave | MQ-07, MQ-08, MQ-09, MQ-13 |
| MN-06 — The Unfinished Account | Evaluating conflicting memories, records, and claims | MQ-11 |
| MN-07 — The Burden of Leadership | Responsibility, delegation, legitimacy, and continuity | MQ-10, MQ-12, MQ-14, MQ-15 |
| MN-08 — What Survives | Choosing what remains and how the world continues | MQ-13, MQ-14, MQ-15, MQ-16 |

---

## 2. Shared quest data contract

Every implemented quest must use a stable ID independent of its display title or localization. The following fields are mandatory at production handoff:

- **Quest ID / Version:** Stable identifier and content schema version.
- **Movement / Thread:** One primary movement and one or more MN references.
- **Purpose:** Player-facing and dramatic purpose.
- **Trigger / Prerequisites:** World-state conditions; distinguish hard gates from optional clues.
- **Scenario compatibility:** Required, optional, replaceable, or unavailable scenario conditions.
- **Knowledge state:** What the player knows, can discover, may misunderstand, and cannot yet know.
- **References:** Character roles, proposed faction IDs, district families, locations, systems, and Truth Ledger records.
- **Approaches:** Credible approaches and their actual requirements.
- **Objectives:** Primary, optional, and information objectives; no fake choice where outcomes are identical.
- **Resolution states:** Success, partial success, failure, refusal, abandonment, expiry, and invalidation.
- **Consequences:** Immediate, delayed, persistent, and generational where relevant.
- **Continuity:** Character alive / away / missing / confirmed dead / role transferred.
- **Persistence:** Save fields, idempotency, event history, and recovery behavior.
- **Dependencies:** Content, animation, dialogue, audio, UI, environment, gameplay systems, and localization.
- **QA acceptance:** Deterministic state coverage, scenario coverage, save/load, and player comprehension.
- **Canon status:** Proposed / approved / retired; links to approved Truth Ledger records when applicable.

### 2.1 Resolution vocabulary

- **Success:** The stated objective is achieved; it does not imply a perfect or morally superior outcome.
- **Partial success:** A meaningful subset is achieved with a documented cost or limitation.
- **Failure:** The intended objective is no longer achievable under current world conditions.
- **Refusal:** The player knowingly declines the offered commitment.
- **Abandonment:** The player starts but leaves the task; the world may continue to evolve.
- **Expiry:** A time- or condition-sensitive opportunity closes for a stated in-world reason.
- **Invalidation:** A prerequisite ceases to exist, for example because a relevant person dies or a location becomes inaccessible.
- **Re-entry:** The player may discover a new route back into a thread if the world state supports it. Re-entry must not erase prior consequences.

### 2.2 Approach integrity

Approach options are not a checklist to force into every quest. Each card should implement only approaches supported by its situation. Do not promise negotiation where no interlocutor exists, stealth where no viable path exists, or delegation where no capable survivor is available. A “combat” approach must not turn every human conflict into a mandatory hostile encounter.

### 2.3 Persistence and continuity minimum

For any quest with persistent consequences, save at minimum:
- Quest ID and content version.
- Current state and completed objective flags.
- Trigger source and relevant scenario ID/version.
- Choice/outcome IDs and the information available when chosen.
- Referenced entity IDs and their current presence/death/role states.
- World-state deltas already applied (to prevent duplicate rewards or repeated consequences).
- Expiry/deadline state, if any.
- Re-entry and replacement routing state.

On load, resolve dependencies against current world state. Never resurrect a dead character, restore a destroyed location, or replay a one-time consequence merely because a quest node is re-entered. A replacement character may assume a responsibility only if the world supports it; they do not inherit the deceased person's memories or personal relationships.

---

## 3. Quest cards

## MQ-01 — A Roof for Tonight

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** I / MN-01
- **Purpose:** Establish a credible first safe place through the survival loop, without presenting it as a permanent base or a campaign summons.
- **Trigger / prerequisites:** A scenario-specific opening state places the player in or near a residential starting location with limited supplies and no prepared base. This card is a full-game authored version; MVP uses only its separately approved minimal survival loop.
- **Scenario compatibility:** Required as a functional opening need across scenarios; exact home, layout, threats, and available supplies vary. No fixed address or named household is assumed.
- **Knowledge state:** The player can assess visible entry points, immediate hazards, and available resources. The player is not told the cause of the collapse or the origin of the infected.
- **References:** Residential district family; player character; core survival, scavenging, shelter, threat, and save systems. No faction dependency.
- **Approaches:** Secure the most defensible available room; quietly avoid a nearby threat and use a secondary entrance; spend scarce materials on a temporary barrier; leave the structure and seek another shelter if remaining is unreasonable.
- **Objectives:** Primary: reach a defensible short-term rest state. Optional: inspect the immediate perimeter, identify an exit, record a useful environmental clue.
- **Resolution:** Success: temporary shelter secured. Partial: shelter usable but one access point remains compromised. Failure: the site becomes untenable. Refusal: player leaves without securing it. Abandonment: shelter state remains as last recorded. Expiry: not normally applicable. Invalidation: location destroyed or inaccessible.
- **Consequences:** Local safety, consumed materials, noise exposure, and future return options. Avoid a global reputation or faction score.
- **Death / absence:** No named supporting character is required. If a scenario includes a companion, their state must not be assumed.
- **Save / persistence:** Shelter condition, consumed resources, discovered exits, local threat changes, and one-time clue flags.
- **Dependencies:** Residential environment, interaction prompts, basic shelter state, audio/lighting, tutorialization.
- **QA acceptance:** Player can finish without combat; leaving is valid; state survives save/load; no campaign gate or unsupported lore exposition is introduced.
- **MVP boundary:** Only the minimal survival activity explicitly listed in MVP.md may be adapted for MVP 0.1. This full card and its optional narrative content remain out of scope.

## MQ-02 — The Shape of a Routine

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** I / MN-01, MN-05
- **Purpose:** Show that survival is a repeatable set of choices—water, food, rest, repair, and risk—not a one-time tutorial victory.
- **Trigger / prerequisites:** A viable shelter or equivalent temporary safe location exists; the player has encountered at least one resource constraint.
- **Scenario compatibility:** All scenarios; resource mix and environmental pressure vary.
- **Knowledge state:** The player knows only local resource observations and the immediate effects of their choices. No universal “correct” routine is prescribed.
- **References:** Player; residential / commercial edge locations as scenario permits; survival, inventory, crafting/repair, and time systems.
- **Approaches:** Scavenge nearby; travel farther for a better yield; conserve and postpone a nonessential need; barter if a credible trader is present; delegate a low-risk task only if a capable survivor is already available.
- **Objectives:** Primary: resolve one concrete short-term supply pressure. Optional: identify a second source or prepare a contingency.
- **Resolution:** Success: a workable short-term plan is established. Partial: one need is addressed while another remains exposed. Failure: the selected source is lost or the trip costs more than it yields. Refusal: player accepts the risk of doing nothing. Abandonment: routine remains incomplete. Expiry: only if a scenario-specific resource opportunity changes naturally.
- **Consequences:** Inventory, local resource depletion, time, threat exposure, and a discoverable record of the player's chosen priorities.
- **Death / absence:** Delegation is unavailable unless a suitable living survivor exists; never spawn one solely to satisfy the objective.
- **Save / persistence:** Resource transfers, depletion, crafted items, task assignment, and local state.
- **Dependencies:** Survival UI, inventory, resource nodes, crafting/repair if used, time and local threat.
- **QA acceptance:** More than one viable solution; no mandatory delegate; no hidden punishment; all state changes persist.

## MQ-03 — A Sign Someone Was Here

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** II / MN-02
- **Purpose:** Introduce human presence through evidence and uncertainty rather than an automatic scripted rescue or faction introduction.
- **Trigger / prerequisites:** Player explores beyond the immediate starting area or discovers a credible human trace.
- **Scenario compatibility:** High flexibility. The trace may be recent, old, ambiguous, or absent in a particular start; use a substitute clue or delay the card if necessary.
- **Knowledge state:** The player can infer that someone may have passed through. The evidence does not prove identity, current survival, affiliation, or destination.
- **References:** Environmental storytelling; residential / commercial / outskirts district families; optional role pattern from Character Bible, not a named person.
- **Approaches:** Follow the trace; observe from a safe position; inspect nearby evidence and leave; mark the location for later; ignore it.
- **Objectives:** Primary: interpret or deliberately decline to pursue the trace. Optional: recover a useful item or corroborating clue.
- **Resolution:** Success: evidence is assessed and a next lead may be recorded. Partial: the player finds evidence but cannot determine its age or source. Failure: the trail becomes unusable through weather, disturbance, or time. Refusal: no investigation. Abandonment: partial discoveries persist. Expiry: trail degrades only under a disclosed world condition. Invalidation: source location becomes inaccessible.
- **Consequences:** Knowledge flags, map annotations, and possible future encounter eligibility—not a forced contact.
- **Death / absence:** If the trace later connects to a character, their actual state must be independently resolved; evidence alone cannot mark them alive or dead.
- **Save / persistence:** Clue IDs, evidence condition, interpretation flags, and follow-up eligibility.
- **Dependencies:** Investigation interactions, environmental props, journal/map presentation, localization.
- **QA acceptance:** Evidence supports multiple reasonable interpretations; no unknown history is silently confirmed; ignoring it does not break the main game.

## MQ-04 — Terms Before Trust

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** II / MN-03, MN-07
- **Purpose:** Let the player encounter a human group or small community as an independent actor with needs and limits.
- **Trigger / prerequisites:** A scenario supports a credible human contact, or a later world-state event establishes one. Contact is not mandatory in every scenario.
- **Scenario compatibility:** Replaceable contact model. A community, unaffiliated household, trader, or lone survivor may fill the function; absence is valid.
- **Knowledge state:** Each side has partial information. Claims about capacity, danger, ownership, or past events may be beliefs, rumors, or self-interested statements.
- **References:** Optional proposed faction IDs: FAC_COMM_001, FAC_LOG_002, FAC_MED_003, FAC_WORK_004, FAC_SEC_005, FAC_FIELD_006. Character role references only; no named leader required.
- **Approaches:** Negotiate a limited exchange; offer a bounded service; trade; observe and defer; keep distance; refuse contact; use stealth only to disengage or avoid a credible threat.
- **Objectives:** Primary: decide whether to establish a limited interaction. Optional: verify one claim or define a narrow agreement.
- **Resolution:** Success: a specific agreement or neutral contact is recorded. Partial: contact occurs but terms remain unresolved. Failure: contact breaks down or becomes unsafe. Refusal: player declines relationship. Abandonment: unfinished terms remain open. Expiry: offer lapses if the other party's capacity or circumstances change. Invalidation: contact actor becomes unavailable.
- **Consequences:** Specific access, obligation, trade, trust evidence, or local security posture. No single universal reputation score.
- **Death / absence:** If the contact dies or leaves, agreements are reviewed by their terms; a successor does not automatically inherit personal trust.
- **Save / persistence:** Agreement ID/version, parties, terms, duration, fulfilled obligations, breach state, and knowledge provenance.
- **Dependencies:** Dialogue, trade or agreement UI, character presence, relationship dimensions, event persistence.
- **QA acceptance:** Player can remain independent; agreement terms are legible; refusal has a valid continuation; proposed faction identities remain Proposed.

## MQ-05 — The Unanswered Signal

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** II–III / MN-02, MN-04
- **Purpose:** Turn an incomplete communication or interrupted delivery into a question about the fragility of information, not a fixed conspiracy.
- **Trigger / prerequisites:** Player has access to a plausible message, relay point, delivery record, or communication attempt. Exact technology and source are scenario-dependent.
- **Scenario compatibility:** Optional. Replace a radio signal with a written message, courier trace, damaged notice, or other locally plausible evidence. Do not require a functioning citywide network.
- **Knowledge state:** A signal or message exists; sender, date, intended recipient, and truth may be uncertain. A relay failure does not prove sabotage.
- **References:** MN-02; possible FAC_LOG_002 role as a proposed logistics/communication design family; industrial, commercial, or residential locations as grounded by scenario.
- **Approaches:** Inspect the source; restore a local component if the approved systems support it; carry the message physically; seek corroboration; ignore it; trade the information.
- **Objectives:** Primary: establish what can reliably be learned and whether the message can be passed on. Optional: preserve the original record and its provenance.
- **Resolution:** Success: information reaches a plausible recipient or is safely archived. Partial: message is recovered but delivery cannot be confirmed. Failure: source or route is lost. Refusal: player declines the errand. Abandonment: message remains at its last known location. Expiry: relevance may lapse through world events, not arbitrary timer pressure. Invalidation: recipient cannot be identified or is confirmed unavailable.
- **Consequences:** Knowledge distribution, trust in a specific source, route information, and possible future opportunities. Never convert a rumor into objective truth without evidence.
- **Death / absence:** If recipient is dead or missing, retain the message and route it to a relevant archive or leave it unresolved; do not invent a substitute recipient.
- **Save / persistence:** Source record, message payload/version, provenance, delivery attempts, recipient state, and confirmation level.
- **Dependencies:** Investigation, optional communication device, readable UI, localization, persistence.
- **QA acceptance:** Works without a global communications system; preserves provenance; no forced answer to an UNKNOWN in the Truth Ledger.

## MQ-06 — The Price of a Passage

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** III / MN-02, MN-04, MN-03
- **Purpose:** Make route access a practical negotiation between risk, time, resources, and local control.
- **Trigger / prerequisites:** A route, crossing, or service connection matters to a player-selected objective or a systemic world need.
- **Scenario compatibility:** Route topology and controlling actors vary. A route may be open, dangerous, restricted, blocked, or unknown; no specific gatekeeper is guaranteed.
- **Knowledge state:** The player can observe visible hazards and discover local claims. Threat estimates may be incomplete.
- **References:** District route families; optional proposed FAC_LOG_002 or FAC_SEC_005; travel, zombie perception, trade, and regional state.
- **Approaches:** Take the known dangerous route; find an alternate path; negotiate access; trade for passage; travel stealthily; clear a bounded hazard; wait for conditions to change; abandon the destination.
- **Objectives:** Primary: reach, assess, or deliberately bypass the relevant connection. Optional: document a safer route or resolve one local obstruction.
- **Resolution:** Success: passage is usable under recorded conditions. Partial: access is possible at higher cost or with restrictions. Failure: route remains unusable or the attempt causes a setback. Refusal: player does not accept the terms. Abandonment: route state remains as observed. Expiry: access terms or hazard conditions change through simulation. Invalidation: route geometry or controlling actor changes.
- **Consequences:** Travel cost, local threat, access terms, resource expenditure, and reliability knowledge. Avoid a universal “route unlocked” flag if only one segment changed.
- **Death / absence:** A dead gatekeeper or guide does not automatically transfer authority; re-evaluate access from current actors and conditions.
- **Save / persistence:** Route segment state, access agreement, hazard observations with timestamps, cleared obstruction IDs, and applied costs.
- **Dependencies:** Navigation, route graph, local threat state, optional trade/dialogue, world persistence.
- **QA acceptance:** At least one credible alternative to direct combat where the scenario supports it; no route is falsely guaranteed safe; state persists.

## MQ-07 — Care Has a Limit

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** III / MN-03, MN-05
- **Purpose:** Present care as a constrained human service involving triage, supplies, time, and consent—not an unlimited quest reward.
- **Trigger / prerequisites:** Player encounters a credible care need and a person or place able to provide some assistance. No specific clinic or faction must exist.
- **Scenario compatibility:** Optional and replaceable. A trained individual, improvised care point, or community request can provide the narrative function.
- **Knowledge state:** Symptoms and visible injuries may be observed; diagnosis and prognosis depend on actual knowledge and available tools. Do not introduce a new infection rule or contradict the approved bite-only infection model.
- **References:** Optional FAC_MED_003; Character Bible role pattern “specialist with limits”; medical district family if present; health, inventory, and time systems.
- **Approaches:** Supply needed materials; help with a bounded task; negotiate priority; seek another provider; offer transport; decline involvement; provide only care the player is qualified to provide.
- **Objectives:** Primary: decide how to respond to a documented care shortage. Optional: preserve supplies or identify a sustainable resupply path.
- **Resolution:** Success: one defined care outcome is achieved. Partial: immediate need is addressed but service capacity remains constrained. Failure: care cannot be delivered or the patient worsens for documented reasons. Refusal: player declines. Abandonment: task is left to current caregivers. Expiry: only where a medically and narratively justified window is established and communicated. Invalidation: patient/provider becomes unavailable.
- **Consequences:** Specific patient outcome, consumed supplies, provider capacity, and relationship evidence. Avoid a binary “saved everyone” outcome.
- **Death / absence:** Patient death, provider absence, or provider death must produce continuity-safe alternatives; no character is protected by plot armor.
- **Save / persistence:** Patient state, care plan, inventory transfer, provider availability, and outcome history.
- **Dependencies:** Injury/health presentation, medical items, dialogue, optional care interactions, save system.
- **QA acceptance:** No unsupported medical claims; no alteration to approved infection rules; player understands constraints; refusal and failure remain playable.

## MQ-08 — What the Workshop Can Actually Do

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** III / MN-04, MN-05
- **Purpose:** Demonstrate that repair and production depend on materials, skill, safety, and realistic capacity.
- **Trigger / prerequisites:** A damaged tool, essential component, or useful local worksite becomes relevant through player need or a community request.
- **Scenario compatibility:** Worksite and expertise are replaceable. The quest may be absent if no credible workshop or specialist exists.
- **Knowledge state:** The player can inspect visible damage and material requirements. Unknown technical causes must not be presented as confirmed.
- **References:** Optional FAC_WORK_004; Industrial / Commercial district families; repair, crafting, inventory, and survivor task systems.
- **Approaches:** Repair personally if qualified; source parts; trade; delegate to a capable worker; salvage a substitute; abandon the repair and change the plan.
- **Objectives:** Primary: choose whether the repair is worth its cost and, if so, complete or redirect it. Optional: record a repeatable maintenance need.
- **Resolution:** Success: item or worksite reaches its defined functional state. Partial: limited function is restored. Failure: materials are lost or the repair proves infeasible. Refusal: player declines the work. Abandonment: current work and materials remain recorded. Expiry: only if damage or access changes materially. Invalidation: worksite becomes unusable.
- **Consequences:** Equipment state, resource use, worker time, worksite capability, and future access. No instant mass-production unlock.
- **Death / absence:** If the specialist dies or leaves, work pauses or transfers only to someone with suitable capability; no skill inheritance by default.
- **Save / persistence:** Item condition, repair stage, consumed parts, work order, assigned worker, and completion outcome.
- **Dependencies:** Crafting/repair, skill checks if present, worksite interactions, task assignment, persistence.
- **QA acceptance:** Cost and limitations are visible; a substitute plan exists; no new manufacturing system is required solely for this quest.

## MQ-09 — Food Beyond the Next Meal

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** III–IV / MN-05, MN-08
- **Purpose:** Contrast immediate scavenging with the slower work of sustaining a place.
- **Trigger / prerequisites:** Player encounters a plausible food-supply problem or a site where longer-term production may be viable.
- **Scenario compatibility:** Optional; use a garden, stored food, trade route, foraging area, or other credible local source. Do not require Greenbelt to exist.
- **Knowledge state:** Yield, safety, season, labor, and storage limits should be discoverable. No guaranteed harvest or limitless resource loop.
- **References:** Optional FAC_FIELD_006; Residential / Outskirts district families; food, weather/season, storage, labor, and trade systems.
- **Approaches:** Scavenge immediate food; protect an existing source; trade; help establish a small production effort if the full game systems support it; delegate; relocate or remain independent.
- **Objectives:** Primary: decide how to address a food continuity problem. Optional: compare short-term and long-term costs.
- **Resolution:** Success: a viable source or plan is maintained. Partial: short-term food is secured but continuity remains fragile. Failure: source is lost or proves unsuitable. Refusal: player does not commit. Abandonment: the source continues or declines according to world simulation. Expiry: seasonal or environmental conditions may close an opportunity. Invalidation: site is no longer viable.
- **Consequences:** Food stock, labor, land/site condition, local resilience, and trade obligations.
- **Death / absence:** Loss of a worker changes capacity; another person may take over only if capable and willing under established systems.
- **Save / persistence:** Source condition, planted/harvest state if applicable, storage, assigned labor, season, and outcome.
- **Dependencies:** Food, storage, environment/season, task assignment, optional agriculture.
- **QA acceptance:** No guaranteed abundance; no mandatory settlement leadership; no farming system added to MVP.

## MQ-10 — A Boundary Under Pressure

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** III–IV / MN-03, MN-07
- **Purpose:** Test competing claims over safety, access, and responsibility without declaring one proposed group morally or factually correct.
- **Trigger / prerequisites:** Two or more credible needs conflict over a bounded place, resource, or access condition. The conflict must arise from established world state, not an arbitrary villain event.
- **Scenario compatibility:** Highly variable. May involve communities, unaffiliated survivors, or a single local authority. If no credible conflict exists, omit the card.
- **Knowledge state:** Each side has partial evidence and distinct interests. Player must be able to identify uncertainty and avoid treating allegations as facts.
- **References:** Optional FAC_COMM_001 / FAC_SEC_005 / FAC_LOG_002; proposed role patterns for mediator, cautious observer, or leader.
- **Approaches:** Mediate; negotiate a time-limited arrangement; trade compensation; propose shared access; withdraw; support one party; use force only if a credible immediate threat exists.
- **Objectives:** Primary: respond to the conflict or consciously decline. Optional: establish verifiable terms and a review condition.
- **Resolution:** Success: an arrangement is accepted and its limits recorded. Partial: immediate violence is avoided but dispute remains. Failure: conflict escalates or access is lost. Refusal: player remains neutral or disengages. Abandonment: parties continue without the player. Expiry: agreement review occurs at a stated condition. Invalidation: one party dissolves, relocates, or loses the contested asset.
- **Consequences:** Local access, safety posture, obligations, trust evidence, and future negotiation eligibility. Do not use a hidden morality score.
- **Death / absence:** If a party representative dies or leaves, terms require review by a legitimate current representative; no automatic inheritance of personal promises.
- **Save / persistence:** Claims and evidence provenance, parties, agreement terms, review trigger, access state, and conflict outcome.
- **Dependencies:** Dialogue, relationship dimensions, access control, optional combat, world-state persistence.
- **QA acceptance:** Player can refuse; neither side is pre-scripted as universally right; claims remain attributed; outcomes persist.

## MQ-11 — The Account That Does Not Agree

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** IV / MN-06, MN-02
- **Purpose:** Let the player compare conflicting accounts without forcing a definitive answer about the collapse or zombie origin.
- **Trigger / prerequisites:** Player finds at least two sources that appear to describe the same local event or disputed claim. Sources must have traceable provenance and plausible access to information.
- **Scenario compatibility:** Optional; source media and participants vary. If only one source exists, the quest becomes a record-preservation task, not a false contradiction.
- **Knowledge state:** The player can distinguish direct observation, memory, rumor, inference, and unsupported claim. Objective truth may remain UNKNOWN.
- **References:** Truth Ledger methodology; optional role patterns for witness, record keeper, or mediator; relevant district location only if established by scenario.
- **Approaches:** Compare sources; interview available witnesses; preserve both accounts; publish a qualified summary; keep findings private; decline to investigate.
- **Objectives:** Primary: classify what is supported, disputed, and unknown. Optional: preserve provenance and communicate uncertainty accurately.
- **Resolution:** Success: evidence is cataloged with confidence and attribution. Partial: one source is preserved but comparison remains incomplete. Failure: a source is destroyed or compromised. Refusal: player leaves the disagreement unresolved. Abandonment: partial records persist. Expiry: source availability changes through world events. Invalidation: witnesses become unavailable; their earlier statements remain attributed testimony.
- **Consequences:** Knowledge access, trust in a specific source, later dialogue context, and historical record quality. No answer is invented for UNKNOWN subjects.
- **Death / absence:** A dead witness's recorded statement remains testimony, not objective truth. A missing witness is not presumed dead.
- **Save / persistence:** Source IDs, provenance, version, witness status, confidence classification, and player-facing conclusions.
- **Dependencies:** Journal/archive UI, evidence interactions, dialogue, localization, Truth Ledger review.
- **QA acceptance:** Rumor and fact remain distinct; uncertainty is explicit; no secret canon is created; missing/dead witnesses do not erase prior evidence.

## MQ-12 — Who Carries the Decision?

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** IV / MN-07, MN-03
- **Purpose:** Explore leadership as a burden of responsibility and delegation, not a compulsory promotion for the player.
- **Trigger / prerequisites:** A community or organized effort faces a decision that exceeds one person's capacity, and the player has enough context to participate or withdraw.
- **Scenario compatibility:** Requires a credible group or collective task; otherwise omit or replace with a smaller-scale delegation choice.
- **Knowledge state:** The player can observe competence, constraints, and disagreements, but cannot know every private motive.
- **References:** Optional ROLE-07 “The Leader”; proposed faction leader archetypes; community task and relationship systems.
- **Approaches:** Accept a bounded responsibility; delegate to a qualified person; support shared decision-making; advise without authority; refuse; leave the group to decide.
- **Objectives:** Primary: determine who is responsible for a specific decision and how accountability works. Optional: establish a review or handover condition.
- **Resolution:** Success: responsibility is accepted by a credible person or process. Partial: decision is made but accountability remains weak. Failure: no viable decision-maker is available or the decision causes a documented setback. Refusal: player declines leadership. Abandonment: collective proceeds without the player. Expiry: decision window closes for a stated reason. Invalidation: group dissolves or relevant actors become unavailable.
- **Consequences:** Task allocation, legitimacy evidence, obligations, and future access—not an automatic “player becomes leader” flag.
- **Death / absence:** Leadership transfer is a distinct event with eligibility and acceptance checks; role inheritance does not transfer personal identity or memory.
- **Save / persistence:** Decision ID, responsible actor/process, mandate limits, review condition, and outcome.
- **Dependencies:** Community roles, delegation, dialogue, task management, persistence.
- **QA acceptance:** Player can remain non-leader; delegation is bounded; successor eligibility is explicit; no faction membership is forced.

## MQ-13 — What Is Worth Keeping?

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** IV / MN-05, MN-08
- **Purpose:** Present a meaningful preservation choice involving a place, service, record, or resource that cannot be maintained without cost.
- **Trigger / prerequisites:** A location or capability has a documented maintenance burden and a credible alternative use or abandonment path.
- **Scenario compatibility:** Replaceable asset. May be a shelter, workshop, care point, food source, route marker, archive, or other authored anchor; do not require a specific landmark.
- **Knowledge state:** Costs and likely benefits must be discoverable to a reasonable degree. Long-term uncertainty is allowed but should be communicated.
- **References:** Any relevant district family; optional factions based on asset function; world maintenance, resource, and community systems.
- **Approaches:** Repair; defend; share; repurpose; evacuate; salvage; trade access; abandon and preserve knowledge about the site.
- **Objectives:** Primary: choose whether and how to maintain the asset. Optional: document its condition and handover requirements.
- **Resolution:** Success: asset reaches a maintained state under explicit conditions. Partial: essential function remains but capacity is reduced. Failure: asset is lost or becomes unusable. Refusal: player declines responsibility. Abandonment: deterioration or takeover follows simulation. Expiry: maintenance window closes through a visible condition. Invalidation: asset is destroyed or inaccessible.
- **Consequences:** Local service capacity, resources, access, population safety, and legacy records. Do not guarantee that maintained assets remain safe forever.
- **Death / absence:** If caretakers die or leave, maintenance capacity recalculates; the asset is not preserved by invisible plot protection.
- **Save / persistence:** Asset state, maintenance inputs, assigned caretakers, access rules, and history.
- **Dependencies:** Persistent locations, repair/maintenance, optional community tasks, environment and threat simulation.
- **QA acceptance:** More than one rational choice; costs are legible; abandonment is supported; no mandatory “correct” asset is implied.

## MQ-14 — The Turning Point Is Local

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** IV–V / MN-04, MN-05, MN-07, MN-08
- **Purpose:** Bring several previously independent consequences into contact around a bounded regional decision; avoid a sudden world-saving crisis.
- **Trigger / prerequisites:** A sufficient set of authored or systemic conditions has accumulated: for example, route reliability, service capacity, local resources, community willingness, or a major loss. Exact thresholds are scenario- and playthrough-dependent.
- **Scenario compatibility:** Adaptive composition. The turning point must use only actors, places, and services that actually exist in the current world state.
- **Knowledge state:** Player receives a clear account of the immediate decision and its known trade-offs. Wider outcomes remain uncertain.
- **References:** Relevant prior quest outcomes; selected district anchors; optional faction/character roles only where present.
- **Approaches:** Coordinate a limited response; prioritize one service or location; negotiate shared responsibility; delegate; protect a smaller local area; withdraw; accept an independent path.
- **Objectives:** Primary: choose a bounded priority and resolve the immediate decision. Optional: communicate the rationale and establish a review point.
- **Resolution:** Success: selected priority is implemented. Partial: implementation occurs with reduced capacity or unresolved opposition. Failure: the plan cannot be executed under current conditions. Refusal: player declines to direct the response. Abandonment: the world resolves through existing actors and systems. Expiry: only if the underlying condition makes delay consequential and the player has been informed. Invalidation: key asset or actor no longer exists.
- **Consequences:** Regional service and route conditions, community stability, obligations, and available ending pathways. No single outcome is globally optimal.
- **Death / absence:** Resolve against current actor roster; if a key actor is dead, use a legitimate alternate process or record that the response lacked their capability.
- **Save / persistence:** Trigger facts, decision record, selected priorities, participants, world deltas, and unresolved dependencies.
- **Dependencies:** World-state aggregation, authored event presentation, delegation, persistent region state, save integrity.
- **QA acceptance:** No universal mandatory actor; multiple outcomes; no forced alliance; player can decline; world state—not a cutscene alone—reflects the decision.

## MQ-15 — What the Next Person Inherits

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** V / MN-07, MN-08
- **Purpose:** Support the GDD's approved death, succession, and generational continuity model while making clear that a successor is a new person.
- **Trigger / prerequisites:** A major role transition, player-character death, voluntary handover, or a long-term continuity milestone. This is full-game content, not MVP.
- **Scenario compatibility:** Requires a viable successor or a documented alternate community-continuity path. Do not guarantee a qualified successor in every world state.
- **Knowledge state:** The successor knows only what was taught, recorded, witnessed, or independently discovered. Inherited stories may be incomplete or contested.
- **References:** Character Bible succession rules; eligible successor entity; community/institution state; persistent inventory, records, obligations, and relationships.
- **Approaches:** Accept succession; nominate or support another eligible person; transfer a bounded role; preserve records without appointing a successor; accept the community-ending alternative if no viable successor exists.
- **Objectives:** Primary: resolve continuity of a responsibility or playable perspective. Optional: decide what knowledge, material, and obligations are deliberately transferred.
- **Resolution:** Success: qualified successor assumes a defined role. Partial: continuity survives but some knowledge or obligations are lost. Failure: no viable successor or institution remains. Refusal: eligible person declines. Abandonment: handover remains incomplete. Expiry: opportunity closes only through an established character/world condition. Invalidation: candidate dies, leaves, or becomes ineligible.
- **Consequences:** New playable identity where supported, altered relationships, inherited material/records, and a changed community state. Skills and personal trust do not transfer automatically.
- **Death / absence:** Death is permanent. A missing character remains unconfirmed until evidence resolves status. A replacement inherits responsibility only, not identity or memories.
- **Save / persistence:** Character lineage/role history, eligibility facts, transfer manifest, knowledge provenance, relationship ownership, and world timeline event.
- **Dependencies:** Permanent death, character simulation, successor eligibility, save migration/integrity, post-transition onboarding.
- **QA acceptance:** No resurrection; successor is mechanically and narratively distinct; no automatic transfer of all skills/relationships; no-successor path is valid.

## MQ-16 — The Unfinished World

- **Version / status:** 1.0 / PROPOSED
- **Movement / threads:** V / MN-08 and any unresolved MN thread
- **Purpose:** Make continuation, independence, and unresolved obligations legitimate conclusions rather than treating an uncompleted campaign as a failure.
- **Trigger / prerequisites:** Player reaches a self-defined stopping point, declines further main-story commitments, or the world reaches a stable continuation state without a formal resolution.
- **Scenario compatibility:** Universal as a player choice; exact epilogue and continuation content depend on the current world state.
- **Knowledge state:** The player is shown what is known, what remains disputed, and what is still unresolved. No false closure is added.
- **References:** Current world state; unresolved quest ledger; relevant characters, communities, districts, and ending-family guidance from MAIN_NARRATIVE_OUTLINE.
- **Approaches:** Continue free play; settle one remaining obligation; leave a region; remain independent; hand over a role; stop pursuing a thread.
- **Objectives:** Primary: record the player's chosen direction and preserve the current world. Optional: create a practical continuity plan.
- **Resolution:** Success: a meaningful continuation state or epilogue is recorded. Partial: selected threads remain unresolved by choice. Failure: only if continuity itself becomes impossible under the approved game rules. Refusal: player rejects a formal conclusion and continues ordinary play. Abandonment: unresolved tasks remain in the ledger. Expiry: not applicable unless a separate world event has its own deadline. Invalidation: a planned continuation path is unavailable; offer a truthful alternative.
- **Consequences:** Ending-family evaluation may blend END-A through END-F; no morality ranking. Post-ending world simulation continues only within approved game systems.
- **Death / absence:** If the player character dies, apply MQ-15 continuity rules or the approved no-successor alternative.
- **Save / persistence:** Ending/continuation record, unresolved threads, current world snapshot, character state, and successor state if any.
- **Dependencies:** Ending evaluation, epilogue presentation, post-ending simulation, save integrity.
- **QA acceptance:** No forced “final boss” or world-saving task; player can continue; unresolved content remains visible; ending reflects actual state rather than a hidden good/evil score.

---

## 4. Cross-quest dependency and branching policy

### 4.1 Dependency types

- **Hard prerequisite:** A world fact required for the card to make sense. If absent, the card is unavailable or replaced.
- **Soft prerequisite:** A clue, relationship, or prior event that improves context but is not required.
- **Scenario substitution:** Another actor, place, or delivery method fills the same narrative function without changing objective historical truth.
- **World-state gate:** A condition produced by simulation, such as a route becoming blocked or a provider becoming unavailable.
- **Player-choice gate:** A previously accepted obligation or explicit commitment.
- **No dependency:** Card can appear independently.

Do not implement a single global quest chain. The main narrative should behave as a graph of optional threads and stateful opportunities. A card may be offered by multiple sources or discovered through the world; the stable Quest ID remains the same.

### 4.2 Branching safeguards

- A missing card must not soft-lock unrelated threads.
- A dead or absent character must not be silently respawned to deliver content.
- If a faction is absent, use an unaffiliated or alternative function only when credible; otherwise omit the quest.
- The player may complete a regional objective without learning the full history behind it.
- Ending evaluation reads durable world facts and player priorities, not a single linear completion percentage.
- The system must distinguish “not encountered,” “unavailable in this scenario,” “refused,” “failed,” and “completed.”

### 4.3 Default-scenario dependency graph — Proposed

The selected default-scenario cards are opportunities, not a mandatory campaign chain. The following graph is the authoritative production rule for their dependencies:

| Quest | Eligibility condition | Dependency class | Permitted relationship |
|---|---|---|---|
| MQ-01 | Opening scenario has a viable immediate survival problem | Scenario hard condition | Opens from the scenario start; no faction or named NPC required |
| MQ-03 | Player explores beyond the immediate opening area or finds a credible trace | World-state | May reveal a source relevant to MQ-05; neither quest requires the other |
| MQ-04 | A credible human contact exists and can be approached safely enough to communicate | World-state / optional | May create an agreement or obligation used by MQ-06–09; refusal creates no campaign lock |
| MQ-05 | A traceable message, courier record, notice or relay attempt exists | Evidence availability | May follow MQ-03 or an independent discovery; no functioning citywide radio/network is required |
| MQ-06 | A route, crossing or service connection matters to an actual player/world need | World-state | May use information from MQ-04/MQ-05; may also be discovered independently |
| MQ-07 | A real care need and a capable provider or improvised care option coexist | World-state | May follow contact in MQ-04, but does not require Lifeline or Mara (`CHR_NPC_001`) |
| MQ-08 | A repairable item/site and a feasible repair path exist | World-state | May follow contact in MQ-04, but does not require The Works or Elias (`CHR_NPC_002`) |
| MQ-09 | A food continuity problem and at least one credible supply/production option exist | World-state | May follow MQ-04 or MQ-06, but must also support scavenging, gathering or independent alternatives |
| MQ-11 | At least two traceable records/witness accounts can be compared, or one record can be preserved | Evidence availability | Independent of faction trust and all other quest completions |
| MQ-12 | A real collective decision exceeds one person's capacity and the player has enough context to participate or decline | World-state | May be informed by MQ-04/MQ-07/MQ-08/MQ-09; no leadership role is required of the player |
| MQ-14 | At least two durable facts from at least two distinct domains exist (e.g. route, service, resource, community willingness, asset condition, major loss) and a local decision is actually pending | World-state convergence | Never unlocked by a quest-count threshold; the facts may come from quests, systemic simulation or player actions |
| MQ-15 | Player-character death, voluntary handover, or another explicitly authored role transition occurs | Lifecycle event | Evaluated independently of campaign completion; no successor is guaranteed |
| MQ-16 | Player chooses to stop pursuing a thread, continue ordinary play, or record an unresolved state | Player choice | Always available as a non-final continuation option; never blocks free play |

**Graph invariants**
- There are no mandatory quest-to-quest hard edges in the default campaign. A quest may use another quest's durable outcome as context, but its underlying world-state eligibility must remain independently evaluable.
- The only hard gates are the card's own causal world conditions, scenario availability and actual actor/location capability. A missing optional quest never blocks another selected quest.
- MQ-14 requires at least two durable facts from at least two domains, not two completed quests. Repeated facts from one system do not satisfy the two-domain rule.
- MQ-15 is triggered by a real continuity event, not by reaching a late campaign chapter or completing MQ-14.
- MQ-16 is an always-valid player choice and does not write a false “campaign completed” state.
- A fact may contribute to more than one ending family, but it is recorded once with provenance and must not be double-counted as multiple independent facts.

### 4.4 Scenario availability manifest — Required production record

Each scenario version must author a manifest before quest implementation. Every quest entry must resolve to exactly one of: `eligible`, `delayed`, `replaced`, `unavailable`, or `player_choice_only`. The manifest must include:
- quest ID and content version;
- actor IDs and role/capability requirements, including explicit absent/dead/unknown states;
- location IDs and required access conditions;
- trigger facts and evidence provenance;
- replacement source and equivalence rationale, if replaced;
- expiry/invalidation basis, if applicable;
- affected world-state facts and idempotent delta IDs;
- localization and accessibility payload version.

A manifest may not mark an actor as present merely because a quest needs them. If no credible replacement exists, mark the quest unavailable. The runtime must preserve the difference between not encountered, delayed, unavailable, refused, failed and completed. Authored named cast references use the Character Bible's `CHR_NPC_###` IDs; generated survivors use their persistent runtime entity IDs. Display names are localization data and must never be quest keys. Location references use stable `district.def.*`, `building.def.*`/`building.inst.*`, `landmark.def.*`/`landmark.inst.*` and `route.def.*`/`route.inst.*` IDs; district, landmark and route labels are never persistent quest keys. `CHR_PLAYER_001` is a player template ID, not the runtime player entity ID.

### 4.5 Default start-state availability for SCN-01/02/03 — Proposed

The three current opening scenarios share the same initial quest-state policy. Their differences are starting location, weather, accessible resources and causal world facts—not a different mandatory campaign chain.

| Quest ID | Initial manifest state | Activation / replacement rule |
|---|---|---|
| MQ-01 | `eligible` | The opening survival problem is active from scenario start. |
| MQ-02 | `replaced` | Its opening-survival function is merged into MQ-01; never create a duplicate parallel instance. |
| MQ-03 | `delayed` | Eligible only after a credible trace or exploration condition exists. |
| MQ-04 | `delayed` | Eligible only after a credible human contact can be approached. |
| MQ-05 | `delayed` | Eligible only when a traceable message/record/relay attempt exists. |
| MQ-06 | `delayed` | Eligible only when a real route/service need exists. |
| MQ-07 | `delayed` | Eligible only when a real care need and capable provider/care path coexist. |
| MQ-08 | `delayed` | Eligible only when a repairable asset and feasible repair path exist. |
| MQ-09 | `delayed` | Eligible only when a food-continuity problem and credible supply/production option exist. |
| MQ-10 | `delayed` | Optional/alternate card; eligible only when its unique causal premise exists and does not duplicate another selected card. |
| MQ-11 | `delayed` | Eligible only when evidence/witness records can be compared or preserved. |
| MQ-12 | `delayed` | Eligible only when a genuine collective decision exceeds one person's capacity. |
| MQ-13 | `delayed` | Optional/alternate card; eligible only when its unique causal premise exists and does not duplicate another selected card. |
| MQ-14 | `delayed` | Eligible only after two durable facts from two distinct domains exist and a real local decision is pending. |
| MQ-15 | `delayed` | Eligible only on player-character death, voluntary handover or another authored role-transition event. |
| MQ-16 | `player_choice_only` | Always available as an explicit continuation/non-resolution choice; never writes campaign completion by itself. |

**Manifest invariants**
- These are initial states, not guaranteed future availability. A scenario-specific causal fact may change a state only through its manifest record and provenance.
- `replaced` requires a replacement quest ID and equivalence rationale; for MQ-02 the replacement is MQ-01.
- Optional/alternate MQ-10/MQ-13 do not need to appear in every playthrough. If their premise never occurs, they remain delayed/unavailable without penalty.
- MQ-14 is never unlocked by quest count. MQ-15 is never unlocked by chapter order. MQ-16 never blocks free play.
- No named character or faction is force-spawned to satisfy an initial quest state.
### 4.6 Ending-family and continuity-overlay contribution map

| Outcome family / overlay | Potential contributing facts (not fixed thresholds) |
|---|---|
| END-A — A Connected Future | Selected routes/services remain reliable; workable agreements and shared capacity persist. |
| END-B — Strongholds and Boundaries | A smaller set of places is maintained; local safety and limits are deliberately prioritized. |
| END-C — An Independent Path | Player sustains mobility or self-reliance without deep institutional commitments. |
| END-D — A Fractured Inheritance | Important losses or unresolved conflicts remain alongside meaningful preservation. |
| END-E — A Future Rebuilt by Others (succession overlay) | A qualified successor and enough community continuity exist; overlays the applicable END-A–D world outcome rather than replacing it. |
| END-F — The Unfinished World (open-continuation state) | Player chooses continuation or non-resolution; major threads remain open. It is not a mandatory terminal ending. |

These families may blend. No ending should require all 16 quests or a fixed number of faction alliances.

---

## 5. Scenario adaptation matrix

Each starting scenario must define its own availability matrix before a quest enters production.

| Quest family | Scenario requirement | Safe adaptation |
|---|---|---|
| Personal survival (MQ-01–02) | Starting home and local survival pressure | Vary home, resources, threat, and clue placement; preserve ordinary-survivor identity. |
| Human traces and contact (MQ-03–05) | Credible evidence or contact source | Change source medium or delay/omit; do not fabricate a named group. |
| Routes and services (MQ-06–09) | Relevant route, service, or resource condition | Use local alternatives; no citywide infrastructure assumption. |
| Conflict and responsibility (MQ-10–12) | Credible competing needs or collective decision | Use smaller groups or omit if no credible actors exist. |
| Preservation and turning point (MQ-13–14) | Persistent asset and accumulated world-state conditions | Use only assets and actors present in the save. |
| Succession and continuation (MQ-15–16) | Long-term continuity state | Apply GDD eligibility rules; support no-successor and unfinished outcomes. |

Scenario variation may alter what the player knows and which opportunities exist. It must not create contradictory objective histories.

---

### 5.1 Default launch scenario activation matrix — Proposed

The same selected 12-card pool is eligible in all three starts, but the opening context and local trigger evidence differ. No card is guaranteed merely because the scenario is selected.

| Quest | SCN-01 First Quiet Morning | SCN-02 Cold Shelter | SCN-03 Above the Market |
|---|---|---|---|
| MQ-01 | Required functional opening; North Homes house | Required functional opening; alternate North Homes house | Required functional opening; Market Ward apartment |
| MQ-03 | After the player leaves the immediate home area and finds a human trace | Same; trace may be weather-damaged or delayed | Same; trace may be in a shop/service area |
| MQ-04 | First credible contact may be Common Ground | Contact may be delayed until a shelter/route need creates a credible meeting | Contact may be a trader, household or community representative |
| MQ-05 | Only after a real message/relay artifact is discovered | Only after a real artifact is discovered; no guaranteed working radio | Same; physical note/courier trace is an equally valid substitute |
| MQ-06 | When a chosen destination or service makes a route decision relevant | Cold exposure and limited safe routes may increase relevance, but no forced crossing | Dense commercial routes create local alternatives; no mandatory bridge gate |
| MQ-07 | Only when a real patient/provider/capacity shortage exists | May appear earlier if cold-related injury/care need is authored; do not invent new illness | Only when a real care need and provider exist |
| MQ-08 | Only when a useful repair/worksite need exists | May concern shelter heat or a practical repair if supported by the item/recipe catalog | May concern a shop/workshop asset if present |
| MQ-09 | When a credible food-continuity opportunity exists | Seasonal storage and limited fresh food can alter the opportunity | Commercial salvage may provide short-term food; longer-term continuity remains optional |
| MQ-11 | Only after two traceable accounts or one record-preservation opportunity exists | Same; no scenario-specific historical truth | Same; commercial records may be one source |
| MQ-12 | Only when a real collective decision exceeds one person's capacity | Same; cold-weather resource allocation may provide context | Same; local access/resource coordination may provide context |
| MQ-14 | Only after sufficient local consequences accumulate | Same threshold principle; winter conditions do not force a crisis | Same threshold principle; market density does not force a crisis |
| MQ-15 | Only on death, handover or a genuine continuity transition | Same | Same |
| MQ-16 | Player-choice-only; available from the start as a non-final continuation/recording option | Same | Same |

**Global safeguards**
- Each scenario begins with the player as an ordinary survivor and no assigned faction, mandatory companion or protected named character.
- A scenario may delay, substitute or omit a card when its real trigger, actor, location or resource is absent. It must never fabricate a character or world fact to satisfy a checklist.
- SCN-02's cold start must be survivable using the authored warm layer and nearby shelter options; it must not create unavoidable exposure damage.
- SCN-03's commercial start must not grant guaranteed high-tier loot or a firearm.
- Main-quest activation is opportunity-driven, not a linear chapter lock. Refusal and non-intervention remain valid outcomes.

## 6. Character and faction reference policy

The following are optional references, never required cast lists:

- Proposed faction families: `FAC_COMM_001`, `FAC_LOG_002`, `FAC_MED_003`, `FAC_WORK_004`, `FAC_SEC_005`, `FAC_FIELD_006`.
- Proposed character role patterns may be drawn from `CHARACTER_BIBLE.md`, including specialist, caregiver, cautious observer, mediator, newcomer, builder, and `ROLE-07` leader.
- No personal name, age, gender, biography, appearance, relationship, death, or leader identity is created by this catalog.
- A faction reference may be replaced by an unaffiliated community or omitted if the scenario does not support it.
- A role is not a personality template; each authored character requires an independent motive, knowledge boundary, capability, limitation, and continuity record.

---

## 7. Content production handoff

A quest card is not ready for implementation until all of the following are supplied:

1. Finalized scenario availability and trigger facts.
2. A beat sheet showing player-facing information and dramatic turns.
3. A location brief grounded in the District Bible and the actual scenario map.
4. Character sheets for all required named characters, with approved or Proposed status explicit.
5. Dialogue and barks with localization keys; no exposition may state UNKNOWN as fact.
6. Objective and interaction specification, including non-combat routes where credible.
7. World-state delta list and idempotent save contract.
8. Failure/refusal/abandonment/expiry and character-death test cases.
9. Accessibility, readability, and player-feedback review.
10. Content-cost estimate and performance/streaming review for the target hardware.
11. Narrative QA sign-off and Product Owner approval for any Canon-changing content.

### 7.1 Required QA matrix

Every implemented quest must be tested against:

- Normal completion and partial completion.
- Every authored choice and approach.
- Refusal before commitment.
- Abandonment after partial progress.
- Failure and expiry, where supported.
- Save/load at every persistent transition.
- Character away, missing, confirmed dead, and role transferred.
- Relevant faction absent or dissolved.
- Alternate starting scenario.
- Conflicting or incomplete information.
- Player never joins a faction and never becomes a leader.
- Player ignores the quest and continues the survival loop.
- No duplicate rewards, repeated world deltas, or resurrected entities after reload.
- Localization, RTL, controller, keyboard/mouse, and UI readability.

### 7.2 Definition of done

A quest is production-ready only when:
- Its narrative purpose is distinct and necessary.
- The player understands the immediate stakes and available information.
- Choices produce distinguishable, persistent outcomes.
- It supports credible non-completion paths.
- It does not depend on unapproved history or forced character presence.
- It survives save/load and entity death/absence.
- Its scenario variants are documented.
- Its content and technical costs are accepted.
- Its Canon status is explicit.

---

## 8. MVP 0.1 exclusion and permitted exception

**This catalog is outside MVP 0.1.** No MQ-01–MQ-16 card is authorized for implementation as a main-story quest in the MVP.

The only permitted narrative material remains what `MVP.md` explicitly allows: a small amount of environmental context that supports the survival loop, local danger, scavenging, and return to a safe location. A minimal clue or human trace may be used only if it adds no unapproved system, dependency, or campaign commitment.

Explicitly excluded from MVP 0.1:
- Main-story quest chains, the five movements, and all eight full narrative threads.
- Full faction contact, reputation, politics, or community missions.
- Multi-step character arcs, complex relationship consequences, and leadership systems.
- Regional network crises, full endings, epilogues, and post-ending continuation.
- Permanent succession, generational missions, and legacy simulation.
- Historical mystery resolution or definitive collapse / infected-origin explanations.

Any proposed MVP narrative addition must be checked against `MVP.md` and escalated if it changes scope. This catalog does not amend that approval.

---

## 9. Open production questions (delegated unless Canon/scope changes)

### 9.1 Default-scenario selection and production disposition

The integrated baseline selects these 12 cards for the default scenario: MQ-01, MQ-03, MQ-04, MQ-05, MQ-06, MQ-07, MQ-08, MQ-09, MQ-11, MQ-12, MQ-14 and MQ-15.

- MQ-02 routine tutorial beats are folded into MQ-01; do not create a second mandatory tutorial quest.
- MQ-10 and MQ-13 remain optional/alternate content and may be used only when their local actors, needs and locations are credible.
- MQ-16 is a non-mandatory continuation state, not a required campaign card.
- “Selected” means eligible for authored production, not guaranteed to appear in every playthrough.
- Reuse existing district anchors and the five proposed recurring character roles; do not add bespoke locations or named characters unless a quest cannot work without them.
- Prefer durable world facts (route, service, resource, agreement, actor status, knowledge provenance) over opaque quest-completion flags.
- Repeatable systemic occurrences belong in the dynamic-event catalog; authored one-off discoveries remain quest cards.

### 9.2 Remaining production gates

- Complete final quest dialogue, staging, objective wording, scene dependencies and localization.
- Convert each selected card's category-level inputs and consequences into exact data records before implementation.
- Build scenario-specific actor/quest availability manifests; absent, dead, unknown and not-yet-encountered remain distinct states.
- Validate every card's refusal, expiry, failure, abandonment, save/load and alternate-source path in playable builds.
- Confirm ending evaluation from visible durable world facts; no hidden campaign score or mandatory quest count.

These are content authoring and QA gates. Escalate only for a change to player identity/freedom, objective historical truth, ending/succession model, mandatory faction/leader path or MVP scope.

---

## 10. Canon and change control

- `GDD.md` and `DECISIONS.md` govern approved product decisions.
- `MVP.md` governs MVP scope.
- `WORLD_TIMELINE_TRUTH_LEDGER.md` governs historical facts and UNKNOWNs.
- `MAIN_NARRATIVE_OUTLINE.md` governs the proposed macro narrative structure.
- `NARRATIVE_CONTENT_BIBLE.md` governs narrative principles and content frameworks.
- `CHARACTER_BIBLE.md` and `FACTION_DOSSIERS.md` govern proposed role and faction frameworks.
- `WORLD_DISTRICT_BIBLE.md` governs district design principles and proposed location families.
- This catalog organizes proposed quest concepts; it does not override any of those authorities.
- No entry becomes Canon through inclusion, implementation, or repetition. Canon approval must be explicit and recorded in the authoritative document.
- A material change must record its reason, affected quest IDs, dependencies, save implications, localization impact, QA impact, and Canon status.

## Appendix A — Blank quest change record

- Quest ID / Version:
- Change request:
- Reason:
- Previous state:
- New state:
- Affected threads / movements:
- Scenario impact:
- Character / faction impact:
- World-state / save impact:
- Truth Ledger references:
- MVP impact:
- QA cases:
- Canon status:
- Approval:
- Revision history:

## Appendix B — Guiding principle

**A main quest should reveal a meaningful choice in the living world; it must never reduce the player's freedom to follow a predetermined campaign route.**
