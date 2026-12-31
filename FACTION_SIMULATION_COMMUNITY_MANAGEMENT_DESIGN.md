# AFTER ZERO — Faction Simulation & Community Management Design

- Version: 0.1
- Status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Date: 2026-12-29
- Product reference: `GDD.md`
- Scope reference: `MVP.md`
- Decision reference: `DECISIONS.md`
- Faction identity reference: `FACTION_DOSSIERS.md`
- Character reference: `CHARACTER_BIBLE.md`
- World simulation reference: `WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md`
- Narrative and quest references: `MAIN_NARRATIVE_OUTLINE.md`, `MAIN_QUEST_CATALOG.md`, `DIALOGUE_CONVERSATION_BIBLE.md`
 
> This document proposes a systemic design for autonomous human groups and communities. It does not approve any proposed faction name, leader, history, territory, membership count, alliance, conflict, or starting-world placement. It does not resolve any historical unknown, the collapse's cause, or the origin of the infected. All new mechanics and examples below are design proposals unless explicitly marked CANON or APPROVED.

---

## 1. Purpose

Faction simulation makes human settlements feel like communities with needs, institutions, disagreements, capabilities, and limits—not static quest hubs or decorative map ownership. Communities should continue to make understandable decisions when the player is elsewhere, while remaining legible and affordable to simulate.

The system must support:
- autonomous community survival and adaptation;
- leadership, delegation, accountability, succession, and institutional continuity;
- resource stewardship, production, consumption, reserves, and scarcity;
- cooperation, trade, negotiation, competition, and conflict;
- territorial presence and access that can change over time;
- meaningful consequences from player actions, including absence and refusal;
- continuity across character death and generational succession;
- causal, explainable world changes without omniscient simulation.

It must not require the player to become a faction leader, unite all groups, resolve every dispute, or maintain every settlement personally.

## 2. Canon boundary and design invariants

### 2.1 Established foundations

The following are established product/world foundations:
1. Human communities and groups exist in some parts of the city; other areas remain unknown, abandoned, unstable, or threatened.
2. Influence and local control can change due to human activity, infected pressure, and player actions.
3. Cooperation, competition, trade, and changing regional conditions are valid parts of the world.
4. Survivors have needs, capabilities, relationships, and autonomous daily activity.
5. The player may lead, delegate leadership to a capable person, or follow another path.
6. The world can continue after the player character dies when valid succession conditions are met; community history should persist.
7. The experience prioritizes controlled realism, readable consequences, and performance over exhaustive simulation.

These foundations do not approve the specific mechanics proposed in this document.

### 2.2 Proposed design invariants

- **Needs before ideology:** a community's decisions emerge first from survival constraints, commitments, leadership priorities, and available capability.
- **No omniscient factions:** groups act on what they have observed, recorded, inferred, or been told—not on hidden world state.
- **No guaranteed stability:** a community can recover, stagnate, fragment, relocate, or fail; none is an automatic outcome.
- **No arbitrary hostility:** aggression requires a cause such as threat perception, broken obligations, resource pressure, leadership policy, or an active conflict.
- **No single relationship score:** relations are multidimensional and asymmetric.
- **No invisible teleportation:** people, goods, and influence change location only through recorded transitions or abstracted travel events.
- **No free resources:** production consumes inputs, time, labor, capacity, and risk.
- **No duplicate authority:** each resource stock, person, territory state, and event has one authoritative owner.
- **No forced player responsibility:** communities may make decisions without waiting for the player.
- **Continuity over reset:** death, leadership change, and generational succession do not erase institutional records or automatically transfer private memories.

## 3. Faction and community model

A faction is a social and operational network; a community is a group of people sharing a place, services, or recurring obligations. They may overlap but are not identical.

### 3.1 Core entities

| Entity | Meaning | Persistent identity |
|---|---|---|
| Faction | A group with shared interests, recognized membership, and coordinated policy | `faction_id` |
| Community | People connected through residence, care, work, or mutual dependence | `community_id` |
| Settlement | A physical place used for shelter, services, production, or defense | `settlement_id` |
| Leadership body | Person or council authorized to make defined decisions | `leadership_id` |
| Member | A survivor with affiliation(s), duties, relationships, and personal agency | `character_id` |
| Institution/service | A persistent function such as medical care, storage, watch, or water access | `service_id` |
| Agreement | A negotiated obligation between parties | `agreement_id` |
| Relationship | A directed, multidimensional view held by one party about another | `relationship_id` |
| Claim | A statement about ownership, access, history, or responsibility | `claim_id` |

One character may be a member of a community and maintain ties to more than one faction, subject to explicit role and conflict-of-duty rules. Membership must not imply total obedience or erase personal relationships.

**Persistent identity contract — PROPOSED:** The IDs in the entity table are logical owner-scoped identities, not approved global namespaces. Each faction, community, settlement, leadership body, institution/service, agreement, relationship, claim and membership/transition record must have one stable identity in its owning scope and resolve through `CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md`. Do not derive or regenerate IDs from names, current leaders, member/array order, role labels, coordinates or scene paths. A relationship reference identifies its endpoints and owner; a membership record/transition is distinct from the character identity and must not be mistaken for a second person. Profile/document revision, definition version, record-schema version, catalog/manifest revision and game build remain separate. Retired community/agreement/relationship identities retain historical references; they are not recycled when a group dissolves or a person departs. Dissolution closes active obligations through a recorded transition and does not erase historical identity or physical custody.

Membership, guest-hosting, supplier handoff and dissolution transitions use one stable transaction/event identity across participating owners. A retry returns the committed result; an unresolved required character, community, slot, supplier or stock reference blocks the pending transition before mutation. Optional narrative/presentation references may be skipped only under their declared deterministic fallback and cannot roll back a committed membership or stock transfer.

### 3.2 Identity and membership states

Proposed membership states:
- Resident
- Full Member
- Associate
- Guest
- Contractor
- Protected Person
- Restricted
- Departed
- Missing
- Deceased

States are not moral rankings. A guest may be trusted; a full member may oppose leadership. Missing is not equivalent to dead. Departed membership retains historical records and may retain personal ties.

Membership changes require a recorded cause: voluntary choice, invitation, expulsion, relocation, death, dissolution, or a negotiated transfer. The system must not silently move a character between factions.

### 3.3 Community scale and capability

A community's practical capability is not a simple function of headcount. Track at least:
- available labor by the six-domain proficiency bands of actual members, filtered by current knowledge, condition, availability and task eligibility; aggregate capability is derived, not a separately stored community skill score;
- health and injury burden;
- food and water security;
- shelter capacity and condition;
- medical and repair capacity;
- defensive readiness;
- information and communication reach;
- leadership legitimacy and administrative capacity;
- external access and obligations.

Population size alone must not guarantee military strength, productivity, or political influence.

### 3.3.1 Local population, membership and housing capacity — PROPOSED

At the opening of the base-city scenarios, the city has exactly three primary organized communities. The population/capacity table below is the initial scenario planning envelope for those three communities, not a global or lifetime population cap. Named recurring characters are a limited subset; other residents may be represented as aggregate/background population groups. Later arrivals, independent groups and the player-created community are valid later world states only when supported by recorded causes, available shelter/capacity, resources and population transitions; they do not create a fourth initial community.

| Community | Proposed active members | Initial planning value | Initial assigned capacity | Assigned sleeping capacity |
|---|---:|---:|---:|---|
| Common Ground | 8–12 | 10 | 12 | One shared shelter, up to 12 bed slots |
| Relay Network | 5–8 | 6 | 8 | 4 hub beds + up to 4 reserved slots in existing residential buildings |
| The Works | 5–8 | 6 | 8 | 6 worksite rest slots + up to 2 reserved slots in existing residential buildings |
| **Total** | **18–28** | **22** | **28** | **28 initial assigned slots** |

