# AFTER ZERO — Dialogue & Conversation Bible

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Owner: Narrative Design / Dialogue Design
- Scope: Full-game dialogue, conversation, character voice, information delivery, and localization framework.
- Product authority: `GDD.md`, `DECISIONS.md`, and `MVP.md`
- Narrative authority: `NARRATIVE_CONTENT_BIBLE.md`, `MAIN_NARRATIVE_OUTLINE.md`, and `MAIN_QUEST_CATALOG.md`
- Character references: `CHARACTER_BIBLE.md`
- Historical truth authority: `WORLD_TIMELINE_TRUTH_LEDGER.md`
- Faction references: `FACTION_DOSSIERS.md`
- World references: `WORLD_DISTRICT_BIBLE.md`

> **Canon warning:** This bible defines production rules, not new world facts. All sample lines are illustrative placeholders and are not canon dialogue. No named character, faction, leader, location, historical event, collapse cause, or infected origin is established here. Proposed characters and faction dossiers remain Proposed. Unknowns in the Truth Ledger remain unknown.

> **MVP warning:** The dialogue and conversation framework described here is a full-game content standard. It does not add a dialogue tree, NPC social simulation, relationship system, voice-over pipeline, or localization feature to MVP 0.1. MVP dialogue, if any, is limited to what is explicitly necessary for the approved survival vertical slice and must not expand its scope.

---

## 1. Purpose and creative contract

This bible gives writers, quest designers, narrative designers, implementers, voice/audio teams, localization teams, and QA a shared standard for how people in AFTER ZERO speak, listen, remember, misunderstand, negotiate, withhold information, and respond to the player's actions.

Dialogue must make the world feel inhabited without turning every encounter into an exposition delivery system. Conversations should reveal immediate needs, character perspective, practical constraints, and the social consequences of survival. They should also leave room for silence, observation, uncertainty, and player choice.

### 1.1 Approved tonal foundation

The approved narrative tone is serious and grounded, but not relentlessly bleak. Loss, danger, scarcity, and difficult decisions have weight. Human connection, humor, care, rebuilding, and the possibility of a future remain credible parts of the experience.

Dialogue must therefore:
- Sound like people adapting to difficult circumstances, not characters performing constant despair.
- Allow warmth and humor without trivializing death, danger, or hardship.
- Avoid melodrama, heroic speeches, constant sarcasm, and artificial philosophical monologues.
- Avoid making every survivor hostile, suspicious, traumatized, or morally extreme.
- Let ordinary practical concerns coexist with larger questions.
- Preserve the player's status as an ordinary survivor without a predetermined heroic identity.
- Never assume the player must lead, join a faction, unite communities, or solve the world's history.

### 1.2 Dialogue's job

A conversation may perform one or more of these functions:
1. Exchange actionable information.
2. Establish a need, offer, request, boundary, or obligation.
3. Reveal a character's priorities, competence, limitations, or current condition.
4. Record a choice or clarify its cost.
5. Provide evidence, rumor, memory, belief, or a disputed claim with provenance.
6. React to a persistent world-state change.
7. Give the player a chance to ask, refuse, defer, leave, or remain silent.
8. Deliver emotional context through restrained behavior rather than exposition.
9. Support navigation, accessibility, and player comprehension.
10. Add optional texture without blocking the survival loop.

A line that performs none of these jobs should normally be cut.

### 1.3 Core principles

- **Specificity over volume:** A small number of purposeful lines is better than large pools of interchangeable chatter.
- **Character before exposition:** People speak from what they need, know, fear, value, and can credibly express.
- **Knowledge has provenance:** A character cannot know a fact without a plausible source or experience.
- **Silence is valid:** Not every interaction needs a spoken line or a complete explanation.
- **Choice must be legible:** The player should understand the immediate meaning of a dialogue option before selecting it, except where uncertainty is intentionally part of the fiction and is communicated fairly.
- **Consequences are contextual:** A response changes only the relationships, access, obligations, or knowledge it plausibly affects.
- **No hidden morality meter:** Do not reduce dialogue choices to a universal good/evil or like/dislike score.
- **No forced social path:** The player may remain independent and decline conversations or commitments.
- **Continuity matters:** Dialogue must reflect death, absence, changed roles, broken agreements, and previously shared information.
- **Localization is structural:** Text must be authored for expansion, RTL, controller use, subtitles, and future language support from the beginning.

---

## 2. Voice and tone architecture

### 2.1 Global voice

AFTER ZERO uses restrained naturalistic dialogue. Characters generally speak in practical, comprehensible language shaped by education, region, personality, stress, familiarity, and immediate context. Their vocabulary should not all sound like the same writer.

Avoid:
- Constant dramatic one-liners.
- Generic apocalypse catchphrases.
- Repeated references to “the end,” “the old world,” or “humanity” when a concrete subject would be more natural.
- Excessive swearing as a substitute for personality.
- Long speeches during active danger.
- Characters explaining systems the player can already see.
- Unnaturally precise exposition about events they did not witness.
- NPCs addressing the player as a legendary figure without earned context.

### 2.2 Emotional range

Dialogue may express:
- Calm, caution, urgency, irritation, grief, relief, curiosity, affection, distrust, humor, exhaustion, resolve, uncertainty, embarrassment, pride, and regret.
- Mixed emotions, including care with resentment, confidence with fear, or hope without certainty.
- Emotional restraint. A character may change the subject, become practical, pause, or decline to discuss a loss.

Do not turn these into a large psychological simulation. Emotion is authored and state-driven at a readable level; it is not a requirement to model every internal feeling.

### 2.3 Stress and danger

