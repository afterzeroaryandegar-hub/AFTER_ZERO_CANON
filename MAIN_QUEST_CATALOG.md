# AFTER ZERO — Main Quest Catalog

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Owner: Narrative / Quest Design; final Canon approval remains with the Product Owner.
- Scope: Full-game authored main-story mission framework only.
- Authority: `GDD.md`, `DECISIONS.md`, `MVP.md`, `MAIN_NARRATIVE_OUTLINE.md`, `NARRATIVE_CONTENT_BIBLE.md`, `WORLD_TIMELINE_TRUTH_LEDGER.md`, `WORLD_DISTRICT_BIBLE.md`, `CHARACTER_BIBLE.md`, and `FACTION_DOSSIERS.md`.

> **Canon and scope warning:** Every quest, title, event, character assignment, community appearance, location use, trigger, and outcome in this catalog is a production proposal. Nothing here establishes a new historical fact, named city, country, collapse cause, infection origin, named character, named leader, or mandatory player destiny. The full-game baseline has exactly three primary communities: Common Ground, Relay Network and The Works. Legacy faction-dossier IDs for medical, watch/security and food-production are trace references to integrated service/work roles; they do not create additional factions or independent territories. Character roles remain Proposed design references. Unknowns in the Truth Ledger remain unknown. This catalog is not an MVP 0.1 deliverable and does not authorize adding campaign content or systems to the MVP.

---

## 1. Purpose and design contract

This catalog translates the eight narrative threads (`MN-01`–`MN-08`) and five narrative movements into a first-pass set of authored quest cards. It is a planning skeleton for later scenario writing, dialogue, level design, implementation, and QA—not a locked campaign sequence.

The proposed full-game main-story set contains **16 distinct quest functions**. The count is a bounded planning target, not a promise of 16 mandatory missions. Each card must contribute a distinct narrative or player-decision function; side activities must not duplicate these cards as separate authored quests.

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

- **Quest ID / Definition Version:** Stable quest definition ID plus a positive integer definition version scoped to that ID. The definition version identifies authored quest meaning and is immutable once referenced by a supported save.
- **Record Schema Version:** The serialized/runtime quest-state record schema version, tracked separately from quest definition version, catalog/manifest revision, save-schema version and game build.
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
- Quest definition ID and exact definition version; quest-state record schema version is tracked separately.
- Current state and completed objective flags.
- Trigger source and relevant scenario ID/version.
- Choice/outcome IDs and the information available when chosen.
- Referenced entity IDs and their current presence/death/role states.
- World-state deltas already applied (to prevent duplicate rewards or repeated consequences), each with a stable applied-effect ID, owning-domain reference, source outcome and application status.
- Required versus optional dependency references for each selected outcome and reward entry. Required references include anything needed to validate or commit the outcome/physical reward; optional references are ancillary dialogue, knowledge, relationship, presentation or follow-up content with an explicit deterministic skip/fallback.
- Expiry/deadline state, if any.
- Re-entry and replacement routing state.

