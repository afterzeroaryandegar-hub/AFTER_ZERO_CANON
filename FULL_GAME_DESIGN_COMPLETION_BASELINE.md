# AFTER ZERO — Full-Game Design Completion Baseline

- Version: 1.0
- Date: 2026-12-29
- Status: **DESIGN CONTRACT COMPLETE — RECOMMENDED, NOT PRODUCT-OWNER CANON**
- Authority: `GDD.md`, `DECISIONS.md`, and `MVP.md` remain controlling.
- Purpose: close delegated design gaps with one coherent, deliberately compact recommendation set. This document is a production handoff baseline, not an implementation report or proof of balance.
- Scope: full-game design direction only. It does not expand MVP 0.1, authorize implementation, or change any approved product decision.

## 1. Executive direction

AFTER ZERO is a grounded, single-player, offline 3D zombie-survival game about surviving alone, exploring a damaged town, building a dependable safehouse, forming relationships with other survivors, and leaving something meaningful behind.

The game should feel substantial through interconnected systems and meaningful local choices—not through an enormous map, hundreds of districts, exhaustive simulation, or endless content catalogs.

**Production rule:** prefer a small number of complete, reusable systems over a large number of shallow features. Any detail that does not materially improve survival decisions, exploration, human relationships, community continuity, or legacy should be simplified or removed.

### 1.1 Fixed product foundations

The following remain governed by approved sources and are not changed here:

- 3D zombie survival; single-player and fully offline.
- Windows PC is the initial production platform.
- Elevated third-person oblique camera with free 360-degree rotation and isometric readability.
- Stylized Realistic 3D art direction; not pixel art, generic low-poly, voxel, or 2D.
- Ordinary customizable survivor; no mandatory heroic identity or special powers.
- Survival, exploration, community, meaningful choices, permanent death, succession, and generational legacy.
- Combat is dangerous; stealth, avoidance, escape, and negotiation are valid alternatives.
- Infection is bite-caused and separate from ordinary illness.
- Inventory is weight/capacity based, not grid or slot based.
- Crafting and construction are moderate in complexity.
- Multiplayer, co-op, online services, cloud dependency, accounts, and microtransactions are outside current scope.
- MVP 0.1 remains exactly as specified in `MVP.md`.

## 2. World and city — compact recommended baseline

### 2.1 Setting

**Recommended fictional city name:** Greybridge.

Greybridge is a modest, fictional regional town that grew around one river crossing, a small commercial center, a hospital, a rail/industrial area, and surrounding residential neighborhoods. The country is intentionally unnamed. No real city, nation, or historical disaster is implied.

The town's architecture is a coherent result of ordinary development over time: an older stone-and-brick center, practical post-war housing, later commercial blocks, modest industrial buildings, and a few newer public structures. International migration and trade explain limited variation in façades, shopfronts, signage, and household details. Architectural influences are blended naturally; districts are not designed as separate continent-themed attractions.

### 2.2 Geography and scale

Use one main river as the town's strongest geographic feature, with a low ridge or wooded rise on one side and flatter residential/industrial ground on the other. The river explains the old crossing, the bridge, the rail/industrial corridor, and why some routes become important without requiring a giant metropolitan layout.

The playable town should be **compact and continuous**, sized around meaningful walking and driving journeys. Use five broad district identities, not dozens of independently simulated districts:

1. **Old Centre** — older streets, civic buildings, small shops, apartments, public square.
2. **North Homes** — the opening residential neighborhood, schools, corner shops, small parks, ordinary houses.
3. **Market Ward** — denser mixed-use streets, grocery/retail, services, workshops and modest commercial blocks.
4. **Riverside Works** — river crossing, rail siding, warehouses, utility buildings and light industry.
5. **South Edge** — lower-density homes, allotments, fields, roadside services and access toward the outskirts.

A local clinic is a landmark within or adjacent to the Old Centre; it does not need a campus or its own district. A single main road, secondary streets, alleys, footpaths and a small number of meaningful bottlenecks are sufficient. Provide more than one practical route between major areas. The bridge is important but must not be the only way to complete the game.

**Scale constraint:** no sprawling multi-city map, distant province simulation, airport, extensive subway network, or dozens of bridges in the initial full-game plan. Exact map dimensions and building counts are production tuning values and must be chosen against measured performance and traversal time.

### 2.3 World landmarks

Keep a small, memorable landmark roster:
- The old river bridge.
- The town square and civic hall.
- The local clinic.
- The Riverside rail depot and warehouse.
- The North Homes school or community building.
- A water/power utility site.
- A modest farm/allotment area at the South Edge.

Each landmark must serve at least two purposes among navigation, story, resources, route choice, community activity, or risk. Do not add landmarks solely to make the map look larger.

### 2.4 Opening scenario

The default opening begins in an ordinary home in North Homes, approximately four months after the initial collapse, consistent with the GDD. The player starts alone, with limited supplies and no prepared base. The first playable goals are to assess immediate safety, search nearby rooms, identify a short scavenging route, encounter a credible local threat, and return to a defensible shelter.