When immediate danger is present:
- Shorten sentences and reduce optional dialogue.
- Prioritize warnings, coordination, and understandable instructions.
- Do not play a long conversation over a combat or escape-critical moment.
- Avoid characters delivering calm exposition while visibly under attack unless the scene specifically supports it.
- Use spatial audio and subtitle priority to distinguish urgent speech from ambient chatter.
- Do not make every zombie encounter trigger scripted dialogue.

After danger passes, a character may comment on what happened if they witnessed it or received a credible report. Their account must distinguish observation from inference.

### 2.4 Humor

Humor is permitted and desirable as a human coping mechanism, but should be:
- Character-specific.
- Situational rather than constant.
- Brief enough not to disrupt tension.
- Sensitive to the immediate loss or danger.
- Varied in form: dry observation, gentle teasing, practical irony, awkwardness, understatement, or shared memory.

Do not assign every character the same sarcastic voice.

### 2.5 Cultural and personal specificity

Character voices may differ through rhythm, vocabulary, directness, formality, metaphor, and conversational habits. Do not use ethnicity, nationality, disability, gender, or other sensitive traits as shorthand for personality, intelligence, morality, or accent.

Accent and dialect must be handled with restraint and reviewed by qualified language and cultural specialists. Readability and respectful characterization take priority over phonetic spelling.

---

## 3. Character voice profiles

Every recurring speaking character requires a voice profile before final dialogue production.

### 3.1 Required voice-profile fields

- Character ID and version.
- Canon status: Proposed / Approved / Retired.
- Narrative role and current function.
- Age range only where relevant and approved.
- Language(s) and localization considerations.
- Education / practical expertise as relevant to vocabulary.
- Speech rhythm: clipped, measured, expansive, hesitant, overlapping, etc.
- Formality and directness.
- Typical sentence length.
- Preferred vocabulary and avoided vocabulary.
- Humor style, if any.
- Emotional expression and restraint patterns.
- Conversation habits: asks questions, redirects, pauses, repeats, clarifies, avoids.
- Stress behavior.
- Trust / familiarity variation.
- Knowledge boundaries and information sources.
- Topics they will not discuss or cannot credibly discuss.
- Sample neutral line, urgent line, disagreement line, and vulnerable line.
- Voice-over direction, if voiced.
- Pronunciation guide for names and terms.
- Localization risks and translator notes.

### 3.2 Voice differentiation test

Before approval, remove character names from a sample exchange. Reviewers should be able to identify speakers from their distinct priorities, information, and conversational behavior—not only from catchphrases or accents.

If two characters are indistinguishable:
- Revisit their motives and expertise.
- Differentiate their sentence construction and conversational tactics.
- Give them distinct knowledge and boundaries.
- Remove cosmetic quirks that do not affect how they think or communicate.

### 3.3 Character roles are not scripts

The role patterns in `CHARACTER_BIBLE.md` are design references, not fixed dialogue personalities. A caregiver is not automatically gentle; a leader is not automatically eloquent; a specialist is not automatically arrogant. Each individual needs a specific voice profile and independent motivation.

The proposed faction dossiers may inform institutional vocabulary and group communication habits, but do not make all members of a faction speak identically.

---

### 3.4 Default-scenario core cast voice anchors — Proposed

These anchors distinguish the five proposed recurring characters before full dialogue production. They are not catchphrase lists and do not authorize knowledge beyond each character's actual sources.

| Character | Voice and vocabulary | Under pressure | Knowledge boundary | Example line (voice anchor only) |
|---|---|---|---|---|
| **Mara Voss** | Measured, concise, specific questions; uses practical medical language without unnecessary jargon or false reassurance. | Becomes shorter and more directive while remaining controlled. | Knows what she observed, treated, studied or was credibly told; cannot diagnose unknown causes by intuition. | “I can assess it. I can't promise what the supplies won't support.” |
| **Elias Ward** | Concrete, practical, cause-and-effect phrasing; occasional dry humor; explains limits in tools, materials and time. | Focuses on the immediate repair/safety problem and drops small talk. | Knows systems he maintained or inspected; does not know the state of unseen infrastructure. | “The pump still turns. The intake is blocked.” |
| **Nia Cole** | Quick, observant, location- and route-specific; qualifies uncertain reports and distinguishes sighting from inference. | Becomes quiet, economical and decisive. | Knows routes she travelled and reports with traceable sources; her information can be stale or incomplete. | “I crossed that road before the rain. It was clear then.” |
| **Tomas Bell** | Measured, inclusive phrasing; asks who bears a cost and who is accountable; avoids grand speeches. | More directive when a decision is urgent, but states the reason and limits. | Knows local needs, agreements and public decisions; cannot read private motives or distant events. | “We can spend the last stock once. Let's decide what needs it most.” |
| **June Mercer** | Direct, curious, candid; asks practical questions and repeats instructions when learning; never written as a childish caricature. | May become quiet or withdraw briefly, then asks for concrete next steps. | Knows what she witnessed, was taught or independently discovered; learning does not equal instant mastery. | “Show me once. I'll try it myself.” |

**Voice separation rule:** in a scene with no names or speaker labels, each character should remain identifiable through priorities, vocabulary, information provenance and conversational behavior. If two voices blur, revise their motivations or knowledge—not by adding exaggerated accents or repeated catchphrases.

## 4. Conversation types and interaction modes

### 4.1 Conversation categories

| Type | Purpose | Typical duration | Design constraints |
|---|---|---|---|
| Ambient remark | Local texture or reaction | Very short | Optional, interruptible, low repetition |
| Proximity exchange | Brief interaction while near an NPC | Short | Must not block movement or combat control |
| Initiated conversation | Player chooses to engage | Variable | Clear entry, exit, and topic structure |
| Transactional exchange | Trade, service, task, or agreement | Short–medium | Terms and costs explicit |
| Mission conversation | Starts, updates, or resolves a quest | Variable | State-aware and persistent |
| Group discussion | Multiple actors coordinate or disagree | Medium | Speaker attribution and turn clarity |
| Urgent callout | Immediate threat or coordination | Very short | High subtitle/audio priority |
| Personal conversation | Relationship, memory, grief, or identity | Medium | Earned access; no forced intimacy |
| Recorded message | Note, radio, recording, or archive | Variable | Provenance and date confidence visible |
| Generational handover | Transfer of role, records, or responsibility | Medium | Distinguish inheritance from personal memory |

