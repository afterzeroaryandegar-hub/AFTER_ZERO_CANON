# W7.5 — Semantic Stable-ID Occurrence Classification: Art / Audio / Localization / Functional Tags

- Date: 2027-01-02
- Immutable baseline HEAD: `2e98200e278d5b8b55b551893c6f08853e33414d`
- Scope: production art and audio asset IDs, localization key conventions, item functional-tag vocabulary and the distinction between presentation references and gameplay identities.
- Status: **PARTIAL — bounded manifest and tag vocabularies reconciled; W7.5 remains OPEN.**
- Authority: `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §§3.2–3.3; `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` §16.2; `AUDIO_MUSIC_SOUNDscape_BIBLE.md` §15.4; `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` §12; `ITEM_RESOURCE_CONTENT_CATALOG.md` §§6.14–6.15.

## 1. Production asset identity namespaces

| Namespace | Owner and role | Boundary |
|---|---|---|
| `art.*` | Art/Animation production asset identity and revision | Asset identity is distinct from actor, building, item, gameplay event and placed world instance. An asset reference does not prove a source file exists. |
| `sfx.*` | Reusable sound-effect asset | The authoritative gameplay event/stimulus is owned by its gameplay system; playback never creates damage, access, inventory or perception truth. |
| `amb.*` | Reusable ambience/acoustic presentation asset | Environment/acoustic state remains authoritative; ambience is not a gameplay event identity. |
| `ui.feedback.*` | Non-spatial UI feedback asset | UI feedback does not emit zombie-hearing stimulus or gameplay state. |
| `music.*` | Reusable music/presentation asset | Narrative/threat/session state selects presentation; music does not create gameplay stimulus. |

The Content Identity Contract §3.2 registers these production namespaces and explicitly separates them from gameplay definitions, world instances and save-record schemas.

## 2. Bounded manifest counts

### Art/animation manifest — §16.2

The manifest contains exactly **20 unique Proposed `art.*` asset IDs**:
- 11 animation assets (`art.anim.*`);
- 4 VFX assets (`art.vfx.*`);
- 4 area-kit assets (`art.env.area-kit.*`);
- 1 common interactable-prop asset (`art.prop.interactable.*`).

Every row remains `UNASSIGNED_NOT_SHIP` until production source, creator/rights provenance, file, import profile, measured performance tier, review and approval evidence exist. The manifest maps minimum asset families; it does not claim that models, rigs, animations, VFX or licensed files have been created.

### Audio manifest — §15.4

The manifest contains exactly **30 unique Proposed audio asset IDs**:
- 24 `sfx.*` assets;
- 4 `amb.*` assets;
- 1 `ui.feedback.*` asset;
- 1 `music.*` asset.

All rows remain `UNASSIGNED_NOT_SHIP` until source/creator, rights holder, commercial-use license, attribution/derivative terms, source and processed files, format/import settings, loudness review, owner, revision and approval evidence are complete. Audio asset identity is not gameplay stimulus identity. Muting, voice stealing, gain, compression, culling or silence cannot change authoritative gameplay perception.

No duplicate exact IDs were found within either bounded manifest.

## 3. Localization keys are references, not translated identifiers

UX/UI §12 requires all player-facing strings to be externalized, stable localization keys to be used, and translated text never to serve as an identifier. Persian requires full RTL/bidi, glyph shaping, mixed-script, number/date and layout validation.

The Item Catalog §6.14 proposes a deterministic item-key convention:
- `loc.<item_id>.name`
- `loc.<item_id>.description`

The item ID remains the physical item identity; the localization key resolves presentation text only. Renaming a translated string does not rename the item. The current UX localization architecture does not establish a complete global locale-key registry or a universal key grammar for every UI/dialogue/quest string. Do not infer one from the item-specific `loc.<item_id>.*` convention.

English/Persian language and calendar presentation rules remain as defined in UX/UI and the project calendar decisions; localization does not create a second world-time identity or alter simulation/save truth.

## 4. Functional tags are a bounded metadata vocabulary

Item Catalog §6.15.1 declares **72 proposed `tag.*` strings** as the complete current functional-tag vocabulary assigned across the 50 item definitions. The vocabulary is grouped by owner domains including access, agriculture, combat, equipment, food, husbandry, information, materials, medical, recipe inputs, repair, survival, tools, utility, vehicle and water.

Tag semantics:
- A tag is classification/lookup metadata, not a separate item definition, gameplay event, capability instance or behavior owner.
- A consumer may use only tags declared in its own contract and item row.
- Exact `item_id`, quantities, batch provenance, compatibility, actor eligibility and authoritative owner checks remain mandatory; a matching tag alone does not authorize an action.
- New tags require registry change and cross-document review.
- Before executable export, each consumer must confirm its accepted subset and comparison semantics; unknown/duplicate/unconsumed tags must be reconciled.
- The item catalog assigns the Proposed vocabulary but does not create a second behavior authority.

The catalog explicitly states that the 72 strings remain Proposed and require typed-array export, duplicate/unknown-tag checks, owner-schema reconciliation and static/runtime compatibility validation before release. This audit does not perform or claim those deferred implementation tests.

## 5. Occurrence and owner evidence

- `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §3.2 — production art/audio namespace owner index and separation from gameplay/save identities.
- `ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md` §16.2 — 20 asset rows and UNASSIGNED_NOT_SHIP gate.
- `AUDIO_MUSIC_SOUNDscape_BIBLE.md` §15.4 — 30 asset rows, gameplay-stimulus separation and rights/provenance gate.
- `UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md` §§12.1–12.4 — stable localization keys, translated-text boundary, Persian RTL and localization QA.
- `ITEM_RESOURCE_CONTENT_CATALOG.md` §6.14 — deterministic item localization keys and asset binding policy.
- `ITEM_RESOURCE_CONTENT_CATALOG.md` §6.15.1 — 72-tag vocabulary, consumers, scope and registry governance.

## 6. W7.5 disposition and next work

**Art/audio asset identity, item localization-key convention and item functional-tag vocabulary: reconciled at the bounded owner-manifest level.** Counts are 20 art assets, 30 audio assets and 72 Proposed tag strings. No production asset or translation is claimed delivered.

**W7.5 remains OPEN; retain 99/100 design coverage.** Remaining work includes any other dotted namespaces and non-dotted stable-ID families not yet fully reconciled; complete per-occurrence semantic coverage across the current inventory; exhaustive current numbered-section endpoint reconciliation; checker evidence on the final audit HEAD; and independent read-only reviewer sign-off. No Canon, MVP, save schema, migration, production status or implementation scope changes.
