# W7.5 — Semantic Stable-ID Occurrence Classification: Narrative Families (MN / MQ / SQ / DE / END)

- Date: 2027-01-02
- Immutable baseline HEAD: `a26a861da616e951d52d2f53fce26def298d1cbb`
- Scope: selected narrative-family token occurrences in seven current owner/consumer/audit documents.
- Status: **PARTIAL — bounded narrative-family tranche; W7.5 remains OPEN.**

## 1. Owners and canonical dispositions

| Family | Owner | Canonical disposition |
|---|---|---|
| `MN-01`–`MN-08` | `MAIN_NARRATIVE_OUTLINE.md` | Eight narrative thread families; not eight mandatory quest chains. |
| `MQ-01`–`MQ-16` | `MAIN_QUEST_CATALOG.md` | Sixteen main-quest cards; scenario availability and actual prerequisites govern activation. |
| `SQ-001`–`SQ-016` | `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` | Sixteen trace IDs: five retained authored templates (`SQ-002`, `SQ-004`, `SQ-009`, `SQ-015`, `SQ-016`); eleven merged legacy concepts, not independently activated quests. |
| `DE-001`–`DE-016` | `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` | Sixteen trace IDs: thirteen active archetypes (`DE-001`–`DE-008`, `DE-010`–`DE-012`, `DE-014`, `DE-016`); three merged aliases: `DE-009 → DE-006`, `DE-013 → DE-007`, `DE-015 → DE-011`. `DE-000` is sample-only sentinel, not active. |
| `END-A`–`END-D` | `MAIN_NARRATIVE_OUTLINE.md` | Exactly four Proposed thematic ending families. Succession and open-world continuation are not additional endings. Historical `END-E`/`END-F` labels are non-active continuation labels, not ending families. |

The roster crosswalk independently records the family counts and alias dispositions. This classification does not promote Proposed content to Canon or authorize MVP implementation.

## 2. Occurrence/use-site line index

The ranges below enumerate every line containing a selected token from the five families in the seven inspected documents. Multiple family tokens may occur on one line. Ranges refer to the immutable baseline HEAD above.