### 4.2 Player interaction modes

The game may use:
- A concise contextual interaction prompt.
- A focused conversation view or lightweight dialogue panel.
- A topic list when several subjects are genuinely available.
- A short response wheel or list for immediate choices.
- Direct confirmation controls for agreements, trades, and commitments.

**Proposed default interaction pattern:** use a compact focused dialogue panel with a vertical list of clearly worded responses and optional topic list when several topics are genuinely available. Do not use a radial response wheel as the default. Keep the world/camera context visible where practical, preserve speaker attribution, and provide explicit accept/decline/leave controls for costly commitments. The same flow must be fully navigable by mouse/keyboard and controller; final spacing, focus and panel placement are implementation/UX validation tasks.

Do not use a dialogue wheel merely for decoration. Options must be readable, distinct, and selectable without precision timing.

### 4.3 Conversation entry and exit

Every conversation must define:
- Entry condition and interaction range.
- Whether the player can move during the exchange.
- Whether time advances.
- Whether the NPC can leave or be interrupted.
- Whether danger can interrupt the conversation.
- What happens if the player walks away.
- Whether the conversation can be resumed.
- What state is committed if the player exits mid-exchange.

The player must always have a reliable way to end a non-critical conversation. An exit must not silently accept an offer, spend resources, or commit the player to a faction or task.

### 4.4 Time and interruption

**Proposed time default:** ordinary conversations run at the normal gameplay time scale (12× real time) and never accelerate time. Do not apply an extra hidden time cost merely for reading or selecting dialogue. Explicit travel, treatment, work, waiting or other committed actions use their owning system's time cost and show it before acceptance. A credible nearby threat may interrupt; the player can leave any non-critical conversation. The global pause behavior remains governed by GDD.md.

Urgent threats may interrupt. On interruption:
- Preserve only choices already explicitly committed.
- Return the conversation to a recoverable state where appropriate.
- Do not replay one-time rewards or apply consequences twice.
- Re-evaluate NPC presence and condition before resuming.
- Do not force the player to finish a conversation while a nearby threat requires action.

---

## 5. Dialogue structure and branching

### 5.1 Branching philosophy

Branching should create meaningful differences in information, access, obligation, timing, tone, or world state. It should not multiply line counts without changing the experience.

Use:
- **Reactivity:** A line changes based on known world state.
- **Gating:** A topic appears only when the player has a valid prerequisite or source.
- **Branching:** A choice leads to distinct outcomes or information.
- **Convergence:** Different approaches reach a shared next beat while preserving their consequences.
- **Optional depth:** The player can ask more without blocking the main exchange.
- **Refusal:** The player can decline or leave when appropriate.
- **Re-entry:** A later conversation acknowledges what has already happened.

Avoid:
- False choices that produce identical results without a meaningful tonal or informational difference.
- Excessive branch explosion.
- Choices whose consequences are impossible to infer and are not intentionally framed as uncertain.
- Hidden mandatory choices disguised as optional dialogue.
- Repeating a full conversation after every state change.

### 5.2 Choice labels

Choice text must communicate the player's intent, not expose internal writer notes.

Prefer concise action-oriented choices:
- Ask what happened.
- Offer supplies.
- Set a limit.
- Request proof.
- Decline.
- Leave.

Avoid vague options such as “Interesting…” or “We'll see” unless the actual spoken line and intent are clear in context.

If a choice commits resources, time, access, or a promise, state the relevant cost or obligation before confirmation.

### 5.3 Choice intent versus spoken line

Each choice record must separate:
- Player intent label.
- Actual spoken line (if any).
- Resulting action.
- Preconditions.
- Cost.
- Outcome state.
- Information exposed.
- Consequence IDs.

This allows localization and UI teams to display a concise label while preserving a natural spoken line.

### 5.4 Branch convergence

When branches converge:
- Preserve the route taken as a state flag if it matters later.
- Preserve promises, costs, and information shared.
- Do not let a common follow-up line imply that all players made the same choice.
- Use contextual callbacks to acknowledge meaningful differences.
- Avoid maintaining separate branches indefinitely when the player-facing difference has ended.

### 5.5 Dialogue choice fairness

A choice is fair when:
- The player can understand its immediate intent.
- Known costs are disclosed.
- Unknown outcomes are genuinely uncertain in the fiction, not withheld arbitrarily by the writer.
- The character's response is consistent with their established motives and information.
- A reasonable player could anticipate the broad category of consequence.

A choice does not need to reveal every future consequence.

---

## 6. Information, truth, rumor, and knowledge

This section is governed by `WORLD_TIMELINE_TRUTH_LEDGER.md`. Dialogue must preserve its separation between objective truth, world knowledge, player knowledge, belief, rumor, and claim.

### 6.1 Knowledge classes

Every information-bearing line must be tagged with one or more classes:

- **OBSERVED:** Directly witnessed by the speaker.
- **RECORDED:** Read or heard from a traceable record.
- **REPORTED:** Received from another person; source should be identified where possible.
- **INFERRED:** A conclusion drawn from available evidence.
- **BELIEVED:** A personal conviction that may be wrong.
- **RUMOR:** A circulating claim with incomplete or uncertain provenance.
- **CLAIMED:** A statement presented by a speaker, possibly self-interested.
- **UNKNOWN:** No reliable answer is currently established.
- **CANON FACT:** An approved objective fact, only when referenced by an authoritative record.