The opening should not require a cinematic exposition dump, a faction assignment, a forced combat tutorial, or a definitive explanation of the outbreak. The recommended default opening is early autumn, day 12 of a four-season, 360-day fictional calendar, at approximately 17°C under partly cloudy skies and light wind. This is a director-set scenario recommendation; alternate starts may vary conditions without changing the approved temperature rules. No real-world date or country is assigned.

**Recommended launch scenario count:** three authored starts in the same town: the default early-autumn North Homes start, a cold winter North Homes start, and a spring Market Ward apartment start. They vary local supplies, shelter, threat and initial knowledge without generating a different city or assigning a faction.

**Recommended initial player state — Proposed tuning baseline:**
- Health: 100/100; no active physical injury and no Zombie Infection.
- Hunger: 80/100; Thirst: 80/100; Fatigue: 85/100; Exposure: 0/100.
- Carry: `item.gear.clothing.base.outfit` (1.50 kg, condition 100; ordinary shirt, trousers, footwear and basic underlayer as one equipped item); `item.gear.carry.pack` (1.00 kg, condition 100); one sealed `item.food.basic.ration` (0.45 kg, +35 Hunger; carried batch age 7 days at scenario start); one `item.water.safe.drink` unit (1 L / 1.00 kg, +40 Thirst); and one `item.utility.light.source` hand-crank light (0.40 kg, condition 100; no separate battery required). Starting carried mass is 4.35 kg before any scenario-specific weather layer. No spare ammunition, battery or second ration is guaranteed.
- No guaranteed firearm, special infection medicine or purpose-built combat weapon. A household object may serve as an improvised defensive option if present in the authored home.
- Home containers contain a small, scenario-seeded selection of ordinary supplies; no guaranteed high-tier loot.

These starting values create a short but non-emergency preparation window. They are proposed and must be tuned through an opening-session playtest.

### 2.5 Scenario start-state manifest — Proposed

All three starts use the same player identity rules and initial core-state envelope: Health 100, no injury, no Zombie Infection, Hunger 80, Thirst 80, Fatigue 85 and Exposure 0. The default carried-item manifest in section 2.4 applies to all starts unless a scenario row explicitly substitutes a weather garment. A scenario may not grant a hidden skill, faction allegiance, special immunity or unique leadership status.

| Scenario | Start facts | Guaranteed scenario-specific support | Local supply/threat envelope | Exclusions |
|---|---|---|---|---|
| SCN-01 — First Quiet Morning | North Homes ordinary home; year-index 0, year-day 192 (day 12 autumn); 120 days after collapse; 17°C dry partly-cloudy morning | Default carry manifest only; one ordinary home with limited searchable containers | one additional sealed basic ration and 1 L of untreated water in home containers; one nearby credible threat cue and at least one viable exit/scavenge route | No guaranteed firearm, ammunition, special infection medicine, prepared base or faction contact |
| SCN-02 — Cold Shelter | North Homes alternate home; year-index 0, year-day 318 (day 48 winter); 246 days after collapse; approximately 2°C | One usable warm layer is available inside the starting home before the player must enter exposed outdoor space | Food and safe water remain limited; a nearby route offers a recoverable supply opportunity; cold is a meaningful planning pressure but not unavoidable opening damage | No forced outdoor exposure before the player can access the warm layer; no automatic illness or injury |
| SCN-03 — Above the Market | Market Ward apartment above a shop; year-index 1, day 35 of spring; 323 days after collapse; approximately 22°C | Default carry manifest; apartment provides a short-term defensible interior but limited secure storage | More nearby commercial salvage than SCN-01, balanced by denser routes, greater sound exposure and less secure shelter; no guarantee that the shop is intact or stocked | No high-tier loot guarantee, no free vehicle and no forced merchant/faction interaction |

### 2.6 SCN-01 opening-home stock manifest — Proposed

The default First Quiet Morning home contains exactly two guaranteed searchable stock containers:

| Container instance key | Physical placement | Exact content |
|---|---|---|
| `container.inst.<world_id>.scn01_home_pantry` | Kitchen/pantry storage | `item.food.basic.ration` ×1, sealed, batch age 120 days at scenario start (180-day sealed shelf-life) |
| `container.inst.<world_id>.scn01_home_water_storage` | Kitchen water storage | `item.water.untreated` ×1 L, batch age 120 days, safety marked unresolved/unsafe until treated by a valid process |

No guaranteed additional food, safe water, medicine, ammunition, firearm, fuel or repair materials exist beyond the carried manifest and these two stock entries. Ordinary household furniture/containers may exist as scenery, but they do not imply hidden loot or additional inventory stock.

This produces a deliberately short opening buffer: one carried ration plus one home ration, and one carried safe-water unit plus one untreated liter. The untreated water is a future opportunity, not a free safe drink. The opening must remain completable without assuming the player can boil it immediately.

### 2.7 Alternate-scenario opening-home stock manifests — Proposed