On load, resolve required dependencies before applying a pending outcome and resolve optional dependencies independently using their declared skip/fallback policy. A missing optional consequence must not invalidate or roll back a committed physical reward; the committed destination transaction and custody/stock record remain authoritative. Never resurrect a dead character, restore a destroyed location, or replay a one-time consequence merely because a quest node is re-entered. A replacement character may assume a responsibility only if the world supports it; they do not inherit the deceased person's memories or personal relationships.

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
- **References:** Primary communities only: FAC_COMM_001 (Common Ground), FAC_LOG_002 (Relay Network), and FAC_WORK_004 (The Works). Medical care is a service unit within Common Ground; security/watch duties are roles distributed within communities; food production is a work unit associated with The Works and local partners. Character role references only; no named leader required.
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
- **References:** Route segments within the four-area city; Relay Network where relevant; watch/guard personnel only as a role within an existing community, never as a separate faction; travel, zombie perception, trade, and regional state.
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
- **References:** Common Ground's medical service unit (legacy trace ID FAC_MED_003 only); Character Bible specialist role; a medical building located within the Central/Commercial area; health, inventory, and time systems.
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
- **References:** The Works (FAC_WORK_004); workshop located in the Industrial/Services area or a suitable Central/Commercial building; repair, crafting, inventory, and survivor task systems.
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
- **Scenario compatibility:** Optional; use a garden, stored food, trade route, foraging area, or other credible local source. Do not require The Works' food-production unit (legacy FAC_FIELD_006 trace ID) to be active or discovered.
- **Knowledge state:** Yield, safety, season, labor, and storage limits should be discoverable. No guaranteed harvest or limitless resource loop.
- **References:** The Works' food-production unit (legacy trace ID FAC_FIELD_006 only); production plot or food store in the Outskirts, with local growing where plausible; food, weather/season, storage, labor, and trade systems.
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
- **References:** Any relevant primary community among Common Ground, Relay Network, and The Works; watch/security is a community function, not a fourth faction. Use mediator, cautious observer, or leader character roles only where present.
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
- **References:** Optional leadership function represented by the proposed leaders of Common Ground (CHR_NPC_001), Relay Network (CHR_NPC_002), or The Works (CHR_NPC_003), as applicable; community task and relationship systems. No player leadership is presumed.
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
- **Trigger / prerequisites:** Either (A) permanent player-character death, which may open playable succession only through the GDD eligibility process, or (B) an NPC leader/role transition or voluntary handover, which transfers only a bounded social responsibility and never changes the controlled player character. A long-term continuity milestone may record either class. This is full-game content, not MVP.
- **Scenario compatibility:** For player-character death, playable continuation requires a real eligible successor; if none exists, the run ends under the no-successor rule. The alternate community-continuity path applies only to NPC leadership/service transitions (interim role, council, vacancy, bounded handover or institutional decline), never to continued player control without a successor. Do not guarantee a qualified successor in every world state.
- **Knowledge state:** The successor knows only what was taught, recorded, witnessed, or independently discovered. Inherited stories may be incomplete or contested.
- **References:** GDD successor eligibility rules and Character Bible Section 11.3; a real eligible successor entity; community/institution state; persistent inventory, records, obligations, and relationships. Eligibility requires a living adult aged 18+, accepted membership or recognized close-community standing, no active hostility, at least one valid social tie, and current availability.
- **Approaches:** After player-character death, choose an actually eligible playable successor or accept the no-successor run ending. For NPC/community roles, support a legitimate candidate, use an interim/council process, leave the role vacant, transfer a bounded responsibility, or preserve records without appointing anyone. A voluntary NPC handover never triggers playable-character succession.
- **Objectives:** Primary: resolve continuity of a responsibility or playable perspective. Optional: decide what knowledge, material, and obligations are deliberately transferred.
- **Resolution:** Playable succession success: a player-selected eligible living person becomes the new controlled character after permanent player-character death. NPC-role succession success: a qualified and accepted person assumes only the defined social role. Partial: continuity survives but some knowledge or obligations are lost. Failure: no eligible playable successor exists (the run ends) or no viable institutional successor exists (the role remains vacant/limited or the institution declines). Refusal: eligible candidate declines. Abandonment: handover remains incomplete. Expiry: opportunity closes only through an established character/world condition. Invalidation: candidate dies, leaves, or becomes ineligible.
- **Consequences:** New playable identity where supported, altered relationships, inherited material/records, and a changed community state. Skills and personal trust do not transfer automatically.
- **Death / absence:** Death is permanent. A missing character remains unconfirmed until evidence resolves status. A replacement inherits responsibility only, not identity or memories.
- **Save / persistence:** Character lineage/role history, eligibility facts, transfer manifest, knowledge provenance, relationship ownership, and world timeline event.
- **Dependencies:** Permanent death, character simulation, successor eligibility, save migration/integrity, post-transition onboarding.
- **QA acceptance:** No resurrection or generated successor; player chooses only from actually eligible candidates; successor is mechanically and narratively distinct; personal skills/relationships/assets are not transferred wholesale; if no eligible candidate exists, the playable run ends with a community/legacy summary.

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
- **Consequences:** Ending-family evaluation may blend END-A through END-D; generational succession and open-world continuation remain separate continuation states, not additional ending families. No morality ranking. Post-ending world simulation continues only within approved game systems.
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