- The initial scenario may include 0–4 unaffiliated/transient survivors. This is an opening-content planning range, not a lifetime city-wide cap; later arrivals require a valid population event and must obey route, shelter, capacity and support constraints. They are individuals, not a fourth initial faction. Any hosted person occupies an existing guest/bed slot and is included in food/water demand while supported.
- One universal shelter-capacity model applies to all existing buildings. A bed slot is an abstract assigned sleeping place; do not simulate furniture, room dimensions or per-bed comfort scores.
- Every resident has at most one assigned sleeping place. A travelling member retains that assignment unless a valid transfer changes it; if another community supplies the traveller, the supply obligation transfers and is not counted twice.
- Relay Network's distributed rest slots are agreements/assignments in existing residential buildings, not new districts or new building archetypes. The Works uses existing workshop/residential space; no industrial dormitory building is added.
- Recruitment requires a valid invitation/acceptance, a vacant assigned bed slot, an available role or support capacity, and sufficient projected food/water reserve. Membership never grows automatically with elapsed time.
- A new member is deferred if adding their daily demand would reduce either food or safe-water coverage below the two-day protected reserve, unless a specifically authored rescue/emergency event overrides the rule with visible consequences.
- Population changes only through recorded arrival, recruitment, departure, relocation, death or a specific authored life event. No hidden population growth curve.
- The 18–28 member range is the initial three-community planning baseline, not a lifetime population cap or a military strength formula. Headcount alone never determines combat power, productivity, influence or story success.

### 3.4 وضعیت عملیاتی اجتماع — واژگان مشترک

برای استفاده یکسان در مدیریت اجتماع، رویدادها و ارزیابی پایان‌ها، وضعیت عملیاتی هر یک از سه اجتماع اصلی باید یکی از حالت‌های زیر باشد. این وضعیت، سلامت تک‌تک افراد یا وضعیت یک ساختمان را جایگزین نمی‌کند؛ خلاصه‌ای از توان سازمان‌یافته اجتماع است.

| وضعیت | تعریف | پیامد طراحی |
|---|---|---|
| Operational — عملیاتی | اجتماع ساختار هماهنگی و حضور جمعی خود را حفظ کرده و می‌تواند عملیات اصلی/حداقل یک خدمت هسته‌ای را با منابع داخلی یا مبادله معتبر ادامه دهد. | می‌تواند تعهد بپذیرد، وظیفه واگذار کند و در پیوندهای بین‌اجتماعی مشارکت کند. |
| Strained — تحت فشار | اجتماع هنوز سازمان‌یافته است، اما یک یا چند قابلیت حیاتی آن محدود، ناپایدار یا وابسته به کمک بیرونی شده است. | هنوز یک اجتماع فعال محسوب می‌شود؛ بحران، هشدار و مسیر بازیابی باید قابل‌مشاهده باشد. |
| Dispersed — پراکنده | هماهنگی و مرکز مشترک از دست رفته است؛ اعضا ممکن است زنده باشند اما در گروه‌های کوچک، مستقل یا در مسیر پیوستن به دیگران پراکنده‌اند. | اجتماع دیگر به‌عنوان یک نهاد عملیاتی واحد تعهد تازه نمی‌پذیرد؛ افراد و تاریخچه آن حذف نمی‌شوند. |
| Dissolved — منحل‌شده | ساختار مشترک، رهبری/فرایند تصمیم‌گیری و عملیات پایدار دیگر وجود ندارد و مسیر معتبری برای ادامه آن نهاد باقی نمانده است. | این وضعیت به معنی مرگ همه اعضا نیست؛ افراد ممکن است پراکنده، جذب‌شده، مفقود یا مرده باشند و هر وضعیت جداگانه ثبت می‌شود. |

**قواعد انتقال:**
- انتقال از Operational به Strained باید از کمبود، خرابی، تهدید، اختلاف یا افت ظرفیت قابل‌ردیابی ناشی شود.
- Strained می‌تواند با اقدام مؤثر به Operational بازگردد؛ یا در صورت تداوم بحران به Dispersed/Dissolved برسد.
- Dispersed می‌تواند در شرایط معتبر دوباره سازمان‌دهی شود؛ این کار نیازمند افراد، محل/خدمت و توافق واقعی است و بازگشت خودکار نیست.
- Dissolved وضعیت پایان‌یافته یک نهاد است؛ تشکیل یک اجتماع جدید با شناسه/تاریخچه جدید انجام می‌شود و هویت اجتماع قبلی را جعل نمی‌کند.
- نبود حضور یا اطلاعات برای بازیکن، وضعیت عملیاتی جهان را خودکار تغییر نمی‌دهد. از وضعیت بازیکن‌نامعلوم به‌عنوان جایگزین این چهار حالت استفاده نکنید.

برای ارزیابی پایان‌ها، **functional community** به اجتماع Operational یا Strained گفته می‌شود که دست‌کم یک عملیات یا خدمت هسته‌ای آن هنوز واقعاً قابل‌ارائه باشد. صرف زنده‌بودن چند عضو یا وجود یک نام در اسناد برای functional شمردن اجتماع کافی نیست.

### 3.5 وضعیت قابلیت‌های محلی و پیوندهای بین‌اجتماعی

برای پایان‌ها و رویدادهای جهانی از یک واژگان کوچک مشترک استفاده شود؛ جزئیات مقدار و ظرفیت در سند مالک همان سیستم باقی می‌ماند.

**قابلیت محلی (food, water, care, repair, safe access):**
- **Available — در دسترس:** نیاز جاری در محدوده محلی از طریق ظرفیت واقعی یا تأمین معتبر قابل پاسخ است.
- **Constrained — محدود:** قابلیت وجود دارد، اما با ظرفیت کمتر، تأخیر، اولویت‌بندی یا وابستگی بیرونی همراه است.
- **Unavailable — ناموجود:** در وضعیت فعلی منبع/ظرفیت معتبر برای ارائه خدمت وجود ندارد.

این برچسب‌ها فرمول مصرف یا ظرفیت جدید تعریف نمی‌کنند. مقدار موجودی، نرخ مصرف، نیروی کار و بازده در سند اقتصاد/تولید/خدمات مالک خود باقی می‌مانند.

**پیوند یا توافق بین دو اجتماع:**
- **Active — فعال:** مسیر/خدمت قابل استفاده است و طرفین دست‌کم یک تعهد واقعی را اجرا کرده‌اند؛ صرف امضای توافق کافی نیست.
- **At Risk — در معرض اختلال:** پیوند برقرار است اما خطر، بدهی، کمبود یا تعهد انجام‌نشده می‌تواند آن را مختل کند.
- **Suspended — معلق:** فعلاً قابل استفاده نیست، اما طرفین آن را رسماً خاتمه نداده‌اند و امکان بازگشت وجود دارد.
- **Broken — گسسته:** توافق خاتمه یافته یا مسیر/خدمت به‌گونه‌ای از بین رفته که پیوند قبلی دیگر قابل اتکا نیست.

پیوند Active باید دوطرفه و دارای شواهد استفاده/اجرای تعهد باشد. یک معامله منفرد یا مسیر صرفاً شناخته‌شده به‌تنهایی پیوند پایدار محسوب نمی‌شود.

**وضعیت سکونتگاه/پناهگاه برای سنجش تداوم مکانی:**

| وضعیت | تعریف |
|---|---|
| Occupied & Maintained — اشغال‌شده و نگهداری‌شده | ساکنان واقعاً در محل حضور دارند، کارکرد پناه و دسترسی اصلی قابل استفاده است و حداقل نگهداری/عملیات ضروری ادامه دارد. |
| Occupied & Degraded — اشغال‌شده و فرسوده | ساکنان حضور دارند، اما پناه، دسترسی یا یک خدمت ضروری محدود/آسیب‌دیده است؛ محل هنوز قابل استفاده است. |
| Vacant / Abandoned — خالی/رهاشده | حضور و عملیات سازمان‌یافته در محل متوقف شده است؛ این وضعیت به معنی مرگ ساکنان سابق نیست. |
| Unusable / Destroyed — غیرقابل‌استفاده/ویران | کارکرد پناه یا دسترسی امن به محل از بین رفته و تا تعمیر/تغییر معتبر قابل استفاده نیست. |

