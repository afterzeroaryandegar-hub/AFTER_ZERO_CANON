# W7.5 — Semantic Stable-ID Occurrence Classification: Construction / Module / Fault / Station

- Date: 2027-01-02
- Immutable baseline HEAD: `b3111696b1b5ac73282b897305ac976c90ccf25c`
- Scope: construction project definitions, module definitions, module repair profiles, module fault vocabulary, station/capability classes and related work-context values.
- Status: **PARTIAL — owner rosters and Proposed module export reconciled; W7.5 remains OPEN.**
- Authorities: `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md` §§3–5; `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md` §§11.1–11.2.10; `construction_module_catalog_full_game_v1.proposed.json`; Building/Construction audits.

## 1. Namespace ownership and identity boundaries

| Namespace | Semantic role | Must not be confused with |
|---|---|---|
| `construction.project.def.<family>.<purpose>` | Reusable authored project/worksite definition | Active project/work order instance, module definition, building instance |
| `construction.project.inst.<world_id>.<project_key>` | World-scoped accepted project instance | Reusable project definition or schema version |
| `construction.module.def.<family>.<purpose>` | Reusable module definition | Placed module instance, module capacity record, repair profile |
| `construction.module.inst.<world_id>.<module_key>` | World-scoped committed module instance | Definition ID, host anchor, station/job slot |
| `construction.module.repair.def.<family>.<purpose>.v1` | Versioned reusable repair profile for one module definition | Fault ID, repair work order, placed module instance |
| `fault.module.<module_family>.<fault>` | Owner-scoped diagnostic fault vocabulary; valid only under the exact repair-profile definition/version | Item, module definition, repair job/work order, global physical instance |
| `station.class.<domain>.<capability>.v1` | Reusable worksite/capability class | Placed station, concurrent job slot, module instance, guaranteed capacity |
| `work_context.*.v1` | Crafting work-context eligibility value (e.g. hand work or valid construction site) | Station-class definition or physical worksite identity |

The shared identity contract explicitly registers these distinctions as Proposed. It prohibits local creation of parallel global namespaces and keeps record-schema versions separate from content-definition versions.

## 2. Construction project definitions

Crafting/Construction §11.1 lists five Proposed project definitions:
- `construction.project.def.site.clearance`
- `construction.project.def.structure.repair`
- `construction.project.def.module.installation`
- `construction.project.def.access.control`
- `construction.project.def.outpost.establishment`

These are reusable work/project templates. The accepted worksite/project record is separately world-scoped. A project mention in a building brief or a module's source section does not create another project definition. These five do not add building archetypes or authorize a settlement simulator.

## 3. Module, repair-profile and fault roster

The Proposed JSON export `construction_module_catalog_full_game_v1.proposed.json` declares 12 records and contains 12 unique module IDs:
- shelter sleeping area; storage shelving;
- utility water storage and water treatment;
- medical treatment station; workshop workbench; food processing station;
- agriculture garden plot; husbandry poultry pen;
- defense barrier segment, reinforced gate and observation point.

Each module record has one distinct version-1 repair-profile ID. The export contains 12 unique repair profiles and 24 unique fault IDs (two diagnostic fault IDs per module). No duplicate module ID, repair-profile ID or fault ID was found in this export. All records remain PROPOSED.

Repair profiles are module-specific. A repair operation clears one selected compatible diagnosed fault and applies the defined integrity result; it does not create a module, create capacity, change ownership of stock/animals/people, or implicitly restore services. Fault IDs are only meaningful in the scope of their owning module repair profile/version.

The 20 module-to-host/graph/anchor bindings were reconciled in the preceding Building/Graph tranche. A module definition and its host binding do not constitute a placed module instance.

## 4. Station-class roster and work-context boundary

Crafting §7.1 lists exactly three station classes:
- `station.class.general_work_surface.v1`
- `station.class.workshop_repair_bench.v1`
- `station.class.food_water_processing_surface.v1`

The station-class crosswalk binds supported recipes to capability classes. The placed station's existence, access, capacity, condition and instance identity are owned by World/Building; Crafting validates recipe tags/capabilities. A station-class reference does not prove that a physical station is placed or operational.

The two recurring `work_context.*.v1` values are used as recipe eligibility contexts (hand work and valid construction site). They are not among the global definition namespaces listed in the identity contract. Keep them as owner-defined context values unless governance explicitly registers a broader namespace; do not silently promote them into station classes.

## 5. Semantic occurrence/use-site evidence

Primary owner evidence in `CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md`:
- §11.2.1 project roster: lines 606–619.
- §11.2.2 module roster and ownership: lines 620–640.
- §11.2.5 module-by-module content-definition register: lines 673–690.
- §11.2.8 detailed module values: lines 754–765.
- §11.2.10 repair-profile/fault roster and repair effects: lines 816–827.
- §7.1 station class roster and recipe-to-context crosswalk: lines 427–455.
- Recipe/station consumer crosswalk: lines 448–455; recipe use-site constraints also appear at lines 129–136.
- Owner-specific goat-enclosure boundary: line 669; it remains a Building-local anchor inside the existing farmstead, not a new module or building type.

The Proposed JSON export provides one record per module with exact `module_id`, `definition_version`, `repair_profile_id`, `fault_ids`, status and source section. Its 12 module records agree with the 12 module definitions and repair profiles in the owner roster.

## 6. Non-expansion and unresolved evidence boundary

- No 13th module is created by the goat-enclosure anchor; the goat enclosure is a Building-local host key and Agriculture-owned group state remains separate.
- Reinforced gate reuses an existing compatible portal; it does not create a new portal identity.
- Barrier segment uses an authored exterior perimeter key; no interior room is inferred.
- A station class does not grant capacity, access or a placed worksite.
- A repair profile does not create an independent fault namespace outside its module owner/version.
- No physical module, station, project, job slot, capacity, repair operation or runtime behavior was tested or claimed.

No Canon, MVP, save schema, migration, Proposed status or implementation authorization is changed by this classification.

## 7. W7.5 disposition and next work

**Construction project/module/repair/fault/station ownership: reconciled at the bounded owner-document and Proposed-export level.** Structural counts are five project definitions, 12 module definitions, 12 repair profiles, 24 fault IDs and three station classes.

**W7.5 remains OPEN; retain 99/100 design coverage.** Remaining work includes art/audio/localization/tag namespaces and other dotted families; complete per-occurrence semantic coverage across the current inventory; exhaustive current numbered-section endpoint reconciliation; checker evidence on the eventual final HEAD; and independent read-only reviewer sign-off.