A speaker's confidence is not proof of truth.

### 6.2 Provenance requirements

For each consequential information item, record:
- Information ID.
- Statement or concise summary.
- Knowledge class.
- Source character/entity/document.
- How the source obtained it.
- Time and location context, using approved relative dating if exact dates are unknown.
- Confidence level and basis.
- Who currently knows it.
- Whether the player can discover it.
- Supporting and contradicting evidence.
- Truth Ledger reference, if relevant.
- Whether the information may be repeated, distorted, or lost.

### 6.3 Rumor handling

A rumor must not become true merely because multiple NPCs repeat it. Repetition may trace to one common source.

For rumor dialogue:
- Preserve the earliest known source where possible.
- Track whether a speaker heard it directly or second-hand.
- Allow wording to change during transmission without silently changing objective truth.
- Distinguish belief prevalence from factual reliability.
- Permit rumors to remain unresolved.
- Do not use rumors to reveal collapse causes or infected origins that remain UNKNOWN.
- Do not create rumor content solely to fill idle dialogue.

### 6.4 Contradictory testimony

When two characters disagree:
- Attribute each statement.
- Preserve what each person could reasonably know.
- Do not automatically label one liar.
- Consider memory error, limited perspective, different definitions, elapsed time, incentives, and incomplete records.
- Let the player retain both accounts when no reliable resolution exists.
- If new evidence resolves a claim, update the information record without erasing the history of what characters previously believed.

### 6.5 Player knowledge

The player knowledge ledger must distinguish:
- Heard but not understood.
- Understood as a claim.
- Believed by the player, if the game explicitly tracks that interpretation.
- Verified through evidence.
- Shared with another character or group.
- Forgotten or unavailable only where the game has a deliberate and approved mechanic for it.

Do not infer that the player knows a fact merely because it appears in a quest designer's document or because another NPC knows it.

### 6.6 Historical unknowns

At present, the following remain unknown unless later approved in the Truth Ledger:
- Exact date, cause, triggers, and detailed sequence of civilization's collapse.
- Origin of the infected and the first infection event.
- Real-world city, country, and exact geography.
- Any additional historical explanation not yet approved.

Dialogue must not settle these questions through throwaway lines, environmental recordings, jokes, or supposedly authoritative NPC exposition.

---

## 7. NPC memory and conversational continuity

### 7.1 Memory is selective and bounded

NPC memory should support continuity without requiring a costly simulation of every conversation. Track only information that can plausibly affect future interaction.

Useful memory categories:
- **Personal interaction:** A promise, refusal, insult, assistance, or important disclosure.
- **Shared event:** A witnessed danger, loss, trade, or collective decision.
- **Obligation:** A task, debt, agreement, or responsibility.
- **Knowledge transfer:** Information the NPC was told or independently discovered.
- **Relationship evidence:** Repeated cooperation, breach, care, or conflict.
- **Role and presence:** Current job, location, availability, death, absence, or succession.

### 7.2 Memory record fields

- Memory ID and version.
- Subject and observer.
- Event ID or conversation ID.
- Time / relative sequence.
- Location.
- Summary of what happened.
- Directly witnessed or reported.
- Confidence / uncertainty.
- Emotional or practical relevance, using a small controlled scale if needed.
- Related obligation or relationship evidence.
- Expiry / decay rule, if any.
- Whether the memory can be shared.
- Source and persistence policy.

### 7.3 Memory behavior

NPCs may:
- Recall a meaningful promise.
- Ask about an unresolved task.
- Thank or challenge the player for a witnessed action.
- Correct a misunderstanding after receiving evidence.
- Refer to a person who is absent or dead.
- Forget low-value ambient details.
- Remember a rumor while still being wrong about it.

NPCs must not:
- Know actions they did not witness and no credible source reported.
- Recall private conversations they were not part of.
- Treat a rumor as verified fact.
- Transfer another person's memories through succession.
- Repeat the same callback on every interaction.
- Claim a task was completed if its durable world-state record says otherwise.

### 7.4 Memory decay and retention

Not all information has equal persistence:
- Important promises, deaths, family relationships, and major shared events should be durable.
- Routine greetings and low-impact ambient remarks may be ephemeral.
- Rumors may fade, spread, or mutate according to source and social context.
- A memory's decay must not erase a still-active obligation or objective world fact.
- Death does not delete the historical record; it changes who can personally recall or communicate it.

Avoid hidden decay that makes the player feel the game has arbitrarily forgotten a major action.

### 7.5 Succession and generational continuity

A successor is a new person. They may inherit:
- A formally transferred role or responsibility.
- Records, letters, maps, or archives that physically remain.
- Items and resources that are actually transferred.
- Public stories or teachings that someone communicated.
- Institutional procedures and agreements, if still maintained.

They do not automatically inherit:
- The previous character's personal memories.
- Private conversations they never heard.
- Personal trust or friendship.
- Skills without training or an approved inheritance mechanism.
- A promise made personally by the deceased, unless they explicitly accept responsibility for it.

Dialogue must distinguish “I was told,” “I read,” “I remember,” and “I believe.”

---

## 8. Relationship expression through dialogue

The GDD supports dynamic relationships and social consequences. Dialogue should express these through specific evidence and contextual behavior rather than a single universal affinity score.

### 8.1 Relationship dimensions

Where supported by the full-game systems, dialogue may react to:
- Trust.
- Reputation.
- Trade access.
- Territorial access.
- Security posture.
- Obligations.
- Knowledge access.

These dimensions must remain distinct. A character may distrust the player personally but still honor a trade agreement. A group may allow passage without friendship. A fulfilled obligation may improve reliability without creating affection.

### 8.2 Relationship state presentation