### 4.3 Ending-family contribution map

| Ending family | Potential contributing facts (not fixed thresholds) |
|---|---|
| END-A — A Connected Future | Selected routes/services remain reliable; workable agreements and shared capacity persist. |
| END-B — Strongholds and Boundaries | A smaller set of places is maintained; local safety and limits are deliberately prioritized. |
| END-C — An Independent Path | Player sustains mobility or self-reliance without deep institutional commitments. |
| END-D — A Fractured Inheritance | Important losses or unresolved conflicts remain alongside meaningful preservation. |

Generational succession and open-world continuation are **continuation states**, not additional ending families:
- **Generational Succession:** after player-character death, a qualified successor may continue the run under the rules in MAIN_NARRATIVE_OUTLINE.md; this is a continuation state, not an ending family.
- **Open-World Continuation:** the player may leave the main narrative unresolved and continue sandbox activities; this is a continuation state, not an ending family.

The four ending families may blend. No ending should require all 16 quests or a fixed number of faction alliances.

---

### 4.4 Quest/event concurrency and cross-content arbitration — PROPOSED

Main quests and side/dynamic events share world facts and domain owners, but they do not share one mutable progress record or a global linear scheduler.

- A quest/event instance owns its own stable identity, definition/version and lifecycle. A shared causal occurrence is referenced by the same source_cause_id; it is not duplicated as independent historical truth by each content record.
- Narrative owns quest objective/resolution and event lifecycle/entitlement records. World, Inventory, Economy/Storage, Character/Social, Community, Health, Vehicle, Logistics and other domain owners remain authoritative for their own facts and transactions.
- Two content records may observe the same fact. They may not both consume the same exclusive stock lot, production claim, reward entry, actor assignment, service capacity or one-time evidence record. The relevant owner arbitrates and returns one reservation/commit result to all requesters.
- When two valid quests request the same actor, the actor's authoritative availability, capability, current accepted obligation and authority determine whether either can be accepted. Presentation does not reserve the actor. If the first accepted task makes the actor unavailable, the second remains waiting, is offered a credible alternate actor, or follows its declared partial/invalidated path.
- When two content records request the same physical resource, Economy/Storage or Inventory validates exact source, quantity, reservation and custody. A quest/event may not assume a source remains available because it was visible when the card appeared.
- If one causal fact satisfies multiple objectives, each objective may record that it observed the fact, but any one-time consequence, physical transfer or applied effect is committed once under its stable owner transaction/effect ID. No duplicated reward or double-counted progress.
- Cross-content prerequisites are explicit typed references. A main quest may depend on a retained side-quest outcome only when the dependency is authored as a hard prerequisite; otherwise it reads the resulting world fact and remains independent of the optional content card.
- On load, each content record revalidates unresolved prerequisites and references before continuing. Already committed outcomes remain immutable; optional dialogue/knowledge/presentation loss does not revoke physical rewards or authoritative world consequences.
- When content records compete for attention, notification priority may suppress or defer presentation, but it cannot alter world truth, transaction eligibility, event expiry or underlying simulation time. Quiet periods and unpresented opportunities remain valid.

The shared conflict and deduplication contract is detailed in SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md §6.6. Physical commit and replay rules remain governed by CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md §§5.6 and 5.9. This section does not add a global quest chain, mandatory side quests, a fourth community or an MVP feature.

## 5. Scenario adaptation matrix

Each starting scenario must define its own availability matrix before a quest enters production. The authoritative community and named-character start-state profiles are in WORLD_DISTRICT_BIBLE.md Section 13.1 (S01 Quiet Neighborhood, S02 Signs of Life, S03 Local Siege); this catalog must follow that matrix rather than inventing a separate cast or faction roster.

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


### 5.1 Building, actor and community availability safeguards

The per-quest cards and Section 5 matrix must also be evaluated against the actual building and actor state, not merely the scenario label.