این برچسب‌ها وضعیت محل‌اند، نه وضعیت اجتماع یا تک‌تک شخصیت‌ها. یک اجتماع می‌تواند در یک سکونتگاه خالی/رهاشده، در جای دیگری همچنان Operational یا Strained باشد. ارزیابی END-B باید از وضعیت واقعی محل استفاده کند، نه از ادعای مالکیت یا نام پایگاه.


## 4. Leadership, governance, and decision authority

### 4.1 Leadership models

Proposed governance patterns include:
- **Single coordinator:** fast decisions, high dependency on one person's judgment and availability.
- **Council:** shared authority, slower consensus, resilience to individual absence.
- **Role-based administration:** defined authority for logistics, care, security, or production.
- **Informal leadership:** influence based on trust, competence, relationships, and demonstrated action.
- **Emergency command:** temporary expanded authority under a recorded emergency condition, with review or expiry.

These are patterns, not fixed faction identities. A group may combine them or change over time.

### 4.2 Authority is scoped

Leadership authority should be represented as permissions over domains rather than a universal leader flag:
- resource allocation and reserve release;
- work assignment and service scheduling;
- access rules and guest protection;
- trade and agreement negotiation;
- patrol and defensive posture;
- relocation or evacuation;
- membership and dispute decisions;
- emergency measures.

A leader may delegate a domain without transferring overall leadership. Delegations have scope, issuer, recipient, start condition, expiry/review condition, and revocation cause.

### 4.3 Decision pipeline

A faction decision follows a traceable sequence:

1. **Observe:** collect reports from members, scouts, services, trade partners, and direct events.
2. **Validate:** assess reliability, recency, source bias, and contradictions.
3. **Diagnose:** identify unmet needs, risks, opportunities, obligations, and policy conflicts.
4. **Generate options:** include inaction, negotiation, adaptation, and costly intervention.
5. **Check capability:** verify people, resources, time, access, and risk.
6. **Authorize:** apply the current governance model and emergency rules.
7. **Commit:** create a decision record and reserve required resources.
8. **Execute:** schedule tasks, travel, production, or communication.
9. **Review:** compare expected and observed outcomes; revise policy where appropriate.

A decision may fail during execution. Failure must be represented as a causal outcome, not silently converted into success.

### 4.4 Leadership quality and legitimacy

Avoid a single leadership stat. Proposed dimensions:
- competence by domain;
- trust among relevant constituencies;
- consistency between commitments and actions;
- ability to obtain cooperation;
- procedural fairness as perceived by members;
- capacity to communicate and resolve disputes;
- health, availability, and stress load.

Legitimacy is a social condition, not a magical buff. Low legitimacy can increase delays, refusal, defections, or challenges, but should not force an immediate coup. Members may continue cooperating because alternatives are worse.

### 4.5 Disputes and dissent

Disagreement is normal. Model it through specific issues:
- resource allocation;
- risk tolerance;
- leadership succession;
- membership and protection;
- external relations;
- work burden;
- territory and access;
- ethical or personal conflict.

Responses may include discussion, mediation, revised policy, compensation, role change, formal vote, separation, or coercion. Violence is not the default resolution. Dissent should not automatically become betrayal.

### 4.6 Recommended governance mapping — PROPOSED

To make the three base-city communities operationally distinct without turning governance into a faction stereotype, use the following initial models:

| Community | Recommended governance | Scope of authority |
|---|---|---|
| Common Ground | Small council with delegated daily roles | Council retains high-impact decisions on admission, protected reserves, evacuation and shared policy; care and routine work are delegated. |
| Relay Network | Distributed coordinators with route/station-level authority | Coordinators control assigned routes, loads and delivery commitments only; no omniscient central command is implied. |
| The Works | Role-based administration with a lead coordinator and specialist leads | Technical leads control safe work procedures and job scheduling; major resource commitments and relocation remain community decisions. |

These are Proposed starting models, not immutable identities. A community may change its process after a leadership crisis, membership change or major event. Emergency authority must be temporary, scoped to a recorded trigger, and subject to expiry or review. The governance model never grants authority outside the holder's defined domain.

### 4.7 Membership overlap — PROPOSED

- An NPC survivor may hold one primary full-community membership at a time.
- An NPC member may maintain service, trade, work, family, guest or personal ties with other communities without becoming a second full member.
- The player character follows the GDD exception: they may join or leave a community and may establish an independent player community when the world conditions allow. This does not create an additional primary community in the initial city roster; it is a later player-driven world state.
- Temporary hosted/guest status is not full membership and must have a defined host and support obligation.
- A transfer requires acceptance by the receiving community and a recorded release/transfer of the previous membership and its obligations.
- An NPC has one authoritative sleeping assignment. Food and water demand follows the current support/custody obligation and must never be counted twice. Player-community membership changes must likewise update support and reserve accounting atomically.
- Membership state, personal relationships and service/work roles are separate concepts; changing one does not silently rewrite the others.

This is a bounded design recommendation intended to prevent duplicate population, bed and reserve accounting while preserving cross-community relationships.

### 4.8 Admission, hosting, travel and community-creation transitions — PROPOSED

All changes to membership, sleeping assignment and food/water support are one logical state transition. The transition must validate every destination constraint before committing; a failed transition leaves the previous state intact.

- **Recruitment:** invitation and acceptance are recorded first; the receiving community must have one vacant assigned bed slot, a valid role/support capacity, and projected food and safe-water coverage of at least two days after admission. On commit, the character's primary membership, sleeping assignment and single supplying-community ledger move together. If any check fails, admission remains pending and no population, bed or demand count changes.
- **Guest hosting:** a guest is not a full member. Before arrival is accepted, record exactly one host community and one existing vacant guest/bed slot. The host community is also the single support-responsibility owner for the guest while hosting; it counts one adult-equivalent of daily FDSU/WDSU demand. A guest cannot occupy a second slot or be charged to a second supplier. Departure, expiry or conversion to membership closes the guest state in the same transition that releases or reassigns the slot and support obligation.
- **Travel and temporary absence:** travel alone does not create a second residence or supplier. The current supplying community remains responsible until a recorded handoff commits. A handoff requires the receiving supplier's acceptance and sufficient available stock/coverage; it atomically removes the traveller from the former supplier's supported-population ledger and adds them to the new one. If no handoff is accepted, the original supplier remains responsible. Arrival/return closes the travel record and does not recreate a duplicate bed or population entry.
- **Departure, death and dissolution:** departure or death closes the active support obligation once; historical membership and transaction records remain. Community dissolution does not delete people or physical stock; each survivor and each stock lot must receive a separately recorded destination/custody outcome.
- **Player-created community:** this is a later player-driven community identity, not a fourth initial community and not an automatic capacity grant. It starts with only the people who explicitly accept membership, sleeping slots that already exist and are assigned to it, and physical stock actually transferred into its custody. Its members must be removed from their previous community/support ledgers in the same committed transition. It uses the same one-membership, one-bed, one-supplier, reserve and transaction rules; it cannot duplicate the initial communities' population, beds, reserves, buildings or services. If no valid shelter/bed and support stock are available, the proposed community may be socially recognized as a plan but cannot be treated as an operational, supplied settlement.

These transitions are Proposed rules. They do not add new beds, stock, NPCs, buildings or an additional initial faction.

### 4.8.1 Transition authority and sleeping-slot ownership — PROPOSED

- **Building/World** owns the authored capacity and stable identity of sleeping slots available within each supported building. Capacity is part of the building definition/state; it is not a separate bed item, furniture simulation or player inventory object.
- **Community/Faction** owns the character-to-slot assignment, primary membership, guest-host state, accepted travel-supply responsibility and the logical transition record for admission, hosting, handoff, departure or dissolution. Each committed transition has a stable identity and is applied once.
- **Economy/Storage** owns physical stock, reservations and the resulting support-demand/supply ledger. It validates the resource/reserve consequences and settles its ledger from the committed community transition; it does not own membership or bed assignments.
- **Character/Social** owns evidence-backed roster availability (present, travelling, absent, missing, deceased). **Survival/Health** alone validates the terminal medical/death outcome; the character record references that outcome rather than independently deciding death.
- A transition validates all participating domains before commit. If any validation fails, the previous membership, slot assignment and supplier remain authoritative. After commit, replay of the same transition ID returns the prior result and cannot double-assign a slot, add population twice, or charge two suppliers.
- Death closes the active membership/support obligation and releases the assigned slot once after the validated death event. Temporary absence or travel does not release a slot or transfer supply responsibility without an accepted handoff. A missing person is not treated as deceased without evidence.
- Save capture must occur before or after the complete logical transition, never between Community assignment and Economy support-ledger settlement.