Do not expose raw internal scores in ordinary dialogue. Show understandable states through:
- Available topics.
- Willingness to share specific information.
- Terms offered.
- Personal distance or familiarity.
- Requests for proof or safeguards.
- Acknowledgment of fulfilled or broken commitments.
- Changes in access or cooperation.

The player should be able to infer why a response changed.

### 8.3 No universal approval meter

Avoid dialogue that repeatedly asks the player to optimize a hidden approval score. Relationship outcomes should be grounded in actions, evidence, shared history, and the interests of the speaker.

---

## 9. Requests, promises, negotiation, and trade

### 9.1 Requests

Every request must define:
- Who needs what and why.
- Whether the need is urgent or optional.
- What the requester knows.
- What the player is being asked to do.
- Expected cost in time, items, risk, or access.
- Whether the request can be delegated.
- What happens if declined, delayed, failed, or abandoned.
- Whether the request expires and why.

A request is not a quest obligation until the player explicitly accepts it.

### 9.2 Promises and commitments

Distinguish:
- Casual intention.
- Conditional offer.
- Explicit promise.
- Formal agreement.
- Completed obligation.

Do not record a promise from ambiguous dialogue. Confirmation should be explicit when a commitment has meaningful cost.

### 9.3 Negotiation

Negotiation options should reflect the actual leverage available:
- Offer or request a specific resource.
- Propose a limited exchange.
- Set a boundary.
- Ask for evidence.
- Offer a service.
- Request time.
- Withdraw.
- Accept the other party's terms.
- Decline.

Do not create a persuasion minigame unless separately approved. Outcomes should derive from credible interests, evidence, capabilities, prior conduct, and context.

### 9.4 Trade clarity

Before confirming a trade, show:
- Items and quantities exchanged.
- Any currency or equivalent resource.
- Any additional obligation.
- Whether the exchange is one-time or recurring.
- Whether the terms can change.
- Confirmation and cancellation behavior.

Dialogue flavor must never obscure transaction facts.

---

## 10. Ambient dialogue, barks, and reactive lines

### 10.1 Ambient dialogue

Ambient lines create local texture. They should:
- Be optional and interruptible.
- Reflect current location, activity, weather, threat, and known world state only when appropriate.
- Avoid repeating at high frequency.
- Avoid revealing information to the player that the speaker could not know.
- Remain understandable when heard without the preceding line.
- Avoid implying a major quest or promise unless one is actually available.

### 10.2 Barks

Barks are short reactive lines for:
- Immediate danger.
- Movement and coordination.
- Resource discovery.
- Successful or failed interaction.
- Injury or exhaustion when relevant.
- Witnessed events.
- Important social callbacks.

Barks must be concise, spatially clear, and non-repetitive. Use cooldowns and event priorities rather than playing every eligible line.

### 10.3 Priority classes

Suggested priority ordering:
1. Critical survival warning.
2. Immediate tactical coordination.
3. Mission-critical information.
4. Important social or world-state reaction.
5. Contextual ambient remark.
6. Decorative idle chatter.

Higher-priority audio/subtitle events may interrupt lower-priority events. Critical information must not be lost because an ambient line is playing.

### 10.4 Variation and repetition control

For each bark group:
- Define event conditions.
- Define speaker eligibility.
- Define priority and cooldown.
- Define variation pool.
- Define repetition cap or suppression rule.
- Define whether it is one-time, per-session, per-event, or repeatable.
- Define localization and subtitle behavior.

Do not use random line selection when the line contains state-specific information. Select only from lines valid for the current context.

---

## 11. Dialogue for absence, death, grief, and role change

### 11.1 Presence states

Conversation systems must distinguish:
- Present and available.
- Present but busy.
- Away on a known task.
- Missing / location unknown.
- Confirmed dead.
- Retired or role transferred.
- Unavailable due to scenario or current world state.

“Missing” is not equivalent to “dead.” Do not write dialogue that confirms death without evidence.

### 11.2 Death and grief

The GDD allows death to have social consequences, including mourning, changes in morale, relationships, and vacant responsibilities. Dialogue should express grief with variation and restraint.

Avoid:
- Identical grief lines for every character.
- Permanent dialogue loops that force the player to revisit grief.
- Treating grief as a simple numerical debuff.
- Making every death trigger a lengthy cutscene.
- Allowing NPCs to speak as if a dead person were still present.

Characters may remember the deceased differently. Their accounts are personal memories, not necessarily complete objective biographies.

### 11.3 Role transfer

When a role changes hands:
- Identify the new responsible person.
- Clarify which duties and agreements transfer.
- Clarify what remains personal to the previous holder.
- Allow uncertainty and disagreement about legitimacy.
- Do not make the new holder automatically trusted by everyone.

---

## 12. Dialogue content data contract

Every production dialogue unit must use stable IDs independent of displayed text and language.

### 12.1 Conversation asset fields

- Conversation ID and version.
- Quest / event / location references.
- Entry conditions.
- Speaker roster and role requirements.
- Scenario compatibility.
- Start and exit conditions.
- Time and interruption behavior.
- Initial player knowledge assumptions.
- Required information and provenance.
- Conversation graph / node IDs.
- Choice IDs and intent labels.
- Spoken line IDs.
- State conditions and effects.
- Relationship / obligation evidence.
- Memory records created or updated.
- One-time and repeat behavior.
- Save / persistence requirements.
- Audio and subtitle requirements.
- Localization keys and translator notes.
- Accessibility notes.
- QA acceptance criteria.
- Canon status and approval reference.

### 12.2 Line asset fields

- Line ID and version.
- Speaker ID.
- Language-neutral intent.
- Source text.
- Knowledge class and source.
- Emotional context.
- Delivery direction.
- Context tags.
- Preconditions.
- Priority / interruption class.
- Subtitle grouping.
- VO asset reference, if applicable.
- Pronunciation notes.
- Character limit guidance, not an absolute universal cap.
- Localization notes.
- Repeat/cooldown policy.
- Canon status.

