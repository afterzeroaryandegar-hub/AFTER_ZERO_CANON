# AFTER ZERO — W5 Director Recommendation Packet

- Status: **DRAFT — DIRECTOR RECOMMENDATIONS; NOT CANON**
- Branch: `docs/documentation-organization-2026-12-29`
- Scope: Community, economy and long-term simulation (W5)
- Authority: `GDD.md`, `DECISIONS.md`, and explicit Product Owner direction remain authoritative.

## Purpose

W5 already has substantial system rules across the Community Simulation, Economy, Agriculture, Crafting, Progression, Character and Persistence documents. This packet resolves the remaining design questions with bounded recommendations so the full design can be integrated. It does not convert proposals into approved Canon.

## 1. Three-community structure

**Recommendation:** retain exactly three primary communities in the base fictional city:

- Common Ground (`FAC_COMM_001`): shared shelter, care and community support.
- Relay Network (`FAC_LOG_002`): communications, route knowledge, transport and logistics.
- The Works (`FAC_WORK_004`): repair, limited production, infrastructure maintenance and food-production support.

Medical, watch/security and food-production functions remain integrated services or work roles, not additional factions. Do not add a fourth base-city faction or expand the city to justify extra groups.

## 2. Governance models

| Community | Recommended model | Authority boundary |
|---|---|---|
| Common Ground | Small council with delegated daily roles | Council retains high-impact decisions on admission, protected reserves, evacuation and shared policy; care and routine work are delegated. |
| Relay Network | Distributed coordinators with route/station-level authority | Coordinators control only assigned routes, loads and delivery commitments; no omniscient central command. |
| The Works | Role-based administration with a lead coordinator and specialist leads | Technical leads control safe work procedures and job scheduling; major resource commitments and relocation remain community decisions. |

Emergency authority is temporary, scoped to a recorded trigger, and subject to expiry or review. A leadership model is not a personality or morality label.

## 3. Membership overlap

**Recommendation:** one primary full-community membership per NPC survivor at a time. NPCs may hold service, trade, guest, family or work ties with other communities without becoming a second full member. Preserve the GDD exception for the player character: the player may join or leave a community and may establish an independent player community when world conditions allow; this is a later player-driven state, not a fourth initial community. Temporary hosted status is not membership. Transfers require explicit acceptance and a recorded change of obligations; no duplicate bed, food or water demand is created.

This keeps population, housing, reserve and responsibility accounting tractable while preserving cross-community relationships.

## 4. Relationship dimensions and player visibility

Keep the existing directional relationship vector: Trust, Reputation, Trade Access, Territorial Access, Security Posture, Obligations and Knowledge.

**Player-facing recommendation:**
- Always show observable access/service states and outstanding commitments.
- Show trust/reputation only as qualitative bands when the player has enough evidence.
- Do not expose exact hidden numeric scores or another community's private beliefs.
- Security posture is communicated through visible behavior, warnings and access decisions rather than a universal friendliness meter.
- Knowledge is not a reputation score; only information actually learned by the player is shown.

## 5. Diplomacy and conflict thresholds

**Recommendation:** do not use universal numeric friendship/hostility thresholds. Use explicit decision gates:
1. a known cause or credible report exists;
2. the affected community has received that information;
3. a relevant obligation, policy, access rule or threat is involved;
4. the community has capability and a feasible response;
5. its governance process authorizes the response.

Responses should escalate through communication, restriction, negotiation, mediation, withdrawal and only then coercive action where justified. Violence is never triggered solely by a hidden relationship score. Each consequential change records its cause and evidence.

## 6. Currency and barter

**Recommendation:** barter and negotiated service exchange are the default. Do not introduce a universal currency in the base game. Communities may use local accounting, debt, favors or agreed reference values, but these are not a globally accepted money item and must not create a new economy subsystem. A universal currency would require a separate product decision and world rationale.

## 7. Institutional continuity

**Recommendation:** preserve institutions through records, procedures, shared knowledge, facilities and obligations—not through automatic transfer of a dead or departed person's private memory or skill.

When a leader becomes unavailable, apply scoped delegation first if valid; otherwise use the community's governance process for interim leadership or succession. A successor keeps their own character state. Institutional records may survive even when a community disperses or dissolves. Dissolution never implies that every member died.

## 8. Community management complexity

**Recommendation:** the player gives priorities and approves consequential commitments; NPCs handle routine feasible work autonomously. The player should not assign every meal, bed, patrol or individual work minute. Show only actionable shortages, unresolved obligations, major policy choices and decisions requiring player authority. Avoid a city-wide spreadsheet or per-survivor micromanagement layer.

## 9. Full-game release boundary

Keep the existing three-community model, finite population baseline and macro simulation as the full-game design target. Do not imply that every advanced governance, diplomacy or regional simulation feature belongs in MVP 0.1. The existing MVP exclusions remain unchanged.

## 10. Cross-document completion actions

These recommendations should be reconciled into the controlling documents during W5 closeout:
- Community Simulation: governance mapping, membership overlap, visibility and escalation rules.
- Economy: barter default, no universal currency, and community exchange constraints.
- Character/Progression: institutional knowledge versus private memory and personal capability.
- GDD: concise player-facing community-management promise and complexity boundary.
- Cross-System Ownership Matrix: authority and state ownership for membership, reserves, obligations, knowledge and succession.

## 11. Review status

All items above are director recommendations, not Product Owner-approved Canon. They are intended to close accidental design gaps while preserving the approved product identity and existing three-community structure. Any recommendation that materially changes the approved GDD or `DECISIONS.md` must be escalated before it is treated as final.