This ownership split is a proposed integration contract. It does not change the 28-slot opening planning envelope, create bed furniture, change MVP save fields, or authorize a full-game persistence implementation.

## 5. Resource economy and community stewardship

### 5.1 Resource categories

Use the resource catalog defined by the wider game economy. At faction level, resources should be grouped by operational function:
- consumables: food, clean water, medicine and other supplies;
- materials: construction, repair, crafting inputs;
- equipment: tools, protective gear, weapons and machinery;
- strategic stocks: fuel, critical medicine, specialist components;
- service capacity: labor hours, medical attention, transport, storage, and safe shelter.

Service capacity is not interchangeable with physical inventory.

### 5.2 Stock accounting

Each stock record should include:
- resource identifier and quantity;
- owning settlement or storage location;
- condition/quality where relevant;
- reserved quantity and reservation purpose;
- accessible quantity;
- provenance and acquisition event;
- spoilage, degradation, or maintenance rules;
- last verified time and confidence.

Accessible quantity = physical quantity − valid reservations − inaccessible/damaged quantity. Never allow the same stock to be counted as both faction reserve and settlement stock.

### 5.3 Needs and priority

Needs are evaluated by urgency, consequence, and time horizon, not by a single global hunger meter. Proposed priority bands:
1. immediate life safety (critical injury, imminent attack, exposure);
2. essential daily survival (water, food, shelter, basic care);
3. continuity of essential services;
4. maintenance and replenishment;
5. strategic reserves and future resilience;
6. discretionary projects and expansion.

Priority can change with context. A medical emergency may override normal allocation, but the override must have a recorded reason and opportunity cost.

### 5.4 Production and consumption

Production requires:
- suitable location and equipment;
- inputs and usable stock;
- capable labor and time;
- operating conditions;
- a valid production task;
- exposure to interruption, damage, or failure where appropriate.