### 12.3 Node types

Recommended controlled node types:
- Entry
- Line
- Choice
- Condition
- StateChange
- InformationGrant
- InformationCheck
- MemoryWrite
- Agreement
- Trade
- QuestTransition
- Wait
- Exit
- Interrupt
- Fallback

Use explicit state changes rather than hidden side effects inside a line node.

### 12.4 Stable identifiers

Use stable IDs such as:
- `CONV_<CONTEXT>_<NNN>`
- `NODE_<CONTEXT>_<NNN>`
- `LINE_<CHARACTER_OR_SYSTEM>_<NNN>`
- `CHOICE_<CONTEXT>_<NNN>`
- `INFO_<DOMAIN>_<NNN>`
- `MEM_<DOMAIN>_<NNN>`
- `RUMOR_<DOMAIN>_<NNN>`

IDs must not contain translated display text. Retired IDs should not be reused.

### 12.5 Example neutral schema (illustrative only)

```yaml
conversation_id: CONV_SAMPLE_001
version: 1
status: PROPOSED
context:
  quest_id: null
  event_id: null
  scenario_tags: []
entry:
  speaker_id: ROLE_SAMPLE
  conditions: []
  interruption_policy: interruptible
knowledge:
  grants: []
  checks: []
nodes:
  - node_id: NODE_SAMPLE_001
    type: Line
    line_id: LINE_SAMPLE_001
    next: NODE_SAMPLE_002
  - node_id: NODE_SAMPLE_002
    type: Choice
    choices:
      - choice_id: CHOICE_SAMPLE_001
        intent_key: dialogue.choice.ask_more
        spoken_line_id: LINE_SAMPLE_002
        effects: []
      - choice_id: CHOICE_SAMPLE_002
        intent_key: dialogue.choice.decline
        spoken_line_id: LINE_SAMPLE_003
        effects: []
exit:
  conditions: []
persistence:
  idempotent_effects: true
  resume_node: NODE_SAMPLE_002
canon_status: PROPOSED
```

This schema is illustrative. Engineering must validate it against the actual dialogue runtime and save architecture before implementation.

---

## 13. Localization and multilingual production

The GDD requires multilingual support from the beginning, including Persian RTL. Localization is a production requirement, not a final polish pass.

### 13.1 Source-language policy

The production team must nominate one authoritative source language for each content release. Do not mix source-language ownership across files without an explicit policy.

Source text must be:
- Clear and context-rich.
- Free of avoidable idioms that cannot be translated.
- Written with speaker, audience, intent, and scene context available.
- Stored separately from code and stable IDs.
- Reviewed for meaning, tone, character voice, and continuity.

**Proposed source-language default:** author the authoritative narrative/dialogue source in English, with Persian as the first-class initial localization. This keeps one source of truth for IDs, editorial review and downstream translation while preserving full Persian RTL support. A release may add further languages without changing the source record. This is a production default, not Canon or a restriction on the Product Owner's future language decision.

### 13.2 Translation keys

Every player-facing string must have a stable localization key. Do not use the source sentence as the key.

Required metadata:
- Key and version.
- Source text.
- Speaker / UI context.
- Intended meaning.
- Character voice notes.
- Variables and formatting rules.
- Gender/number/plural considerations where relevant.
- Maximum layout guidance where useful.
- Translator notes.
- Reviewer status.
- Screenshot or scene context for final QA.

### 13.2.1 Stable localization-key format — Proposed

Use `LOC_<DOMAIN>_<OWNER_ID>_<CONTENT_ID>_<FIELD>` for authored player-facing strings. Examples:
- `LOC_DIALOGUE_CHR_NPC_001_LINE_001_TEXT`
- `LOC_QUEST_MQ_07_OBJECTIVE_01_TITLE`
- `LOC_ITEM_FOOD_BASIC_RATION_DISPLAY_NAME`
- `LOC_UI_INVENTORY_WEIGHT_LABEL`

Rules:
- Keys are authored in the content record; they are never generated at runtime from display names or source text.
- One semantic string has one key. If tone, speaker, context or meaning changes, create a new key rather than reusing a misleading translation.
- Variables use named placeholders with declared type/format; translators receive the complete context and plural/gender rules.
- Every release records source language, content version and translation status per key. Missing non-critical translation falls back to the authoritative English source; missing critical safety/cost/objective text blocks release rather than rendering blank.
- Persian remains a first-class localization with full RTL/bidi and mixed numeral validation; key IDs themselves remain language-neutral.



### 13.3 Text expansion and layout

UI must tolerate translation expansion and contraction. Do not hard-code text boxes to source-language length.

Test:
- Long and short strings.
- Multi-line subtitles.
- Choice labels.
- Names and item references.
- Variables inserted into sentences.
- Font fallback and glyph coverage.
- Controller navigation and focus.
- Text scaling and accessibility settings.

Never truncate critical information or a cost disclosure without a safe fallback.

### 13.4 Persian and RTL requirements

Persian support must be tested as a first-class language path:
- Correct right-to-left paragraph and line flow.
- Correct bidirectional handling for embedded Latin IDs, numbers, units, and punctuation.
- Appropriate Persian-capable font and complete glyph coverage.
- Correct shaping and joining of Persian letters.
- Correct handling of Arabic/Persian character variants and normalization.
- Correct placement of punctuation, parentheses, brackets, quotation marks, and inline numbers.
- Mirroring of layout only where semantically appropriate; not every icon or world direction should be mirrored.
- Choice focus, controller navigation, menus, and dialogue progression must remain intuitive.
- Mixed Persian/English text must not reorder IDs or technical tokens.
- Subtitle timing and line breaks must be reviewed on actual supported display sizes.

RTL validation must be performed in the running game, not only in a spreadsheet or translation editor.