- **SCN-02 — Cold Shelter:** create exactly three guaranteed searchable stock containers: `container.inst.<world_id>.scn02_home_pantry` contains one sealed `item.food.basic.ration` batch aged 7 days; `container.inst.<world_id>.scn02_home_water_storage` contains `item.water.untreated` ×1 L aged 7 days; `container.inst.<world_id>.scn02_home_clothing_storage` contains one `item.gear.weather.layer` at condition 100. The warm layer is accessible before the player must enter exposed outdoor space. No firearm, ammunition, special infection medicine or extra safe-water unit is guaranteed.
- **SCN-03 — Above the Market:** the apartment has no guaranteed additional food or water beyond the shared carried manifest. The shop may instantiate 4–6 searchable containers using stable keys `container.inst.<world_id>.scn03_shop_stock_01` through `_06`; use only the first 4–6 keys selected by the authored layout. The aggregate deterministic stock budget across all shop containers is 0–2 units of packaged/preserved food, 0–2 L of safe or untreated water (each stack's safety state explicit), and 0–3 common material/utility units. No firearm, ammunition, special infection medicine or fuel is included. A seed may produce an entirely depleted shop; no item is guaranteed. This is a finite search opportunity, not a restocking merchant.

All scenario manifests use exact container instance IDs, item IDs, batch age/freshness, safety state and custody owner. Contents are generated once from the scenario/world seed and persisted; no container refills or duplicates stock on reload.



**Scenario consistency rules**
- SCN-01's one additional basic ration and one untreated liter are fixed start-stock entries. Their item IDs, shelf-life and safety state are defined in section 2.6; no other home stock is guaranteed.
- SCN-02's warm layer is a guaranteed accessible item, not a permanent temperature immunity. It must use the ordinary clothing/exposure system and can be lost, damaged or replaced through normal rules.
- SCN-03's commercial advantage is relative opportunity, not infinite or guaranteed stock. Loot remains finite and provenance-tracked.
- A local threat cue may be visual, audible or environmental; the opening must not require a combat kill. The player can avoid, distract, block or retreat.
- Scenario seed validation must reject any start that places the player in unavoidable immediate damage, creates inaccessible mandatory resources, or grants duplicate starting inventory after save/load.
- Physical placement of the authored start-stock entries, remaining non-starting container loot manifests and loot-table weights are content-authoring tasks; the scenario stock itself is not randomized or replenished.



## 3. History, infection and truth management

### 3.1 Collapse history

Use a short, readable timeline rather than a dense geopolitical history:
- **Before the collapse:** ordinary civic life; no secret global conspiracy is required.
- **Initial crisis:** infection and public disorder spread; official information becomes inconsistent.
- **Service breakdown:** transport, utilities, healthcare and supply chains fail unevenly.
- **Local fragmentation:** households, small groups and service workers organize around immediate survival.
- **Game opening:** several months later, the player begins alone in a residential home.

The exact origin of the infection, first patient, responsible organization, and definitive cause of societal collapse remain **unknown to the player and to the design unless a future approved story requires otherwise**. Do not invent a laboratory conspiracy or supernatural explanation to force a plot twist. Rumors may contradict one another; the Truth Ledger must distinguish fact, belief, claim, rumor and unknown.

### 3.2 Infection rules

Preserve the approved GDD and specialist survival baseline:
- Bite is the only infection route.
- General illness is separate.
- No fever/weakness pre-stage is added.
- The active infection window is 24 hours, followed by a 48-hour critical window and the need for the special treatment.
- The special treatment is rare but every valid world seed must provide a genuine, discoverable opportunity; it must not be guaranteed in the player's starting room or placed behind one mandatory quest.
- Ordinary wound care does not cure infection.
- Infection timers and state transitions must be deterministic and clearly communicated.

The exact probability and placement algorithm for the special treatment is a balance/seed-validation task, not a reason to create a second infection mechanic.

## 4. Narrative baseline

### 4.1 Central theme

**Recommended thematic question:** When the old world cannot be restored, what is worth carrying forward?

The player is not required to save the town, unite every group, discover the origin of the outbreak, or become a political leader. The main narrative should connect local human needs to wider consequences while preserving the player's freedom to ignore, delay, negotiate, or solve problems differently.

### 4.2 Five narrative movements

Use the five-movement structure already developed in `MAIN_NARRATIVE_OUTLINE.md`:
1. **The First Safe Place:** immediate survival, shelter and the first meaningful risk choice.
2. **Signs of Other Lives:** discover survivors, local needs, conflicting accounts and the cost of initial cooperation.
3. **The Cost of Connection:** routes, services and resources create consequences that cross community boundaries.
4. **What We Choose to Preserve:** earlier actions shape which people, places, services, knowledge and relationships can still be protected.
5. **The Future After the Turning Point:** provide a meaningful conclusion based on actual world state, then permit continued play where character/succession rules allow it.

These are overlapping narrative movements, not mandatory linear chapters or locked progression gates. Major beats are triggered by world state and must allow refusal, delay, partial success or failure without soft-locking the save.

### 4.3 Ending families

Use the four primary outcome families defined by the narrative outline; do not create a second naming scheme:
- **END-A — A Connected Future:** several communities/services maintain a workable but imperfect network.
- **END-B — Strongholds and Boundaries:** the player prioritizes a smaller number of defensible, locally resilient places.
- **END-C — An Independent Path:** the player sustains a mobile or self-reliant life without deep institutional commitment.
- **END-D — A Fractured Inheritance:** meaningful people, places or knowledge survive, but wider connections remain divided or damaged.

Household protection, personal relationships and preserved knowledge are evaluated as contributing facts or epilogue variants, not as a fifth primary ending family. END-E remains the succession/legacy overlay when the player character dies or leaves the central role; END-F remains the non-mandatory open-continuation state. Each outcome is evaluated from transparent world-state facts: community/service viability, relationship and obligation state, route reliability, surviving people, preserved resources/knowledge and successor readiness. No single faction allegiance or morality value determines the outcome.

### 4.4 Story content scale

Use the existing quest catalogs as a content pool, not a quota. A practical full-game target is a compact authored main thread, a limited set of character/community stories, and repeatable dynamic events. Reuse locations and characters where it strengthens continuity. Do not require all proposed quests to ship.

## 5. Human communities and characters

### 5.1 Community roster

Retain the six existing faction concepts as **candidate roles**, but avoid requiring six large, fully simulated organizations to be active in every scenario:
- Common Ground — neighborhood mutual aid and shared shelter.
- Relay Network — couriers, route knowledge and communication.
- Lifeline — medical care and patient triage.
- The Works — repair, utilities and practical production.
- Watchline — local security and patrols.
- Greenbelt — food growing and rural supply.

The default scenario uses three substantial communities (Common Ground, Lifeline and The Works) plus Relay Network as a loose courier network. Watchline and Greenbelt remain optional/alternate-scenario concepts; they may appear only as limited contacts if needed. Their names, leaders, territories and histories remain Proposed until deliberately canonized. Groups must have practical limitations and internal disagreement; none should be uniformly good or evil.

### 5.2 Character roster

Build the cast around reusable narrative functions rather than a huge named cast:
- **Mara Voss:** former emergency nurse managing a small clinic and difficult triage choices.
- **Elias Ward:** former municipal maintenance worker responsible for practical repairs and limited infrastructure.
- **Nia Cole:** independent courier/scout whose route knowledge is useful but incomplete.
- **Tomas Bell:** neighborhood organizer facing legitimacy and rationing pressure.
- **June Mercer:** young survivor learning practical skills; not a guaranteed successor.

These five are proposed default-scenario characters, not guaranteed survivors or mandatory quest givers. Their full profiles, relationships and alternative outcomes are in `CHARACTER_BIBLE.md`; scenario variants may omit or replace them without changing the player's ordinary-survivor identity.

### 5.3 Relationship model

Avoid a single friendship score. Track only a few understandable dimensions where they change behavior: trust, respect/competence, obligation, conflict, and familiarity. Conversation knowledge must be source-based: characters cannot know events they did not witness, hear about, or reasonably infer. Do not simulate every social nuance numerically.

## 6. Core gameplay systems

### 6.1 Survival and health

Keep the existing approved anchor values in GDD:
- Hunger decreases by 1 point per in-game hour.
- Thirst decreases by 2 points per in-game hour.
- Cold danger begins below 5°C.
- Heatstroke danger begins above 30°C.
- Exposure is contextual, not a permanent HUD meter.
- Infection remains bite-only with the 24-hour active and 48-hour critical windows.

Fatigue, illness, injury severity, food/water restoration, healing rates and action penalties must use the existing GDD/system document values as their baseline. Where the source documents do not provide a fixed approved value, use a small number of prototype parameters and tune them through repeatable survival scenarios. Never silently change an approved anchor to make a prototype easier.

Survival should create planning choices, not constant micro-management. Do not add hydration subtypes, complex nutrient tracking, body-part temperature simulation, or numerous minor diseases unless a demonstrated gameplay need justifies them.

### 6.2 Zombies

Keep one primary classic infected archetype. Differences should mostly come from condition, damage, clothing, age of infection, environment and encounter context—not a large roster of fantasy variants.

Core behavior:
- Detect through sight and sound using understandable line-of-sight, occlusion and sound propagation.
- Investigate the last known stimulus, search a bounded area, then lose confidence and return to ambient behavior.
- Do not use tactical flanking, weapon use, door-handle operation, supernatural tracking or arbitrary teleportation.
- Day/night may change activity and encounter pressure, but daytime must remain dangerous.
- Crowds form through causal attraction to noise and visible activity; crowd size and persistence must be budgeted for performance.
- Damage changes capability and appearance consistently; death and corpse persistence must be bounded by performance and save rules.

Exact sight ranges, hearing radii, search durations, attack timings and crowd caps are prototype parameters. Define them centrally and tune against representative outdoor, indoor and stealth encounters.

### 6.3 Combat

Combat must be consequential, readable and avoidable. The core loop is observe → choose approach → commit to an action → resolve hit/defense → manage consequence → disengage or continue.

Use the seven-role proposed first-release roster: improvised club, crowbar, hatchet, kitchen knife, compact handgun, pump shotgun and semi-automatic carbine. Ammunition uses only three broad compatibility families (handgun, shotgun, carbine). Do not add caliber variants, attachments or cosmetic-stat duplicates to the initial roster. Defensive clothing/equipment remains a small utility category.

Every weapon must have a clear role and trade-off across reach, speed, action-recovery commitment, Fatigue interaction, noise, reliability, durability and availability. Avoid dozens of near-identical weapons. Firearms are powerful but scarce and attract threats. Melee is quieter but exposes the player to contact and injury. Do not turn combat into a loot-driven power curve.

Damage formulas and weapon statistics remain tunable. The production baseline should use one transparent damage pipeline and avoid stacking unexplained multipliers.

### 6.4 Inventory, items and resources

Keep weight/capacity inventory. Show carried weight, practical capacity, and a clear overloaded state; avoid grid placement and inventory Tetris. Items have one authoritative definition and instances carry quantity/condition/ownership as applicable.

**Proposed carry-capacity baseline:** base capacity 15 kg; the standard 1 kg carry pack adds 10 kg, giving 25 kg normal capacity. All physical carried items count, including equipped weapons/tools, worn clothing and the pack itself; inventory contents do not gain free weight reduction from being equipped. Storage and vehicle cargo use their own capacities and custody rules. Above 25 kg, the player is Overloaded: movement is 15% slower, recovery duration after sustained exertion actions is 25% longer, and sprint is unavailable. The player may continue carrying an existing overload up to 30 kg, but cannot collect an item that would exceed 30 kg; dropping/transferring items restores normal movement. If the pack reaches condition 0, its +10 kg bonus is lost but no item is deleted or silently dropped. These values are Proposed and require a representative scavenging/combat playtest; no grid, slot, hidden volume or arbitrary per-item penalty is introduced.

Use a small, legible taxonomy:
- Food and drink.
- Medical supplies.
- Materials and components.
- Tools and repair items.
- Melee weapons, firearms and ammunition.
- Clothing/protection.
- Utility items and batteries.
- Documents/information objects.
- Seeds/produce and a small number of production goods.

Every item must have a gameplay purpose, a reasonable weight, a source category and a valid use or trade/production role. Remove duplicate items whose only difference is cosmetic unless that difference matters to the player.

### 6.5 Crafting, repair and construction

Keep crafting moderate and begin with eight practical procedures: boil a small batch of water, prepare a simple meal, barricade a window, reinforce a door, build a storage crate, patch clothing, repair a hand tool and install a small rain collector. Use four facility types only: hand work, a general workbench, a food-preparation point and a medical treatment area owned by the health system. Safehouse upgrades focus on storage, shelter, defense and essential production; community work orders handle larger repairs.

No technology tree, hundreds of recipes, player-crafted firearms/ammunition, specialist infection medicine, factory automation or detailed construction physics. Construction is modular and authored; damage/destruction is partial and purposeful.

### 6.6 Economy and trade

Use direct barter and negotiated exchange as the default. Do not introduce a universal currency unless a later, demonstrated need makes it essential. Prices/values are reference estimates, not fixed world truth. Trade depends on scarcity, trust, risk, distance, delivery, urgency and obligations. Goods in transit cannot also exist in either party's available stock.

No infinite vendor restocking. Resource sources must be finite, renewable, or explicitly replenished through a credible process.

### 6.7 Agriculture and food production

Treat farming as a medium/long-term community option, not a mandatory second job for the player. The proposed default crop roster is potato, cabbage, carrot and dry bean; wheat is optional South Edge community content. Use a simple planting → care → growth → harvest cycle. Chickens and goats are optional later/community content, not mandatory player systems.

Do not simulate soil chemistry, dozens of crop varieties, genetics, complex veterinary medicine or large livestock economies in the first full-game content plan.

### 6.8 Vehicles

Vehicles are useful but not mandatory. Start with a compact role-based set: compact passenger car, light utility van and one rare heavy service vehicle. All use one shared fuel class measured in liters; fuel grades are not simulated. Driving should be accessible and weighty rather than a full simulator. Fuel, condition, noise, cargo and access matter; detailed engine part simulation, extensive tuning, racing, and vehicle combat do not.

### 6.9 Skills and progression

Use six broad player-facing competencies: Fieldcraft, Medical Care, Melee, Firearms, Repair & Fabrication, and Food Production. The neutral default player begins at Basic proficiency (internal value 25/100) in all six; no class or starting specialization is implied. Use five descriptive bands mapped to proposed internal ranges: Unfamiliar 0–19, Basic 20–39, Practiced 40–59, Competent 60–79, Specialized 80–100. Progress through meaningful practice, instruction and knowledge—not a character-level/XP ladder or class system. Keep detailed NPC competencies internal. Social outcomes remain based on evidence, relationships, choices and behavior rather than a Charisma stat.

### 6.10 Community, autonomy and legacy

A community needs food, water, shelter, health support, security and capable people. Use a small number of clear needs and work priorities. The player assigns broad priorities and selects key tasks; NPCs handle routine work within their skills, resources, health and time. Avoid micromanaging every survivor's minute-by-minute schedule.

Permanent death remains meaningful. Succession should require a living, eligible person with a credible connection to the community and sufficient capability. The successor does not inherit the deceased character's personal skills automatically. Shared knowledge, tools, records, relationships and institutions may persist. If no eligible successor exists, the save should reach a clear end state rather than inventing a replacement.

Generational time advances through the approved world clock. Birth, growth and aging should be represented at a coarse, readable level; avoid turning the game into a family-tree simulator.

## 7. World events and simulation

Use three fidelity levels:
- **Active:** full local actors, navigation, perception and interactions near the player.
- **Nearby:** simplified updates for relevant adjacent locations and groups.
- **Distant:** compact aggregate records and event outcomes; no hidden full simulation.

Only simulate what can affect player decisions, persistent world state or future narrative. Every abstract event must have a cause, time, location/region, participants, outcome and persistence rule. Do not create a second population or resource ledger in distant simulation.

Dynamic events should be limited and contextual: route obstruction, local distress, supply shortage, medical need, patrol report, equipment failure, weather opportunity, or zombie pressure. Use cooldowns, concurrency caps and relevance checks to avoid event spam.

## 8. Presentation and accessibility

### 8.1 HUD and menus

Keep the gameplay HUD minimal: health and immediate survival feedback, interaction prompt, weapon/action feedback, and important infection/medical warnings. Do not permanently display every system value.

Primary screens:
- Inventory and nearby container.
- Map and discovered notes.
- Journal/objectives.
- Character/health.
- Safehouse and community management.
- Trade and crafting when relevant.
- Settings/accessibility.

Use the same action language across mouse/keyboard and controller. Rebinding, text scaling, subtitle controls, audio mix controls, color/readability options and reduced camera motion should be included where feasible.

### 8.2 Localization

Use data-driven text from the start. English and Persian are the recommended initial language pair, with proper RTL layout, shaping, punctuation, mixed-direction text and font fallback tested early. Other languages can follow. Never hard-code player-facing strings into gameplay scripts.

### 8.3 Art and animation

Retain Stylized Realistic 3D. Prioritize readable silhouettes, strong material distinction, restrained color, weathered but not visually noisy environments, and clear interaction states. Use authored hero assets for landmarks and reusable modular kits for ordinary buildings. Animation must communicate state and commitment clearly; it need not simulate every minor physical action.

### 8.4 Audio

Use environmental sound and infected vocalizations as primary information channels. Music is cinematic but sparse enough to preserve silence and spatial awareness. Gameplay hearing is determined by simulation events, not by audio mix volume or asset playback. Every audio asset must have clear commercial-use rights.

## 9. Performance and production constraints

- Windows PC and fully offline remain the release baseline.
- Godot 4.8 Stable, Compatibility Renderer and GDScript remain the approved technology baseline under D-013.
- The user's low-end laptop is a mandatory representative target for profiling, not a promise that every final scene will meet the target without measurement.
- 40 FPS is the minimum target and 50 FPS preferred on the target machine. The primary Proposed validation profile is 1280×720 Low on Godot 4.8 Compatibility, with the reproducible frame-time gates defined in QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md; 1080p is not required.
- Prioritize bounded AI counts, pooled effects, limited dynamic lights, simplified distant simulation, reusable assets and predictable save operations.
- Do not build an enormous world and then attempt to optimize it later. The compact town is a core performance and quality decision.

## 10. Design data and balancing policy

Classify every value as one of:
1. **Approved anchor:** explicitly present in GDD/DECISIONS.
2. **Recommended starting parameter:** selected here to make a prototype coherent; must be measured and may be tuned without changing product identity.
3. **Content variable:** varies by scenario, item, character, region or world seed.
4. **Unknown:** deliberately not established.

All numeric systems must have one authoritative owner, one unit, one time basis and one persistence owner. Do not duplicate values across documents without a reference. A value is not validated because it appears in a document. Balance approval requires repeatable test cases and recorded outcomes.

## 11. Production content priorities

For full-game production, prioritize:
1. One complete opening neighborhood and its immediate surrounding routes.
2. A small, high-quality set of interiors: home, shop, clinic, workshop, community building, warehouse and utility site.
3. A compact, useful item/weapon/medical roster.
4. One readable infected archetype with robust perception and encounter behavior.
5. A small number of survivors and communities with meaningful needs.
6. A coherent main narrative spine and optional local stories.
7. Save/load, persistence, succession and world-state continuity.
8. Only then expand the town, roster and long-term production systems.

The existing specialist catalogs are source pools. Their entries are not a mandatory shipping quota.

## 12. Recommended full-game content envelope

The following is a scope-control recommendation for the first complete commercial release, not a mandatory asset quota. It deliberately keeps the game smaller than an open-world city sandbox.

| Content area | Recommended envelope |
|---|---|
| World | One continuous fictional town; five broad areas; one main river; one compact route network |
| Major landmarks | 6–8 useful landmarks, each serving at least two gameplay purposes |
| Building families | Ten selected default archetypes: small home, low-rise apartment, corner shop, grocery, pharmacy, local clinic, workshop/garage, small warehouse, limited security station, farm residence/barn |
| Named central survivors | Around five central characters; additional survivors are mostly systemic or role-based |
| Active communities | Three substantial communities (Common Ground, Lifeline, The Works) plus Relay Network as a loose courier network; Watchline and Greenbelt reserved for optional contacts or alternate scenarios |
| Human population | Proposed default scenario envelope: roughly 25–40 persistent survivors across communities and independent contacts; only a small nearby subset receives full active simulation, with distant populations aggregated |
| Zombie roster | One primary infected archetype; variation comes from condition, damage and context |
| Weapons | A compact role-based roster; avoid near-duplicate variants and loot-tier inflation |
| Vehicles | Three primary utility roles: compact passenger car, light utility van, rare heavy service vehicle; one shared fuel class |
| Main story | 12 selected IDs from the existing 16 main-quest concepts for the default scenario; the remaining four stay optional/alternate or are folded into other beats |
| Side stories | 8 selected candidates from the existing 16 side-quest concepts; the remaining eight stay optional/alternate content |
| Dynamic events | 8 selected event families with strict concurrency/cooldown limits |
| Farming | Four default crops (potato, cabbage, carrot, dry bean); wheat is an optional South Edge crop. Chickens/goats are optional community content, not mandatory player systems |
| Endings | Four primary outcome families (END-A to END-D); END-E is a succession/legacy overlay and END-F is an open-continuation state, not a fifth/sixth mandatory campaign ending |

### 12.1 Default-scenario content shortlist

To prevent the default scenario from becoming a checklist of every proposed content card, use this compact first-release selection:

**Main story — 12 quest IDs**
- MQ-01 — A Roof for Tonight
- MQ-03 — A Sign Someone Was Here
- MQ-04 — Terms Before Trust
- MQ-05 — The Unanswered Signal
- MQ-06 — The Price of a Passage
- MQ-07 — Care Has a Limit
- MQ-08 — What the Workshop Can Actually Do
- MQ-09 — Food Beyond the Next Meal
- MQ-11 — The Account That Does Not Agree
- MQ-12 — Who Carries the Decision?
- MQ-14 — The Turning Point Is Local
- MQ-15 — What the Next Person Inherits

MQ-02's routine tutorial beats are folded into MQ-01; MQ-10 and MQ-13 remain optional/alternate content; MQ-16 is the non-mandatory continuation path, not a required campaign mission. Quest cards retain their existing branching and failure handling.

**Activation rule for the shortlist:** “Selected” means authored and eligible for the default scenario, not a mandatory linear checklist. MQ-01 is the only required opening card. The other main-quest cards are offered through discovered information, local conditions, player commitments or world-state opportunities; the player may refuse, miss or abandon them without a global campaign soft-lock. MQ-14 is offered only when enough relevant local conditions exist. MQ-15 is conditional on death, handover or a genuine continuity transition. The quest catalog's hard/soft prerequisite and absent-actor rules remain authoritative.

**Side stories — 8 initial candidates**
- SQ-001 — A Place to Sleep
- SQ-002 — The Missing Load
- SQ-003 — A Clear Passage
- SQ-004 — The Quiet Generator
- SQ-005 — A Patient's Choice
- SQ-007 — Terms of Exchange
- SQ-011 — The Workbench Ledger
- SQ-013 — The Last Safe Crossing

The other side-quest cards remain optional content for alternate scenarios or later production selection. The eight candidates are an eligible content pool, not eight guaranteed simultaneous questlines; scenario state, location availability, character survival and pacing determine which can appear.

**Dynamic events — 8 initial event families**
- DE-001 — Local Shelter Distress
- DE-002 — Route Disruption
- DE-004 — Local Zombie Pressure
- DE-005 — Weather Window
- DE-006 — Resource Shortfall
- DE-008 — Medical Capacity Pressure
- DE-011 — Internal Disagreement
- DE-016 — Consequence Comes Due

The remaining event families are available as optional content patterns, not simultaneous mandatory systems. The eight selected families are trigger-eligible patterns, not guaranteed events; they must arise from valid local causes and event concurrency/cooldowns must prevent the town from feeling like a constant alert feed.

### 12.2 Content selection rules

- Reuse locations and characters where it creates continuity; do not add a new location for every quest.
- Every named character must have a gameplay or narrative function, a credible information source, and valid absent/dead/unknown handling.
- Every building interior must justify its production cost through resources, story, shelter, trade, route choice or community use.
- Every item must have a distinct use, source, trade or production role. Cosmetic variants do not need separate item definitions unless they affect play.
- Dynamic events must emerge from local state and causal triggers; they must not be random distractions unrelated to the player's world.
- If the content envelope causes performance, QA or production pressure, reduce content quantity before reducing system clarity or persistence integrity.

### 12.3 Recommended experience defaults

| Area | Recommended default |
|---|---|
| Time control | Pause, normal 12x world time, optional 24x fast-forward in safe/low-pressure conditions, and 60x sleep/rest. Combat and immediate danger disable accelerated modes; sleep is interrupted by a credible threat. The 24x tier is Proposed. |
| Difficulty presets | Three presets: Standard (intended balance), Scarce (reduced resource availability), and Severe (higher local threat pressure and less recovery margin). Do not change bite-only infection, the 24h Active / 48h Critical windows, or create zombie variants as difficulty modifiers. |
| Input | Keyboard/mouse and common game controllers supported from the first PC release; input prompts change with the active device. |
| Initial languages | English and Persian are the recommended first localization targets; Persian requires full RTL layout, correct font shaping, punctuation and mixed-script QA. Other languages can follow without code changes. |
| Accessibility | Remappable controls, text/UI scaling, subtitle controls, independent audio levels, non-color-only critical cues, reduced camera motion and adjustable visual/audio intensity. |
| Visual identity | Stylized Realistic 3D, grounded human proportions and materials, restrained environmental palette, readable silhouettes and cinematic lighting. No pixel-art or low-poly visual direction. |
| Audio identity | Original restrained cinematic-ambient score with a small set of adaptive states and silence as an intentional layer; dialogue is text-first with limited contextual barks/nonverbal vocals, not full-campaign voice acting. Use Godot's built-in audio system unless a measured need justifies more. No unlicensed music or sound assets. |

These defaults close production-direction gaps without claiming that the time tier, difficulty balance, translations, visual assets or audio mix have been playtested or approved as final Canon.

## 13. Completion and validation gates

A design topic is complete when:
- Its purpose, scope and non-goals are explicit.
- It has one authoritative document and clear ownership.
- Inputs, outputs, state transitions and failure behavior are defined.
- Dependencies and cross-system effects are documented.
- Player feedback and UI behavior are defined.
- Persistent state and restore behavior are specified where applicable.
- Acceptance criteria and edge cases are testable.
- It does not contradict GDD, DECISIONS or MVP.

A balance topic is **not validated** until a prototype has been tested. A performance target is **not met** until benchmark evidence exists. A release plan is **not approval to release**.

**GDD 100% design-completion rule:** the package may be called design-complete only when every in-scope system has an authoritative owner, stable identities, inputs/outputs, state transitions, default rules and exceptions, player feedback, persistence boundaries, cross-system dependencies and testable acceptance criteria; all remaining open items must be explicitly classified as content-production or evidence gates. Proposed defaults may close a design gap without becoming Approved Canon. Final dialogue lines, localized text assets, exact authored placements and art/audio files are production outputs, not missing system rules, provided their data contracts and ownership are complete.

## 14. Explicitly deferred or excluded

Do not add to current production without a separate scope decision:
- Multiplayer, co-op, online services, cloud saves or accounts.
- Multiple cities, huge open-world expansion or province-scale simulation.
- Large faction wars, military campaigns or a mandatory world-saving plot.
- Fantasy/supernatural infected variants or boss zombies.
- Complex vehicle simulation or vehicle combat.
- Deep factory automation, complex chemistry, extensive animal genetics or exhaustive farming.
- Full building-collapse physics.
- Hundreds of micro-survival values or mandatory daily micromanagement.
- A universal currency by default.
- Paid APIs or services required for offline gameplay.

## 15. Authority and status

This document consolidates the Project Director's recommended design choices to close delegated gaps. It does not silently rewrite the approved GDD or Decision Log. Product identity, scope and approved anchors remain controlled by those documents. Any recommendation here that changes an approved decision is invalid and must be ignored until formally approved. Proposed names, narrative details and content remain clearly identified as proposals until the appropriate Canon record is made.

**Completion standard:** the design package should be internally coherent and implementation-ready at the contract level. Prototype-dependent values, target-machine performance, usability findings, and final release commitments remain evidence gates—not unanswered design questions for the Product Owner.

**Handoff status:** the delegated design pass now also includes the stable ID register and a static cross-reference scan across all 45 repository Markdown files (22 ID families; zero unresolved literal references), single-writer persistence reconciliation, proposed food profiles, carry capacity, regional simulation cadence, zombie perception envelope, injury taxonomy alignment, named-character dossiers/availability, dialogue and control defaults, event payload contracts, and the 720p performance validation profile. The remaining items in `OPEN_QUESTIONS.md` are field-level persistence/restore validation, exact per-instance content population, final dialogue/localization/asset authoring, prototype/QA evidence, measured balance/performance and release/business gates. This status does not mean the game is implemented, balanced, benchmarked, or ready to ship.