Do not simulate every work motion. Resolve production in meaningful batches or scheduled work periods. Output is bounded by capacity and inputs. Consumption should be based on actual supported population (present or travelling under the community's supply responsibility), activity, and the needs model. GDD 1.1 proposes 1 FDSU and 1 WDSU per adult per in-game day; these remain Proposed settlement-level planning units, not a calorie/volume simulation. Avoid precise per-person simulation at distant scales if it provides no gameplay value.

### 5.4.1 Daily supply, coverage and protected reserves — PROPOSED

Use the Economy system's FDSU/WDSU ledger units. Each supported adult requires 1 FDSU and 1 WDSU per in-game day.

- Daily demand = number of supported adult-equivalents × 1 FDSU and × 1 WDSU.
- Supported population includes residents present and members travelling under that community's supply responsibility. Departed, deceased or formally transferred people are excluded from that ledger.
- Coverage days = accessible, unreserved FDSU or WDSU divided by the corresponding daily demand. Food and water coverage are calculated separately; the weaker value governs the overall supply warning.
- Physical stock, reservations, inaccessible/damaged quantities and provenance remain owned by Economy/Storage. Faction simulation reads the aggregate and never duplicates it.

**Reserve policy:**
- **Protected emergency reserve:** 2 days of FDSU and 2 days of WDSU per supported adult. It is not tradeable and may be consumed only for essential survival or an explicitly authorized emergency.
- **Operating target:** 3 days of food and safe water coverage. Falling below the target creates a visible constrained-supply warning and prioritization.
- **Tradeable surplus:** only stock above 4 days of coverage, after reservations, planned commitments and the protected reserve are excluded.
- **Critical:** below 1 day of either food or safe water coverage.
- **Strained:** 1 to less than 2 days of either resource.
- **Stable:** at least 2 days of both resources; 3 days or more is the operating target.
- The same stock cannot be counted as both a community reserve and a site/container reserve. A transfer changes custody once.

**Initial planning examples (22 organized members):**

| Community | Initial members | Daily demand (FDSU + WDSU) | Protected 2-day reserve | 3-day operating target | Tradeable only above 4 days |
|---|---:|---:|---:|---:|---:|
| Common Ground | 10 | 10 + 10 | 20 + 20 | 30 + 30 | 40 + 40 |
| Relay Network | 6 | 6 + 6 | 12 + 12 | 18 + 18 | 24 + 24 |
| The Works | 6 | 6 + 6 | 12 + 12 | 18 + 18 | 24 + 24 |
| **Total** | **22** | **22 + 22** | **44 + 44** | **66 + 66** | **88 + 88** |

At the maximum 28 organized members, total daily demand is 28 FDSU + 28 WDSU; the two-day protected reserve is 56 + 56 and the three-day operating target is 84 + 84. These are planning calculations, not additional stock sources.

**Recruitment and rationing:**
- Recruitment is allowed only when a valid bed slot exists and the post-recruit projected reserve remains at least 2 days for both food and safe water.
- Below the 2-day protected reserve, trade and discretionary projects pause before routine rationing begins.
- Rationing is a community decision with a recorded reason, duration and review point; it cannot be a frictionless global slider or silently change item nutrition.
- Production, trade, gathering and scavenging can restore coverage only through actual output/delivery/transfer. No system may create stock merely to return a community to its target reserve.

### 5.5 Reserves and rationing

Communities may define:
- minimum operating reserve;
- emergency reserve;
- protected medical or infant-care allocation where relevant;
- tradeable surplus;
- rationing policy and review date.

Rationing has human consequences: reduced morale, health risk, unequal burden, and disputes. It must not be represented as a frictionless slider. A community may reject a proposed rationing policy or implement it unevenly.

### 5.6 Trade and exchange

Trade agreements may define goods, quantities or limits, delivery window, route, escort, payment, credit, reciprocal service, quality expectations, and breach conditions. Barter need not use a universal currency. Price and value may vary with scarcity, trust, urgency, and access.

Trade execution has states: Proposed, Negotiating, Accepted, Reserved, In Transit, Partially Delivered, Completed, Disputed, Breached, Cancelled. A contract is not fulfilled merely because it was accepted. Goods in transit are not simultaneously available to either party's local stock.

## 6. Inter-faction relationships

### 6.1 Relationship dimensions

Represent each party's view of another as a vector, not one reputation number:

| Dimension | Meaning |
|---|---|
| Trust | Confidence that the other party will act as promised |
| Reputation | General reported standing, potentially based on incomplete information |
| Trade Access | Willingness to exchange and permitted terms |
| Territorial Access | Permission and practical ability to enter or use defined areas |
| Security Posture | Current defensive caution, neutrality, cooperation, or hostility |
| Obligations | Outstanding promises, debts, favors, and responsibilities |
| Knowledge | What the party believes it knows about the other |

Values may be qualitative bands internally if exact numbers add no useful player-facing precision. Relationship state is directional: A's trust in B need not equal B's trust in A.

### 6.2 Relationship change

Relationship changes must cite one or more causes:
- fulfilled or broken agreement;
- aid given or withheld;
- harm, theft, intimidation, or protection;
- reliable information or deliberate misinformation;
- access granted or denied;
- shared risk or successful joint operation;
- witnessed conduct;
- credible reports from third parties;
- leadership or policy change.

A single event should not instantly rewrite all dimensions. For example, a successful delivery may improve reliability/trade access while leaving territorial suspicion unchanged.

### 6.3 Diplomacy and interaction

Supported interaction categories:
- introduction and information exchange;
- request or offer aid;
- trade and contract negotiation;
- access and passage request;
- mediation and dispute resolution;
- joint patrol or operation;
- mutual defense or non-aggression agreement;
- warning, demand, protest, or sanction;
- withdrawal, neutrality, or refusal.

Outcomes depend on interests, evidence, capability, authority, prior conduct, and alternatives. Dialogue choices should express intent; the simulation resolves whether the other party can and will agree.

### 6.4 Agreements and obligations

Every agreement must specify:
- parties and authorized representatives;
- scope and explicit exclusions;
- obligations of each side;
- resources/services committed;
- validity window and review condition;
- delivery or verification criteria;
- permitted exceptions;
- breach and dispute handling;
- termination conditions.

Do not treat an ambiguous conversation as a binding treaty. Informal promises may be recorded as lower-confidence commitments but should still influence expectations if witnessed or repeated.

### Player-facing relationship visibility and escalation — PROPOSED

The player should not receive hidden exact relationship scores or private beliefs. Present:
- observable access/service states and outstanding commitments directly;
- trust and reputation as qualitative bands only when the player has sufficient evidence;
- security posture through visible behavior, warnings and access decisions rather than a universal friendliness meter;
- only knowledge the player has actually acquired.

A consequential diplomacy or conflict response requires a traceable chain: a known cause or credible report; receipt of that information by the affected community; a relevant obligation, policy, access rule or threat; feasible capability and response; and authorization under the current governance model. Responses should normally progress through communication, restriction, negotiation, mediation or withdrawal before coercion. Violence must never trigger solely from a hidden relationship score. Record the cause, evidence and decision authority for every consequential change.

### 6.5 Three-community interaction matrix — PROPOSED

The three initial communities have distinct dependency surfaces, but no pair begins as an automatic ally, enemy or treaty partner. The default relationship stance is **cautious/undetermined** until scenario-authored evidence, witnessed conduct or a committed agreement establishes a more specific state. Each relationship remains directional and multi-dimensional under §6.1.

| Community pair | Primary interaction surfaces | Valid cooperation opportunities | Default constraints and non-automatic outcomes |
|---|---|---|---|
| Common Ground ↔ Relay Network | Medical/care support, food/water assistance, communications, route and delivery coordination | Request/offer aid, negotiate a delivery, exchange verified information, request passage, coordinate an escort or medical transfer | No automatic route access, free stock transfer, shared membership, shared bed assignment or assumed service capacity; each delivery has a manifest/custody record |
| Common Ground ↔ The Works | Repair, maintenance, limited production, medical support, material and labor exchange | Request a repair/service, trade materials or output, negotiate a work order, request safe access to a workshop or care facility | No automatic labor assignment, material reservation, ownership transfer, guaranteed repair slot or release of protected reserves |
| Relay Network ↔ The Works | Cargo movement, vehicle/route repair, infrastructure maintenance, parts and fuel exchange | Negotiate a shipment, repair service, route inspection, escort, parts trade or infrastructure work order | No automatic cargo custody transfer, route control, vehicle ownership transfer, repair completion or unrestricted industrial access |

**Pairwise resolution rules:**
- Every pair may use the interaction categories in §6.3, but each request is checked against the receiving party's local authority, capability, stock, route/access state, current obligations and evidence.
- The relationship vector is stored per direction (A's view of B and B's view of A). Trust, reputation, trade access, territorial access, security posture, obligations and knowledge do not collapse into one score.
- A pair's primary dependency surface does not grant authority over the other community's people, stock, beds, buildings, routes or services.
- Aid, trade, service, passage and joint-operation agreements require named parties/authorized representatives, scope, exclusions, resource/time commitment, validity, verification, breach and termination rules under §6.4.
- A failed or refused request creates no hidden hostility by itself. Any relationship change requires a recorded cause and proportionate, observable evidence.
- Scenario-specific opening trust, access, obligations or conflict must be authored as explicit start-state records. Do not infer them from faction identity, location or the pair's primary interaction surface.

This matrix covers the three possible initial community pairs only. It does not create a fourth initial faction, a universal alliance system or automatic resource/territory sharing.

## 7. Territory, access, and influence

### 7.1 Territory is layered

Avoid a binary owner/not-owner map. A district or site can separately track:
- physical presence;
- routine access;
- service coverage;
- ability to defend;
- local influence;
- recognized claim;
- contested status;
- actual safety and infected pressure.

A faction may operate a clinic in an area without controlling the district. A route may be used by traders while remaining unsafe. A claimed area may lack meaningful presence.

### 7.2 Control transitions

Proposed local states:
- Unobserved
- Unclaimed
- Observed
- Visited
- Access Negotiated
- Influenced
- Maintained Presence
- Contested
- Disrupted
- Abandoned
- Recovered

These are not a mandatory linear progression. Transitions require evidence and a cause: settlement, patrol, service operation, agreement, evacuation, loss of capacity, attack, route disruption, or prolonged absence. The system must not infer control solely from a faction's claim.

### 7.3 Influence

Influence emerges from repeated services and relationships: reliable trade, medical care, protection, repair, communication, fair access, and local trust. It can be limited, overlapping, and reversible. Influence does not automatically grant ownership, obedience, or exclusive access.

### 7.4 Territory and player freedom

The player can negotiate access, remain independent, avoid contested areas, support one party, or challenge a local rule. A blocked route should have a readable cause and, where practical, alternatives. Do not turn the city into a static set of faction gates.

## 8. Security, conflict, and collective action

### 8.1 Security posture

A community's security posture is derived from perceived threats, capability, leadership policy, and current obligations. Proposed states:
- Routine
- Watchful
- Restricted
- Defensive
- Emergency
- Cooperative Operation

A posture change should be localized and time-bounded where possible. Emergency posture requires a trigger and review/expiry rule.

### 8.2 Conflict escalation

Use an escalation ladder with opportunities to de-escalate:
1. concern or warning;
2. access restriction or protest;
3. negotiation failure or sanction;
4. defensive mobilization;
5. limited confrontation;
6. sustained conflict;
7. ceasefire, settlement, withdrawal, or collapse.

Not every conflict uses every stage. The AI should consider negotiation and retreat when capability or expected cost makes combat irrational. No faction should launch a large conflict without a plausible motive, information basis, capability, and logistical path.

### 8.3 Combat and operations

Faction operations are objective-driven, not simulated as continuous tactical battles when off-screen. Examples:
- escort a supply transfer;
- clear or secure a route;
- recover a needed item;
- reinforce a settlement;
- evacuate vulnerable residents;
- investigate a reported threat;
- establish a temporary observation post.

Operation state includes objective, participants, leader, supplies, route, expected duration, known risks, progress, interruption cause, and outcome. Casualties or losses must arise from modeled exposure and uncertainty, not arbitrary random punishment.

### 8.4 Infected pressure

Faction responses to infected threats should use the world simulation's authoritative threat/activity records. A community can detect, report, avoid, contain, divert, or confront a threat depending on capability. Do not create duplicate infected populations in faction simulation. Off-screen outcomes must respect distance, barriers, noise, time, and the fidelity level of the region.

## 9. Community management by the player

### 9.1 Role spectrum

The player may:
- remain an independent survivor;
- be a visitor, trader, or service provider;
- become a trusted associate or member;
- coordinate a limited project;
- hold a leadership role;
- delegate authority and focus on field activity;
- leave or be removed from a role;
- pass leadership to another capable survivor.

No mandatory faction membership or leadership arc is implied.

### 9.2 Management interface principles

The player should manage outcomes and priorities, not every individual action. Provide:
- concise community status and confidence;
- critical needs and projected shortages;
- current tasks, owners, and blockers;
- reserve policy and allocation proposals;
- service availability and capacity;
- agreements, deliveries, and obligations;
- leadership/delegation overview;
- threats, unresolved reports, and recent causal events.

Every management control must explain cost, risk, duration, authority, and reversibility where relevant. Avoid a wall of numeric meters. Use readable bands, trends, and concrete explanations.

### 9.3 Task delegation

A delegated task needs:
- objective and completion condition;
- responsible person or team;
- required capability;
- reserved resources;
- priority and deadline/expiry;
- acceptable risk;
- fallback or cancellation rule;
- progress and outcome record.

The player should be able to delegate broad goals (e.g. maintain water supply) while the responsible NPC chooses feasible sub-tasks within policy. Delegation is not guaranteed success. The system should surface blockers rather than silently stalling.

### 9.3.1 Teaching as a delegated task — PROPOSED

Community task delegation may schedule a teaching session when it has a legitimate objective and an eligible instructor/learner pair. The assignment records the named participants, subject, location, time window, priority, required resources, expected outcome and cancellation/fallback rule.

Community/Faction owns the assignment and delegation status only. Character/Progression validates instructor and learner eligibility, tracks valid learning progress and commits each learner's acquisition once. The community cannot declare a character trained merely because a task was assigned, a manual is stored, or a session was scheduled.

If the instructor or learner becomes unavailable, the session pauses, is reassigned to another independently qualified instructor, or is cancelled under its task policy. A completed learner result remains valid if another learner's participation fails. Resource reservations and releases remain with the source owner: Inventory for carried item stacks, or Economy/Storage for site stock and its reservations. Location/access remains with Building/World. These rules prevent duplicate task ownership and false training completion.

### 9.3.2 Delegated-task readiness and reassignment — PROPOSED

Assigning a person to a task is not proof that the task is executable. Before acceptance/start and after any material change, the task coordinator must resolve the shared readiness gates in PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md §11.5: competence/knowledge, physical condition, availability/workload, tools/facilities, authority/access, inputs and time.

Community/Faction owns the delegated assignment, priority, policy, blocker presentation and reassignment decision. It reads, but does not overwrite, Character/Progression competence, Survival/Health condition, Character/Social availability, Building/World access, Inventory carried/in-transit custody or Economy/Storage site stock/reservations. If a gate fails, report the specific blocker and owning system; do not silently mark the task active or consume reserved stock.

Reassignment requires a fresh full readiness check for the new named actor. Task progress may persist only under the task's explicit handoff rule; the replacement does not inherit the former worker's personal skill, knowledge, condition or learning progress. The task may be delayed, paused, split or cancelled according to its declared fallback policy.

### 9.4 Autonomy and player intervention

Community members generally cooperate with legitimate shared plans; refusal should be exceptional and grounded in serious danger, conflicting duty, personal boundary, incapacity, or loss of legitimacy. This is consistent with the product's intended broad cooperation model. Do not use random disobedience as routine difficulty.

The player may intervene, revise policy, or accept the autonomous decision. The UI should distinguish:
- recommendation;
- accepted plan;
- active task;
- completed outcome;
- failed or blocked task.

### 9.4.1 Decision autonomy and player-approval matrix — PROPOSED

Autonomy is a rule for who may authorize a decision, not a hidden community-wide obedience score. Routine work proceeds without repetitive player confirmation; high-impact decisions remain with the relevant community authority; emergency exceptions are scoped and reviewed.

| Decision class | Autonomous execution condition | Player/leadership notification | Approval or authority requirement |
|---|---|---|---|
| Routine care, stock rotation, ordinary maintenance, assigned gathering/production and local patrol | Within accepted policy, available labor, safe route, valid tools and capacity; no protected-reserve breach | Surface blockers, shortages, injuries or material deviations | No player approval when already delegated; a task owner cannot exceed their domain permission |
| Routine trade or service exchange | Only within delegated scope and only from stock above reservations, commitments and the protected reserve; tradeable surplus follows this document's 4-day threshold in §5.4.1 and the Economy availability/transaction rules in §§11.2.1 and 12.5 | Report committed value, delivery/verification and remaining coverage | Authorized representative required for new/changed obligations or any protected-reserve use |
| Admission, guest hosting, membership transfer or expulsion | Never auto-committed solely by simulation; checks may be prepared automatically | Show invitation, bed/support capacity, coverage and receiving-party response | Receiving community acceptance and scoped membership authority; all bed, supplier and stock participants must validate before atomic commit |
| Protected-reserve release, rationing or emergency allocation | No routine autonomous release | Immediate warning with projected coverage and consequence | Explicit authorized emergency decision with cause, scope, amount, duration and review; no silent global ration slider |
| Treaty, long-term agreement, territorial access or shared infrastructure commitment | Routine status updates may proceed under an existing agreement | Notify parties of delivery, breach, expiry or review | Authorized representatives of all parties; scope, exclusions, resources, time, verification and termination must be recorded |
| Evacuation, relocation, raid or lethal joint operation | Only a previously authorized, bounded emergency policy may trigger immediate life-saving action | Immediate alert and post-action report | Relevant security/leadership authority; emergency action must have a recorded trigger, limited scope and expiry/review |
| Player override or reprioritization | The player may issue only within their current role/delegation and available resources | UI identifies authority, cost, risk, duration and reversibility | Outside the player's authority, present a request to the authorized decision-maker; never silently grant command |

**Autonomy state transitions:**
- **Routine:** all capability, authority, resource, access and safety gates pass; the task executes under existing policy.
- **Notify:** the action remains valid but crosses an operating target, creates a meaningful obligation, or needs a review; execution may continue only if the existing delegation permits it.
- **Approval required:** a new high-impact obligation, protected-reserve use, membership change, treaty, territory change or operation exceeds delegated authority.
- **Blocked:** a hard gate fails; no stock, membership, slot, obligation or task outcome is committed.
- **Emergency exception:** a named life-safety/security trigger permits only the minimum necessary action; it records cause, scope, consumed resources and review/expiry.

Refusal remains exceptional and cause-based under §9.4: serious danger, conflicting duty, personal boundary, incapacity or loss of legitimacy. The UI distinguishes recommendation, accepted plan, active task, completed outcome, blocked task and failed outcome. The matrix does not add per-survivor micromanagement or require confirmation for routine reversible work.

### 9.5 Avoiding management overload

- Bundle routine needs into policy and scheduled review.
- Surface only decisions with meaningful trade-offs.
- Allow sensible defaults and automatic replenishment within explicit limits.
- Keep emergency overrides visible and temporary.
- Do not require repetitive confirmation for routine, reversible tasks.
- Preserve direct exploration and action as the central play experience.

## 10. Player consequences and world reactivity

The world should respond to what the player actually did, what others observed, and what credible reports reached them.

Potential consequence channels:
- access granted, restricted, or revoked;
- trade terms and willingness to cooperate;
- allocation priority and service availability;
- trust, suspicion, and reputation;
- patrol and security posture;
- settlement migration, consolidation, or abandonment;
- leadership legitimacy and internal disputes;
- route usage and local safety;
- future quest/event availability;
- generational memory through institutional records and inherited accounts.

Consequences must be proportionate, causal, and not omniscient. A private action unknown to witnesses or evidence should not instantly change distant faction policy. Rumors can spread, but their source, confidence, and distortion must be represented.

Refusal and inaction are valid player choices. The system may proceed without the player, but should not manufacture punishment solely because a quest was ignored.

## 11. Leadership succession and generational continuity

### 11.1 Succession is not a character copy

When a leader dies, departs, becomes incapacitated, or resigns, the community enters a succession process based on its governance model and established rules. Candidate suitability may consider:
- domain competence;
- trust and acceptance;
- availability and health;
- current duties;
- willingness;
- legitimacy under local procedure;
- ability to maintain essential services.

No candidate is guaranteed to be eligible. Interim leadership, council decision, contested succession, role vacancy, fragmentation, or dissolution may result.

### 11.2 Institutional memory versus personal memory

Preserve:
- agreements and obligations;
- resource and settlement history;
- leadership decisions and policy records;
- known incidents and verified reports;
- service and infrastructure history;
- public commitments and community traditions.

Do not automatically transfer:
- private memories;
- personal relationships;
- unshared discoveries;
- unverified beliefs;
- individual emotional states.

A successor may inherit records and hear accounts, but must form their own relationships and beliefs.

### 11.3 Generational consequences

A new generation can inherit:
- institutions and infrastructure;
- unresolved obligations;
- reputation and external relationships;
- territorial claims and access rules;
- stories, rumors, and partial records;
- advantages and liabilities created by earlier decisions.

The system should support reinterpretation and disagreement about the past. Historical records do not guarantee that later characters understand them correctly.

## 12. Information, intelligence, and uncertainty

### 12.1 Knowledge layers

Maintain separation between:
- **World Truth:** actual authoritative simulation state;
- **Faction Knowledge:** facts, reports, assumptions, and beliefs available to a faction;
- **Character Knowledge:** what an individual has personally learned or been told;
- **Player Knowledge:** information surfaced through gameplay and UI.

A faction must not react to a hidden stockpile, unseen death, or undiscovered threat unless a valid information path exists.

### 12.2 Report records

A report should include:
- source and source type;
- observed/reported time;
- location or subject;
- claim and evidence;
- confidence/reliability;
- whether it is firsthand, secondhand, inferred, or rumor;
- recipients and propagation path;
- correction or contradiction history.

Use the dialogue bible's epistemic categories. A rumor is not promoted to fact just because multiple characters repeat it if they all derive it from the same source.

### 12.3 Information propagation

Information may travel through direct conversation, messengers, trade routes, radio/communication services if available, or visible events. Propagation depends on reach, delay, reliability, and interruption. Avoid global instantaneous knowledge updates.

### 12.4 Knowledge custody, individual learning and authority — PROPOSED

Faction information and individual procedural competence are separate state layers. Community/Faction owns institutional record custody, access policy, collective policy and faction-level reports/beliefs. Character/Progression owns each named character's learned procedural knowledge and skill/proficiency state. Character/Social owns personal relationships, episodic memory and subjective beliefs. Narrative/World owns authoritative world facts and quest truth. These ownership assignments follow CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md §4.1.

Operational consequences:
- A community may possess a manual, map, procedure or institutional record without every member knowing or understanding its contents.
- A character may use an institutional record only after valid access and study, or acquire a procedure through a valid teaching/communication event addressed to that character.
- A faction report can change faction awareness or policy only through a valid information path; it does not automatically create personal procedural knowledge or prove the report's claim.
- A character's private observation or belief is not automatically faction knowledge. It must be communicated through a valid path, with source, time, recipient and reliability preserved.
- A successor may inherit institutional custody, public commitments and accessible records under community rules, but does not inherit the former leader's personal knowledge, private memories, relationships or proficiency.
- If the only knowledgeable specialist dies or leaves, the community may retain its records and reports while losing the active capability to perform the task. Work availability must be recalculated from present qualified people, access, tools, facilities, supplies and time.
- Conflicting reports and corrected beliefs retain provenance and history; repeated retelling from one source does not count as independent corroboration.

Faction-level knowledge therefore informs planning and governance but cannot substitute for a qualified actor. No membership-wide broadcast, global omniscience or automatic skill inheritance is implied. This is a Proposed integration contract and does not change MVP 0.1.

## 13. Simulation architecture and time

This section is a design contract for later technical architecture, not a commitment to a specific code structure.

### 13.1 Simulation tiers

Align with the regional activity design:
- **Active Local:** detailed decisions and tasks for nearby, gameplay-relevant communities.
- **Near-Region Simplified:** scheduled needs, operations, travel, and outcomes at reduced fidelity.
- **Inactive Regional / Macro:** aggregate population, stock, pressure, relationships, and major transitions.

A faction's fidelity can change with relevance and distance. Transitions must preserve state and must not duplicate or erase people, goods, tasks, or events.

### 13.2 Event-driven updates

Prefer scheduled decisions and meaningful events over continuous per-NPC polling. Candidate triggers:
- daily/periodic needs review;
- resource threshold crossed;
- new credible report;
- agreement deadline;
- task completion/failure;
- leadership change;
- settlement threat or service outage;
- route interruption;
- major player action.

Use bounded decision cadence and deterministic tie-breaking where practical. Randomness must be seeded and recorded sufficiently for reproducible debugging.

### 13.3 Causal ledger

Every meaningful state transition should create an event with:
- stable event ID;
- timestamp or simulation interval;
- actor/authority;
- affected entities;
- cause and preconditions;
- state changes;
- resource deltas;
- information exposure;
- reversibility/compensation path where applicable.

The ledger supports save/load, debugging, narrative continuity, and prevention of repeated consequences. It is not a player-facing omniscient log.

### 13.4 Authority and subsystem boundaries

Faction simulation may request or schedule work, but must not become the owner of other systems' state:
- Character/Social owns persistent character identity and evidence-backed roster availability; Survival/Health owns health, injury and terminal-death truth; world/actor movement and Logistics own their respective location/travel state;
- Inventory owns carried/in-transit item quantity and custody; Economy/Storage owns site stock, reservations and stock transactions;
- world/region system owns district state and infected pressure;
- time system owns simulation time;
- quest/event system owns quest and event lifecycle;
- faction system owns membership, governance, policy, agreements, and faction relationships.

Cross-system changes occur through validated commands/events. A faction cannot directly duplicate a character, stockpile, infected entity, or quest outcome.

## 14. Persistence and recovery

Persist stable identities and authoritative state, not transient UI or recomputable presentation.

Required conceptual save groups:
- faction and community identities;
- membership and affiliation history;
- governance model, leadership, delegations, and succession state;
- policy and priority settings;
- settlement/service references;
- stock ledgers and reservations (or authoritative references to economy records);
- relationship dimensions and evidence;
- agreements, obligations, and delivery state;
- operations and task state;
- knowledge/report records;
- causal event cursor or durable event references;
- versioned migration metadata.

### 14.1 Transaction safety

Resource commitments and agreement execution must be transactional. A failed transaction must not consume stock without creating the corresponding result. Replayed events must be idempotent. Load recovery must not repeat completed deliveries, duplicate membership changes, or rerun a succession outcome.

### 14.2 Missing and conflicting records

Missing optional records should follow the project's approved persistence policy; do not infer death, abandonment, or completion from absence alone. Conflicting authority must be resolved by the owning subsystem and surfaced as a validation error rather than silently selecting a convenient value.

### 14.3 Versioning

This document does not authorize a save schema version bump. Any implementation migration requires separate technical design, compatibility policy, tests, and approval under project governance.

### 14.4 Single-writer stock, character and knowledge references — PROPOSED

Faction/Community owns membership, primary affiliation, governance, leadership, policies, work assignments, agreements, obligations, support responsibility and the community's own causal history. It may store references and reservation/commitment IDs, but **Economy/Storage is the sole writer** of physical site/settlement stock, reservations, transfers, food-freshness batches and delivery accounting. A faction save must not serialize a second authoritative stock quantity or freshness clock.

Character/Social owns each person's identity, personal relationships, episodic/private memory and subjective belief; Character/Progression owns learned procedural knowledge and skill/proficiency; Survival/Health owns needs, health, injury, infection and death; Inventory owns player-carried item quantity/custody/condition. Faction/community records reference these facts and own only community membership/role/support obligations. A roster absence or missing report does not itself establish death, loss of inventory or transfer of membership.

A community agreement, support allocation, work assignment or succession event has one stable transaction/event identity and one authoritative writer for each resulting domain effect. Replay cannot duplicate membership transitions, resource transfers, delivery, role succession or learned knowledge. These clauses clarify existing boundaries and do not authorize a schema bump or MVP scope change.

## 15. UI, feedback, and player readability

The player should be able to answer:
- Who is responsible?
- What does this community need now?
- What is likely to happen if nothing changes?
- What is being attempted?
- What has been promised, to whom, and by when?
- Why did a relationship or access rule change?
- What information is uncertain?
- Which person actually knows a procedure, which institutional record is accessible, and what is only a faction report/belief?
- What can I change, and what will it cost?

Present information in layers:
1. immediate actionable alerts;
2. concise status and trend;
3. task/agreement details on demand;
4. history and evidence for deeper inspection.

Avoid presenting hidden precision. If the simulation only knows that supplies are low, show a low-stock state or range rather than an unjustified exact forecast.

## 16. Failure states and recovery paths

Communities may experience:
- temporary shortage;
- service degradation;
- leadership vacancy;
- internal dispute;
- agreement breach;
- route loss;
- infected incursion;
- evacuation;
- fragmentation;
- relocation;
- long-term decline;
- dissolution.

Failure should be gradual where the fiction allows, with warning signals and possible recovery actions. Sudden catastrophic outcomes are appropriate only when a credible immediate cause exists. A community's dissolution does not erase survivors or their history; people may disperse, join other groups, become independent, or remain unlocated.

Never equate a settlement becoming unoccupied with every resident being dead. Use explicit character states and location/knowledge uncertainty.

## 17. Balancing and anti-exploit principles

- No infinite production loops: inputs, labor, time, capacity, and maintenance constrain output.
- No infinite trade arbitrage: transport, risk, scarcity, time, and counterpart needs affect exchange.
- No free remote intervention: distance and communication delay matter.
- No instant territory capture: presence, capability, and sustained activity matter.
- No infinite player delegation: people have duties, fatigue, capability, and competing needs.
- No faction omniscience: information must have provenance and travel.
- No deterministic player favoritism: outcomes should follow shared rules.
- No random punitive collapse: major negative outcomes require traceable causes.
- No permanent snowball by default: recovery, negotiation, defections, and changing conditions can rebalance power.
- No faction immunity: the player cannot be the only party subject to resource and risk constraints.

Balance should be evaluated across independent, cooperative, trade-focused, combat-focused, and community-building playstyles.

## 18. Content production requirements

Every authored faction/community package should define:
- purpose and survival model;
- membership and recruitment rules;
- governance and authority;
- key services and capabilities;
- resource dependencies and vulnerabilities;
- relationship starting assumptions (only after approval);
- information reach and blind spots;
- local presence and access behavior;
- conflict and de-escalation preferences;
- player interaction affordances;
- leadership transition and failure paths;
- mission/event hooks;
- localization and accessibility requirements.

Every authored operation or event should define trigger, knowledge requirements, authority, costs, travel/route constraints, success/failure states, cancellation, and persistent consequences.

## 19. QA and validation matrix

| Area | Required validation |
|---|---|
| Autonomy | Community continues bounded activity without player presence |
| Authority | Unauthorized character cannot commit protected resources or policy |
| Needs | Shortage priorities and emergency overrides behave consistently |
| Economy | No duplicated, negative, or unaccounted stock |
| Trade | Reservations, transit, partial delivery, breach, and replay are safe |
| Relationships | Directional dimensions change only from supported causes |
| Knowledge | Hidden facts do not leak without an information path |
| Territory | Claim, presence, access, influence, and safety remain distinct |
| Leadership | Vacancy, delegation, incapacity, resignation, and succession are valid |
| Dissent | Disagreement does not automatically produce violence |
| Operations | Travel, interruption, risk, and outcome are causally recorded |
| Infected pressure | Faction actions use authoritative world threat state |
| Generations | Institutions persist without transferring private memories |
| Save/load | State survives reload; replay does not duplicate effects |
| Fidelity | Active-to-macro transitions preserve population and resources |
| Performance | Update cadence and active entity count remain within measured budgets |
| Player agency | Independent and non-leader play remains viable |

### 19.1 Required scenario tests

1. A community with adequate supplies maintains routine operations without player intervention.
2. A water shortage causes prioritization, communication, and visible trade-offs before avoidable collapse.
3. A leader becomes unavailable; scoped delegation or succession follows local governance rules.
4. Two factions negotiate passage while each retains different trust and security assessments.
5. A delivery is interrupted; reserved stock is neither duplicated nor silently consumed.
6. A rumor spreads through one source chain and does not become multiple independent confirmations.
7. A settlement loses local presence but its residents are not automatically marked dead.
8. An infected threat is reported late; the faction reacts only after information reaches it.
9. A successor inherits institutional records but not the predecessor's private memories.
10. A player ignores a request; the community proceeds with a feasible alternative without arbitrary punishment.
11. Active simulation is unloaded and later reloaded without duplicated people, resources, or completed events.
12. A faction loses capability and chooses negotiation or withdrawal rather than an implausible large-scale attack.
13. A recruitment request is refused or remains pending when no vacant sleeping slot or required reserve exists; population, bed and demand ledgers remain unchanged.
14. A guest is hosted by one community, contributes one adult-equivalent demand there, and on departure or membership conversion releases/reassigns exactly one slot and support obligation.
15. A traveller's support handoff is delayed or rejected; the previous supplier remains responsible and the traveller is not double-counted at origin and destination.
16. A player-created community is formed from explicitly accepted members and physically transferred stock only; source membership, bed and stock ledgers are debited once and no initial community receives duplicate population or resources.
17. A save/load occurs during or immediately after a community transition; the restored state is either the pre-commit or post-commit state, never a partial duplicate or missing obligation.

## 20. MVP 0.1 boundary

**This document does not expand or alter the approved MVP.**

The following remain outside MVP 0.1:
- multiple autonomous factions and inter-faction diplomacy;
- full community governance, councils, and leadership politics;
- faction-wide resource economy, production, and trade agreements;
- territory influence and control simulation;
- off-screen faction operations and conflict escalation;
- generational institutional succession simulation;
- multi-district community networks and macro population simulation;
- advanced rumor propagation and faction intelligence networks;
- complex management UI and long-horizon autonomous planning.

Only the already approved MVP scope may be implemented for the vertical slice. Any simplified placeholder required for MVP must be separately justified, isolated, and must not be mistaken for this complete design.

## 21. W5 design resolution and remaining validation

The following items now have bounded director recommendations in §§4.6–4.8 and the related economy, persistence, regional-travel and ownership documents. They remain Proposed and are not Product Owner-approved Canon:

- Governance mapping: Common Ground uses a small council with delegated daily roles; Relay Network uses distributed route/station coordinators; The Works uses role-based technical administration.
- Membership: NPC survivors hold one primary full membership at a time; cross-community service, work, trade, guest and personal ties remain separate. The player character retains the GDD-approved ability to join, leave or establish an independent community when conditions allow.
- Relationship visibility: show observable access, services and commitments; show trust/reputation only as qualitative evidence-based bands; do not expose private beliefs or exact hidden scores.
- Diplomacy: consequential responses require a known cause, information receipt, relevant policy/obligation/threat, capability and local authorization. Violence cannot be triggered by a hidden score alone.
- Exchange: barter and negotiated service exchange are the default; local debt/favor/work records may exist, but no universal currency is assumed.
- Institutional continuity: Community/Faction-owned source records, facilities and public obligations can persist; each learner's Character/Progression-owned procedural knowledge remains with that individual unless separately acquired by another person. Private memories, beliefs, personal skills and relationships do not transfer automatically.
- Management complexity: player priorities and consequential approvals coexist with autonomous routine work; no per-survivor micromanagement is required.

Remaining work is validation and integration, not an invitation to invent additional systems:
- Validate the proposed 18–28 organized-member baseline and 0–4 unaffiliated/transient range against scenario content and simulation budgets.
- Validate qualitative relationship feedback and diplomacy gates in representative scenarios.
- Validate that the community UI surfaces actionable shortages, commitments and blocked work without excessive management.
- Validate the full-product UI information hierarchy and representative management scenarios in UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md §8.3; confirm that coverage estimates, blocked reasons, pending handoffs and authority boundaries are understandable without exposing hidden information or requiring routine approvals.
- Validate representative admission, guest hosting, travel handoff, return/cancellation and player-community scenarios for one-member/one-bed/one-supplier accounting; no scenario simulation is claimed by the document-only pass.
- Confirm the three-community model, player-created community exception and all Proposed values in the final Product Owner review.
- Determine release scheduling for the already-defined full-game systems without changing the approved MVP boundary.

Under DECISIONS.md G-006, these bounded recommendations are the working design proposals for continued W5/W7 integration; no item-by-item disposition is required before work proceeds. They remain Proposed pending the Product Owner's consolidated review and do not become Approved Canon through implementation or repetition.

## 22. Change governance

- This document is a proposed design reference, not a product approval.
- Names and profiles in `FACTION_DOSSIERS.md` remain proposed.
- Any change to approved product decisions must be explicitly approved by the product owner and recorded in `DECISIONS.md`.
- Any proposed change to MVP must be separately reviewed and approved; this document grants no such permission.
- Technical implementation requires architecture, performance, persistence, and test plans.
- Unknown history and zombie origin remain unknown unless separately established through the Canon process.

---

**End of document.**