### 13.5 Voice and subtitles across languages

Voice-over availability is a separate production decision from text localization. Do not assume every language receives full dubbing.

For each language, define:
- Text-only, subtitle, partial VO, or full VO scope.
- Subtitle timing and speaker identification.
- Whether barks are localized or use a shared audio language.
- Pronunciation guidance for names and terms.
- Accessibility alternatives for audio-only information.

No essential gameplay information may be available only through voice.

### 13.6 Localization QA

Each supported language requires:
- Linguistic review by a qualified reviewer.
- In-context review in the game.
- Character voice consistency review.
- Terminology consistency.
- RTL/bidi test where applicable.
- Variable and plural test.
- Subtitle timing and readability.
- Font and glyph test.
- Controller and keyboard navigation test.
- Regression review after source text changes.

---

## 14. Accessibility and player comprehension

Dialogue must remain usable during varied play styles and on the target hardware.

Required considerations:
- Adjustable subtitle size.
- Background/contrast support for subtitles.
- Speaker identification when multiple characters speak.
- Distinction between speech, radio, and environmental audio.
- Optional subtitle display for non-verbal but meaningful communication.
- Clear indication of the active speaker.
- Readable choice text and focus states.
- No choice that requires rapid reaction unless explicitly designed and tested as an action event.
- Re-openable journal or record for important information, where supported by the game.
- Avoid color-only communication.
- Avoid requiring audio to understand an objective or threat.

Dialogue should not obscure the player, critical threats, or essential navigation.

---

## 15. Audio and voice-over production

### 15.1 Voice-over scope

Voice-over scope is a production planning decision. This bible does not approve full voice acting for every line or language.

Prioritize, if voice is used:
1. Critical gameplay callouts.
2. Main authored conversations.
3. Important character reactions.
4. Reusable contextual barks.
5. Optional ambient chatter.

### 15.2 Recording requirements

Every recorded line needs:
- Stable line ID.
- Character and scene context.
- Intended emotion and intensity.
- Pace and emphasis guidance.
- Pronunciation reference.
- Alternate takes where state or delivery changes meaning.
- Clean source recording and metadata.
- Retake/version tracking.
- Rights and performer release tracking.
- Localization and lip-sync implications.

### 15.3 Performance direction

Direct actors toward natural, restrained delivery. Avoid instructing every line as “sad,” “angry,” or “urgent.” Give the actor the objective, what the character knows, who they are speaking to, and what they want from the exchange.

### 15.4 Audio implementation

Audio must support:
- Priority and interruption.
- Ducking of ambient audio when needed.
- Spatial position and distance.
- Subtitle synchronization.
- Repeat suppression.
- Save/load continuity where relevant.
- Fallback when an audio asset is missing.

A missing voice asset must not break the conversation or hide its text.

---

## 16. Quest and world-system integration

Dialogue assets must integrate with `MAIN_QUEST_CATALOG.md` and world-state systems without owning the authoritative state of unrelated gameplay systems.

### 16.1 Quest integration

Every quest conversation must identify:
- Quest ID and current state.
- Entry and exit transitions.
- Information granted or checked.
- Choice and outcome IDs.
- Obligations created or fulfilled.
- Consequences applied by the quest/world layer.
- Re-entry behavior.
- Character death/absence fallback.

Dialogue may request a state change; the quest/world system validates and commits it.

### 16.2 World event integration

Reactive dialogue may respond to:
- Local threat changes.
- Route access changes.
- Resource or service availability.
- A witnessed death or disappearance.
- Weather and environmental conditions.
- A completed or broken agreement.
- A significant community decision.

Only use events that actually exist in the current world state. Do not create bespoke dialogue hooks that require a new simulation system solely for flavor.

### 16.3 Delegation and absence

If a task is delegated, dialogue must reflect who accepted it and what they can reasonably report. A report may be delayed, incomplete, or unavailable if the actor is away, missing, or dead. Do not fabricate successful completion.

### 16.4 Faction integration

Faction dialogue may reflect distinct institutional priorities and agreements. It must not assume all members share the same beliefs or know all faction information. If a proposed faction is absent from a scenario, its dialogue and dependencies must be omitted or replaced only by a credible alternative.

---

## 17. Writing workflow and review gates

### 17.1 Production sequence

1. Confirm the narrative purpose and player-facing need.
2. Confirm the character's voice profile and knowledge boundaries.
3. Confirm the scene's world-state and scenario availability.
4. Define conversation entry, exit, and interruption behavior.
5. Build the conversation graph and choice intent labels.
6. Tag all information with source and knowledge class.
7. Record state changes and persistence requirements.
8. Draft source-language dialogue.
9. Conduct narrative and character-voice review.
10. Conduct gameplay readability and choice-fairness review.
11. Localize and review in context.
12. Record and implement VO only within approved scope.
13. Run save/load, interruption, death/absence, and scenario QA.
14. Obtain approval for any Canon-changing content.

### 17.2 Review gates

- **Narrative purpose:** Does the conversation have a clear job?
- **Character voice:** Could this character plausibly say this?
- **Knowledge integrity:** How does the speaker know this?
- **Truth integrity:** Is fact, belief, rumor, and uncertainty clearly separated?
- **Choice integrity:** Are intent, costs, and outcomes fair?
- **Continuity:** Does the line reflect current world and character state?
- **Scope:** Does this require a system or content outside the approved build?
- **Localization:** Can the meaning and tone survive translation?
- **Accessibility:** Can the player understand and navigate it?
- **Technical:** Are nodes, IDs, effects, and persistence deterministic and idempotent?

### 17.3 Definition of done