**End of packet.**


## 12. Product Owner review — decision register (2026-12-30)

This register is the W5 closeout review surface. The items below remain Proposed until the Product Owner explicitly accepts, revises or defers them. The three-community initial roster and the existing player-created-community exception are preserved; they are not being re-opened as new faction-count proposals.

### Decision 1 — Governance mapping

**Director recommendation:** accept the bounded models in §2:
- Common Ground: small council with delegated routine roles.
- Relay Network: distributed route/station coordinators with authority limited to assigned routes, loads and commitments.
- The Works: role-based technical administration with specialist leads.

**Why:** differentiates the communities through how they coordinate work, without creating extra factions or overcomplicated political simulation.

**PO disposition required:** Accept / Revise / Defer.

### Decision 2 — Membership and transition accounting

**Director recommendation:** accept one primary full-community membership per NPC; service/work/trade/personal ties remain separate. Guest host is the sole support owner while hosting. Recruitment, guest conversion/departure, membership transfer and player-community formation commit membership, one sleeping assignment and support responsibility as one logical transition. Failed validation changes none of them.

**Why:** prevents duplicated population, bed, food/water demand and orphaned support obligations.

**PO disposition required:** Accept / Revise / Defer.

### Decision 3 — Relationship visibility and diplomacy

**Director recommendation:** show observable access, services, commitments and evidence-backed qualitative trust/reputation bands only. Do not show exact hidden scores or private beliefs. Consequential diplomacy requires a known cause, information receipt, relevant policy/obligation/threat, capability and local authorization; violence never triggers from a hidden score alone.

**Why:** preserves causality, player-readable feedback and non-omniscient communities.

**PO disposition required:** Accept / Revise / Defer.

### Decision 4 — Economy exchange model

**Director recommendation:** barter and negotiated service exchange remain the default; no universal currency item/system. Local debts, favors and work records are accounting/obligation records, not globally accepted money.

**Why:** fits the small community economy and avoids introducing a broad currency/pricing subsystem without a world need.

**PO disposition required:** Accept / Revise / Defer.

### Decision 5 — Institutional continuity

**Director recommendation:** agreements, records, procedures, shared knowledge, facilities and obligations may persist through death/absence/succession. Private memories, personal relationships, unshared discoveries and personal proficiency do not transfer automatically.

**Why:** enables community legacy without copying a character into their successor.

**PO disposition required:** Accept / Revise / Defer.

### Decision 6 — Population and reserve planning baseline

**Director recommendation:** retain the Proposed baseline already reconciled across Community and Economy:
- Initial opening roster of 18–28 organized members across the three primary communities; planning value 22. This is not a global or lifetime population cap.
- 28 initial assigned sleeping slots across those three communities; later capacity requires explicit valid shelter/bed acquisition or construction and support.
- Initial scenario range of 0–4 unaffiliated/transient survivors; not a lifetime city-wide cap. Hosting requires an existing available slot.
- Daily support: 1 FDSU + 1 WDSU per supported adult-equivalent.
- Protected reserve: 2 days; operating target: 3 days; tradeable surplus only above 4 days after reservations/commitments.
- Recruitment must preserve at least 2 days of projected food and safe-water coverage, except a specifically authored emergency override.

**Why:** gives a bounded, internally consistent scale for a compact fictional city and prevents automatic population/resource inflation.

**PO disposition required:** Accept / Revise / Defer.

### Decision 7 — Community-management experience

**Director recommendation:** accept the UX §8.3 information hierarchy: urgent needs/coverage first; actionable commitments and blocked work; grouped population/capacity; travel/support handoff state; and only consequential player-authority decisions. Routine NPC work remains autonomous. No per-survivor micromanagement or permanent exploration HUD dashboard.

**Why:** makes community management legible without turning the game into a spreadsheet.

**PO disposition required:** Accept / Revise / Defer.

### Decision 8 — Full-game boundary and validation status

**Director recommendation:** keep these systems as full-game design targets, not MVP 0.1 requirements. The QA-FT-COM and QA-FT-UI-COM cases are future validation requirements; they are not reported as executed tests.

**Why:** protects the approved MVP boundary and separates design specification from implementation evidence.

**PO disposition required:** Accept / Revise / Defer.

### Review handling

- A Product Owner acceptance promotes only the explicitly accepted item(s); it does not automatically approve the entire packet.
- Revisions must state the replacement rule and affected documents.
- Deferred items remain Proposed and must retain a named owner and a later review gate.
- No acceptance is inferred from silence, continued work, or this packet's presence in the repository.

**Current status:** awaiting Product Owner dispositions. No item in this register is marked Approved by this document.


## 13. Operating directive — autonomous design completion (2026-12-30)

The Product Owner has directed the design director to continue all remaining GDD work without pausing for item-by-item approval. The Product Owner will review the consolidated design later.

Accordingly:
- The eight recommendations in §12 are adopted as the **director's working design proposals** for purposes of completing and integrating the GDD.
- Their status remains **PROPOSED — pending consolidated Product Owner review**. This execution instruction is not retroactive Canon approval and does not authorize implementation or MVP expansion.
- The director may resolve routine design gaps, select bounded defaults, reconcile documents and record rationale without further approval requests.
- Material alternatives, assumptions, unresolved risks and any conflict with existing Approved Canon must remain explicit in the final review dossier.
- The previous item-by-item Accept / Revise / Defer workflow is superseded as a prerequisite for continuing work; it remains available as a later review mechanism.