| Main-quest range | Valid world/building anchors | Availability and fallback |
|---|---|---|
| MQ-01–02 | Starting home, residential Tier B houses, existing shelter and actual nearby resources | The opening shelter need remains, but if the starting structure is unusable the player can leave and seek another real shelter. No fixed household or named NPC is required. |
| MQ-03–05 | Existing residential/commercial traces, records, message sources and actual contacts | Clues may be delayed, absent or replaced by another traceable medium. A community contact is optional; do not fabricate a signal/network or a new faction. |
| MQ-06 | Existing route segments and any actual access authority | A blocked/destroyed route can be bypassed, negotiated or abandoned. No gatekeeper or watch post is mandatory. |
| MQ-07 | Small medical center, local pharmacy, improvised care point or a real qualified caregiver | Clinic presence/access is not guaranteed. If no qualified provider or viable care path exists, record the limitation and allow partial, delayed or unavailable outcomes; do not invent a doctor or hospital. |
| MQ-08 | Main workshop, garage/repair bay or a real capable repairer | If the workshop is absent/destroyed, allow trade, salvage, substitute equipment or abandonment where supported; no new depot/factory interior. |
| MQ-09 | Small farmstead/garden, agricultural shed, stored food, foraging area or real trade source | Food continuity cannot depend on The Works or a farm always being accessible. Use the actual food sources and seasonal viability; otherwise retain an independent/short-term plan. |
| MQ-10–12 | Real parties, contested access, actual collective decision and current community governance | If a community or leader is absent, use a legitimate existing representative/process or smaller-scale conflict; otherwise omit/defer. No automatic player leadership or new faction. |
| MQ-13–14 | Existing persistent assets, services, places and accumulated world-state evidence | Use only assets and actors present in the save. If a landmark/building is lost, its recorded history remains but its physical function does not. |
| MQ-15–16 | Actual player death/eligible successor state and persistent world record | Apply GDD/Character Bible successor rules. No generated successor, resurrection or reset to a default campaign. |

A named character is never a hard prerequisite when their role can be performed by another real, capable, willing and authorized actor. If no such actor exists, the quest must permit delay, partial resolution, refusal, failure, invalidation or omission as its card specifies. A building's narrative importance does not grant it plot armor: occupancy, access, damage and destruction are real persistent states.

## 6. Character, community, and location reference policy

The baseline full-game city uses exactly three primary communities:

- `FAC_COMM_001` — Common Ground: shelter, care and basic community services.
- `FAC_LOG_002` — Relay Network: routes, communication, logistics and trade.
- `FAC_WORK_004` — The Works: repair, production, infrastructure and food-production support.

Legacy role IDs remain for cross-document traceability only: `FAC_MED_003` is the medical service unit within Common Ground; `FAC_SEC_005` is watch/guard work distributed within communities; `FAC_FIELD_006` is food-production work associated with The Works and local partners. They are not independent factions and must not receive separate leaders, territories, diplomacy, or reputation tracks.

The city has four connected functional areas, not six independent districts:

1. **Residential** — homes, small shelters and neighborhood services.
2. **Central/Commercial** — shops, civic services and the key medical center/clinic as a building, not a separate district.
3. **Industrial/Services** — workshops, warehouses, repair facilities and compact municipal infrastructure.
4. **Outskirts** — sparse buildings, exit routes, open land and limited food-production sites.

Medical, security, commercial, industrial, agricultural and transport references describe building/use functions within these four areas; they do not create additional map districts. The baseline map has no separate military/security district. A small security-use building may appear only if a scenario has a clear need.

Character functions and the named recurring cast are defined in `CHARACTER_BIBLE.md` Sections 7, 8 and 20. The seven named people are proposed, not guaranteed scenario participants. Every recurring named character has an individual motive, knowledge boundary, capability, limitation, relationships and continuity record. If a person, community or location is absent in a scenario, omit or credibly substitute the function; never respawn a named person merely to preserve a quest.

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

These are not blockers for this first-pass catalog:

- **Director working recommendation:** retain the current 16 main-quest functions as the bounded full-game baseline. Do not merge, split or remove a quest solely to optimize production count; change the roster only if W7 identifies a duplicate player decision/outcome, a continuity contradiction or a quest with no distinct gameplay/narrative function. This recommendation remains Proposed pending consolidated Product Owner review.
- Which scenarios support each card without requiring a fixed cast?
- Which quests need bespoke locations versus reusable authored anchors?
- Which world-state consequences can be simulated cheaply and readably?
- Which character roles should recur, and which should be replaced across scenarios?
- What is the minimum evidence needed before an ending family can be evaluated transparently?
- Which cards should be repeatable world events rather than authored one-off quests?

Escalate to the Product Owner only if a proposal changes approved player identity or freedom, introduces a new historical fact, changes the ending/succession model, creates a mandatory faction/leader path, or expands MVP scope. Other implementation detail belongs to the narrative, quest, world, systems, and QA teams.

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

---

### 5.2 Per-quest scenario availability matrix — PROPOSED

This matrix closes the per-card scenario assignment question without guaranteeing actors, locations or outcomes. “Core” means the functional need is present in every scenario; “Conditional” means the card may instantiate only when its stated world evidence exists; “Deferred/optional” means it can appear later or be omitted without blocking unrelated play. Scenario labels never override actual save state.

| Quest | S01 — Quiet Neighborhood | S02 — Signs of Life | S03 — Local Siege | Non-negotiable availability rule |
|---|---|---|---|---|
| MQ-01 A Roof for Tonight | Core | Core | Core | Starting shelter need; no named household or fixed home layout. |
| MQ-02 The Shape of a Routine | Core | Core | Core | Survival/resource plan follows actual starting stock and threats. |
| MQ-03 A Sign Someone Was Here | Deferred/optional | Conditional | Conditional | Requires a credible trace; absent trace delays or omits it. |
| MQ-04 Terms Before Trust | Deferred/optional | Conditional | Conditional | Requires a real contact; no faction meeting is guaranteed. |
| MQ-05 The Unanswered Signal | Optional | Conditional | Conditional | Requires a real message/source/route; no citywide network assumption. |
| MQ-06 The Price of a Passage | Conditional | Conditional | Conditional | Requires a relevant route/access problem; alternate routes remain valid. |
| MQ-07 Care Has a Limit | Conditional | Conditional | Conditional | Requires a real patient and capable provider/service; care may be unavailable. |
| MQ-08 What the Workshop Can Actually Do | Conditional | Conditional | Conditional | Requires a real worksite, repair need and feasible capability; no mandatory workshop. |
| MQ-09 Food Beyond the Next Meal | Conditional | Conditional | Conditional | Requires a real food pressure/source; farming and The Works are not mandatory. |
| MQ-10 A Boundary Under Pressure | Conditional | Conditional | Conditional | Requires credible competing claims; omit if no conflict exists. |
| MQ-11 The Account That Does Not Agree | Conditional | Conditional | Conditional | Requires at least two traceable sources or becomes a record-preservation task. |
| MQ-12 Who Carries the Decision? | Deferred/optional | Conditional | Conditional | Requires a real group/collective task; smaller delegation choice may substitute. |
| MQ-13 What Is Worth Keeping? | Conditional | Conditional | Conditional | Requires an existing persistent asset/capability and a credible maintain/repurpose/abandon choice. |
| MQ-14 The Turning Point Is Local | Conditional | Conditional | Conditional | Adaptive composition from current world facts; no fixed cast or forced campaign climax. |
| MQ-15 What the Next Person Inherits | Event-gated | Event-gated | Event-gated | Player succession only after permanent death and only with a real eligible successor; NPC-role continuity is a separate path. |
| MQ-16 The Unfinished World | Universal player choice | Universal player choice | Universal player choice | The player may continue without a formal ending; no forced closure. |

S02's greater contact opportunity and S03's earlier pressure do not guarantee any named person is present. S01 may reveal content later as the player travels. A Conditional card that never obtains its prerequisites is correctly omitted; the catalog must not fabricate an actor, shipment, service, route or historical fact to fill the matrix.
