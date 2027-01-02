# W7.5 — Semantic Stable-ID Occurrence Classification: TR Truth Records and Dialogue Sample IDs

- Date: 2027-01-02
- Immutable baseline HEAD: `ffdce301c0489acd04ee1907f54e7b1b8c48c5c2`
- Scope: `TR-*` truth-record IDs and the proposed dialogue ID families/sample tokens in eight owner/consumer/audit documents.
- Status: **PARTIAL — bounded truth/dialogue tranche; W7.5 remains OPEN.**

## 1. Owner and canonical dispositions

### Truth records

`WORLD_TIMELINE_TRUTH_LEDGER.md` owns exactly fifteen truth records, `TR-001` through `TR-015`. The owner ledger classifies:
- `TR-001`–`TR-011`: CANON (with `TR-010` expressly Canon at the level of design direction).
- `TR-012` and `TR-013`: UNKNOWN.
- `TR-014`: CANON, compact fictional city with no real-world name/country/location requirement.
- `TR-015`: PROPOSED narrative policy; no definitive disclosure of collapse cause or zombie origin without approval.

A truth-record ID is not a timeline-period ID, runtime quest/event instance, dialogue node, or a claim-holder record. Truth/Belief/Claim/Rumor/Unknown provenance remains explicit.

### Dialogue identifiers

`DIALOGUE_CONVERSATION_BIBLE.md` owns the proposed language-neutral families:
`CONV_*`, `NODE_*`, `LINE_*`, `CHOICE_*`, `INFO_*`, `MEM_*`, and `RUMOR_*`.

The only concrete IDs observed in the inspected owner/sample excerpt are illustrative schema tokens:
- `CONV_SAMPLE_001`
- `NODE_SAMPLE_001`, `NODE_SAMPLE_002`
- `LINE_SAMPLE_001`, `LINE_SAMPLE_002`, `LINE_SAMPLE_003`
- `CHOICE_SAMPLE_001`, `CHOICE_SAMPLE_002`

These are sample-only tokens in an explicitly illustrative YAML schema. No active production conversation/node/line/choice/info/memory/rumor roster is claimed. No `DIA_*` parallel family is approved. Dialogue identity is not actor, quest, world-instance, or save-record identity.

## 2. Occurrence/use-site line index

| File | Exact lines | Classification |
|---|---:|---|
| `WORLD_TIMELINE_TRUTH_LEDGER.md` | 125–139 | The fifteen owner definitions `TR-001`–`TR-015`; statuses and source/constraint pointers are recorded per row. |
| `WORLD_TIMELINE_TRUTH_LEDGER.md` | 133, 135, 138 | Decision cross-references within the owner ledger; `D-009`, `D-010`, `D-014` are governance decision IDs, not TR IDs. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 2530–2531; 2537–2539; 2706 | Historical truth-ledger reconciliation: exact 15-ID roster, owner correction evidence and unresolved/proposed status history. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | 3252; 6871; 6873; 6877; 6988 | Historical truth-ledger checkpoints, prior inventory scan and cross-owner reference summaries. |
| `DIALOGUE_CONVERSATION_BIBLE.md` | 722–723; 746; 761; 764–765; 780 | §12.4 family grammar, sample schema definitions and illustrative sample-node/choice references. |
| `CHARACTER_BIBLE.md` | 455 | Owner-boundary consumer: dialogue families belong to Dialogue Bible; no parallel `DIA_*` family. |
| `CHARACTER_BIBLE.md` | 706 | Character-side dialogue identity/use reference; not a production roster definition. |
| `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` | 93; 101; 233 | Global owner map and proposed dialogue-content validation rules for stable ID/version resolution and typed owner-routed effects. |
| `NARRATIVE_CONTENT_BIBLE.md` | 346 | Narrative consumer reference to Dialogue Bible's proposed language-neutral families. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | 1829; 2250; 2552; 2563; 2774; 2782 | Historical owner/consumer and sample-only dialogue review; explicitly no active production roster. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | 5631; 6365; 6375; 6387; 6399; 6411; 6419; 6421; 6432; 6664; 7035; 7041 | Historical dialogue assurance, effect/recipient/provenance, idempotency and QA traceability evidence. |

## 3. Semantic boundary findings

- TR records preserve authored truth status and provenance. They do not determine unspecified collapse chronology, zombie origin, or other unknown facts.
- `TR-015` remains Proposed; no content-level definitive reveal is authorized by this classification.
- Dialogue family patterns are proposed content-asset identifiers, not evidence of a populated production dialogue database.
- The sample IDs in the YAML example must not be counted as active authored content or reused as production IDs without an explicit owner roster and versioned definitions.
- `D-*` decision IDs, `TA-*` architecture trace IDs, `T-*` timeline anchors and `TR-*` truth records remain distinct identity domains.
- No Canon, MVP, save schema, dialogue production status or gameplay behavior was changed.

## 4. Coverage boundary and next work

This tranche covers TR truth records and the observed dialogue sample/family tokens in eight named documents. It does not classify every `T-*` timeline anchor, scenario `S01`–`S03` use site, all governance/architecture/QA IDs, dotted namespaces, or every current Markdown/JSON occurrence. It does not close exhaustive numbered-section endpoint reconciliation or independent review. W7.5 remains OPEN; retain 99/100 coverage.