| File | Family | Exact line ranges | Role |
|---|---|---|---|
| `MAIN_NARRATIVE_OUTLINE.md` | MN | 252; 261; 270; 279; 288; 297; 306; 315 | Eight owner definitions, one thread per line. |
| same | END | 428; 430; 438; 446; 454; 492–495; 497; 609 | Owner scope/definitions, ending eligibility criteria and ending/continuation boundary. |
| same | MQ | 502; 610; 612; 690 | Main-quest consumer references to MQ-15/MQ-16 succession and continuation handling. |
| `MAIN_QUEST_CATALOG.md` | MQ | 36–40; 48–55; 115; 134; 152; 170; 188; 206; 224; 242; 260; 278; 296; 314; 332; 350; 368; 386; 399; 467–472; 485–493; 503–518; 597 | Owner roster/movement maps, sixteen quest-card definitions, ending/succession cross-references, scenario availability matrix and MVP exclusion. |
| same | MN | 15; 48–55; 118; 137; 155; 173; 191; 209; 227; 245; 263; 281; 299; 317; 335; 353; 371; 389 | Narrative-thread owner crosswalk and quest-card consumer mapping. |
| same | END | 398; 432–435 | Ending-family consumer summary and four ending labels; no fifth/sixth family. |
| `SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md` | SQ | 94; 98; 111; 122; 135; 146; 159; 172; 185; 198; 209; 222; 235; 248; 261; 274; 285; 700–704; 860–864 | Owner roster, sixteen traceable side-quest entries, retained-template scenario matrix and alias/disposition references. |
| same | DE | 298; 300; 311; 322; 333; 344; 355; 357; 368; 370; 381; 392; 394; 405; 416; 418; 429; 440; 442; 453; 464; 466; 477; 640; 643; 708–720; 813; 865–877; 879 | Owner event roster, active event definitions, merged-alias notes, sample-only sentinel and event eligibility/record examples. |
| same | MQ | 100; 124; 148; 161; 174; 187; 211; 224; 237; 250; 263 | Merged side-quest concepts resolve to existing main-quest cards; no new MQ definitions. |
| `FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md` | MN | 36 | Eight-thread roster count and owner reference. |
| same | MQ | 37; 41; 50–53; 55–59 | Sixteen-card roster and cross-family references. |
| same | SQ | 38; 50–60 | Five retained-template count and eleven merged-concept mappings. |
| same | DE | 39; 51–52; 58–59; 64–66 | Thirteen-active count and three merged-event alias mappings. |
| same | END | 40 | Four-ending-family roster count. |
| `CHARACTER_BIBLE.md` | MQ | 557; 569; 581; 593; 605; 617; 629; 650–664 | Character-to-main-quest role/use-site references; these do not create quest definitions. |
| same | SQ | 569; 581; 593; 605; 629; 665–669 | Character profile references and explicit legacy SQ alias boundaries. |
| same | DE | 593; 605; 617; 670–680 | Character/event role references; no additional event archetypes. |
| same | END | 708 | Character/succession-related ending reference; no additional ending family. |
| `W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md` | MN | 2556 | Historical owner/consumer reconciliation for eight narrative threads. |
| same | MQ | 536; 540–541; 2557; 2590; 2891 | Main-quest count, MQ-15/MQ-16 distinction and audit crosswalks. |
| same | SQ | 537; 1795; 1826; 1889; 2558; 2590; 2595; 2781; 2891 | Retained/merged quest dispositions and historical reconciliation evidence. |
| same | DE | 537; 1885; 2559; 2589–2590; 2595; 2781; 2786; 2891; 3028; 3040; 3068; 3124 | Active/alias event dispositions, DE-000 sentinel and audit history. |
| same | END | 57; 541; 1330; 2560; 2639; 2779; 3068 | Four-family ending count, continuation-state boundary and historical review. |
| `FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md` | MQ | 1160–1161; 1200–1201; 1232; 1336; 1351; 1356; 1488; 1498; 1544; 1549; 1554; 1579; 3157; 3164; 5593; 5677; 6367; 6375; 6377 | Historical quest roster, role mapping, succession and cross-reference correction evidence. |
| same | SQ | 1161; 1202; 1489; 5593; 5595; 5614; 5677; 6367; 6904; 7103 | Retained five / merged eleven disposition, SQ-005 alias correction and historical audit evidence. |
| same | DE | 23; 1161–1162; 1490; 5593; 5675; 5677; 6367; 6798; 6904; 7037; 7161 | Active thirteen / merged three disposition, DE-000 sentinel and historical audit evidence. |
| same | END | 1332; 1423–1426; 1437; 1564–1565; 1567–1570; 3160; 3219; 3246; 6937 | Ending eligibility criteria and explicit historical rejection of END-E/END-F as ending families. |

## 3. Semantic boundary findings

- Narrative threads are thematic structures, not mandatory quest chains; main-quest activation remains scenario-dependent.
- Merged SQ concepts remain traceable for audit and historical context but are not independent quest templates.
- Merged DE aliases do not schedule separate events. The active event roster is thirteen archetypes; `DE-000` is sample-only.
- MQ-15 separates playable succession after permanent player death from NPC/community role handover. MQ-16 is open-world continuation by choice.
- Exactly four ending families remain. `END-E` and `END-F` are historical continuation labels only.
- W7 and Progress/Recovery mentions are historical review/checkpoint uses, not new definitions.
- All Proposed status and scenario-presence constraints remain unchanged.

## 4. Coverage boundary and next work

This tranche covers five selected narrative ID families in seven named documents. It is not a full semantic transcript of the current repository; dialogue sample IDs, scenario IDs, timeline IDs, dotted namespaces, other owner families, and every remaining consumer file still require separate classification. It does not close exhaustive current numbered-section endpoint reconciliation or independent review. W7.5 remains OPEN; retain 99/100 coverage.