A conversation is production-ready when:
- Its purpose and audience are explicit.
- All speakers have approved or explicitly Proposed voice profiles.
- Knowledge sources and uncertainty are recorded.
- Choices and consequences are distinct and understandable.
- Exit, interruption, and re-entry behavior are defined.
- Death, absence, and role changes are covered.
- Persistent effects are idempotent and survive save/load.
- All text has stable localization keys.
- RTL and supported language layouts pass in-context review.
- VO and subtitle requirements are complete or explicitly out of scope.
- QA cases pass.
- Canon status and approval are recorded.

---

## 18. MVP 0.1 boundary

**This bible does not add a dialogue system or narrative-content requirement to MVP 0.1.** The approved MVP is a small survival vertical slice focused on movement and exploration, scavenging, zombie encounter and response, basic survival management, return to the safehouse, and saving.

Permitted dialogue content, if needed, is limited to minimal functional communication that directly supports the approved survival loop, such as a short interaction prompt or essential feedback line. It must not require:
- A branching conversation runtime.
- Persistent NPC memory.
- Relationship or faction dialogue states.
- Full quest dialogue.
- Voice-over production.
- A rumor or evidence investigation system.
- Generational or succession dialogue.
- Full localization content pipeline beyond what is already required by approved product-level architecture and release commitments.

The GDD's multilingual and Persian RTL direction remains a product requirement for the game. This document does not silently add a full dialogue content pipeline to the MVP; any implementation cost or scope change must be reviewed against `MVP.md` and escalated when necessary.

---

## 19. Open production questions (not Canon blockers)

The following production defaults are delegated and do not require another Product Owner questionnaire:
- **Source/localization:** English is the authoritative source; English and Persian are the initial language pair, with Persian first-class and full RTL QA.
- **Conversation UI:** compact focused panel with vertical choices/topic list; no default radial wheel.
- **Time:** normal 12× world time during ordinary dialogue; no hidden per-line time charge; explicit actions use their owning system's disclosed time cost; threats may interrupt.
- **Voice-over:** text-first with subtitles. No full-campaign voice acting or procedural conversation VO is required. Use nonverbal vocalizations and a small reusable set of contextual barks; only a small number of high-value narrative lines may receive VO if recording/localization/rights costs are covered. No gameplay-critical information may exist only in voice.
- **Durable memory:** persist promises/agreements, deaths, close relationship changes, shared major events, teaching/knowledge transfer, role handovers and consequential betrayals or rescues. Routine greetings, repeated ambient remarks and transient emotional reactions remain ephemeral unless they become a causal fact.
- **Relationship reactivity:** use the distinct existing dimensions (trust, reputation, access, obligations, knowledge and security posture); do not add a universal affinity score. Reactivity is event/context-driven, not a large combinatorial dialogue matrix.
- **Ambient dialogue:** event-triggered, location/context-specific and cooldown-controlled; no continuous chatter loops. Critical information is always available through readable text/UI, not only a bark.
- **Recording/localization:** author and review the complete source text first; localize the text before optional VO recording. Voice is a presentation layer and may be omitted without blocking the conversation.

Remaining work is content authoring and validation: write exact quest/conversation assets, assign stable localization keys, review knowledge provenance and test interruptions, absence/death, save/load, English/Persian RTL and player comprehension. These are production gates, not open design questions.

Escalate to the Product Owner only if a proposal changes the approved player identity or freedom, creates mandatory faction/leadership participation, establishes new historical truth, changes the approved generational model, or expands MVP scope. Other implementation details belong to narrative, dialogue, audio, localization, UX, engineering, and QA teams.

---

## 20. Canon and change control

- `GDD.md` and `DECISIONS.md` govern approved product decisions.
- `MVP.md` governs MVP scope.
- `WORLD_TIMELINE_TRUTH_LEDGER.md` governs historical truth and UNKNOWNs.
- `NARRATIVE_CONTENT_BIBLE.md` governs narrative principles.
- `CHARACTER_BIBLE.md` governs character role and identity frameworks.
- `FACTION_DOSSIERS.md` governs proposed faction concepts.
- `MAIN_NARRATIVE_OUTLINE.md` governs the proposed macro narrative.
- `MAIN_QUEST_CATALOG.md` governs proposed main quest concepts.
- This bible governs dialogue and conversation production standards but does not override any authority above.
- No sample line, conversation, rumor, or character profile becomes Canon through inclusion or implementation alone.
- Canon approval must be explicit and recorded in the authoritative document.
- Material changes must record affected IDs, knowledge dependencies, save implications, localization impact, VO impact, QA coverage, MVP impact, and approval status.

## Appendix A — Blank voice profile

- Character ID / Version:
- Canon status:
- Narrative role:
- Primary objective:
- Knowledge boundaries:
- Speech rhythm:
- Formality / directness:
- Sentence length:
- Vocabulary:
- Humor:
- Emotional expression:
- Stress behavior:
- Conversation habits:
- Relationship variations:
- Pronunciation:
- Localization notes:
- Neutral sample:
- Urgent sample:
- Disagreement sample:
- Vulnerable sample:
- Review / approval:

## Appendix B — Blank conversation brief

- Conversation ID / Version:
- Quest / Event / Scenario:
- Purpose:
- Speakers:
- Entry conditions:
- Player knowledge:
- Speaker knowledge and sources:
- Conversation beats:
- Choices and intent:
- Costs / commitments:
- Outcomes and state changes:
- Exit / interruption:
- Re-entry:
- Memory writes:
- Localization keys:
- VO / subtitles:
- Accessibility:
- Save / QA:
- Canon status:

## Appendix C — Blank information provenance record

- Information ID:
- Statement:
- Knowledge class:
- Source:
- Source's source:
- Time / location:
- Confidence and basis:
- Who knows:
- Player discoverability:
- Supporting evidence:
- Contradicting evidence:
- Truth Ledger reference:
- Consequences:
- Canon status:

## Appendix D — Guiding principle

**Every line must belong to someone, come from somewhere, and respect what that person could know.**
