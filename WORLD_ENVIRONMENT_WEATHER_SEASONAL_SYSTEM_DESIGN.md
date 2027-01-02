# AFTER ZERO — World Environment, Weather & Seasonal System Design

- Document status: **WORKING DRAFT — PROPOSED; NOT CANON**
- Authority: `GDD.md`, `DECISIONS.md`, and `MVP.md` remain controlling.
- Scope: Full-game environmental state, weather, seasons, temperature, exposure, visibility, surface conditions, day/night integration, regional effects, persistence, and validation.
- MVP boundary: This document does **not** expand MVP 0.1.
- Design principle: Environment is a causal world system. It changes what the player can perceive, where and how they can travel, what exposure they accumulate, and how existing systems respond—without becoming a constant micromanagement burden.

## 1. Purpose and Design Outcomes

AFTER ZERO requires a world whose environmental conditions evolve over time and have meaningful, understandable effects. Weather and seasons must be more than visual effects, but they must not become a collection of disconnected survival meters or arbitrary difficulty modifiers.

This specification defines a shared environmental foundation for:
- Global and local weather conditions.
- Seasonal progression and seasonal context.
- Ambient temperature and player exposure.
- Rain, snow, wind, fog, storms, and other approved weather expressions.
- Visibility, lighting, sound attenuation, movement, and route conditions.
- Zombie perception and movement responses.
- Survivor health and exposure.
- Resource access, storage, agriculture, and regional activity.
- Day/night and the authoritative world clock.
- Active, near-region, and inactive simulation.
- Persistence, tuning, QA, and performance validation.

The intended result is a coherent environmental simulation in which a weather event has consistent consequences across relevant systems. A heavy storm may reduce visibility, mask some sounds, change travel conditions, and increase exposure for an unprotected survivor. It must not independently invent unrelated penalties or silently alter unrelated systems.

## 2. Controlling Approved Product Decisions

The following rules are controlling constraints and must not be reinterpreted as new proposals.

### 2.1 World environment
- The world uses a dynamic, layered environment system containing weather, seasons, temperature, and environmental changes.
- Environmental conditions may meaningfully affect exploration and visibility, movement, zombie behavior and activity, survivor health and exposure, resource access and transport, agriculture, and regional conditions.
- These effects must remain understandable and balanced.
- Avoid permanent punishment, excessive complexity, and the need to micromanage weather details continuously.
- The environmental system integrates with regional ecology and multi-level world simulation within the performance budget.

### 2.2 Approved temperature boundaries and exposure
- Below **5°C** is cold danger.
- From **5°C through 30°C** is the non-critical temperature range.
- Above **30°C** is heatstroke danger.
- Exposure depends on clothing, shelter, shade, wind, rain, wetness, and heat/cold sources.
- The approved internal exposure index is 0–100:
  - 25: warning.
  - 50: performance reduced by 10%.
  - 75: 1 Health damage per hour.
  - 90: 2 Health damage per hour.
- A permanent temperature/exposure HUD bar is not required.
- The player should not be forced into constant manual temperature adjustments.

These values are product decisions. This document does not change them.

### 2.3 Approved zombie responses to environmental conditions
- Strong wind makes other sounds harder for zombies to hear and reduces the range or accuracy of their auditory response. It does not eliminate hearing.
- Dense fog limits zombie sight and makes visual detection harder. Fog alone does not impair hearing.
- Heavy rain limits zombie sight and makes visual detection harder. Heavy rain noise can also reduce the range or accuracy of auditory response, but does not eliminate it.
- Heat and high temperature do not meaningfully impair zombie movement or performance.
- Cold and freezing conditions slow zombie movement, but do not by themselves make zombies completely immobile. The effect is limited to reduced movement speed.
- Toxic gases do not damage, slow, or incapacitate zombies.
- Dense smoke limits or can fully block zombie visual detection, but does not by itself block hearing.

### 2.4 Time and day/night
- The day/night cycle affects lighting, visibility, danger, AI, communities, and events.
- Night is more dangerous, but the player is not forbidden from going outside.
- The approved initial SimulationClock design is:
  - Ordinary time: 12 times real time.
  - Sleep/rest: 60 times real time.
  - Fixed step: one in-game second.
  - Maximum six fixed steps per frame.
- Combat may be paused.
- Focus loss, minimize, or suspend must pause the game and must not auto-resume.
- Frame drops must not create runaway world-time advancement.

### 2.5 Canon unknowns that remain unknown
- The opening date and starting environmental conditions are not approved as Canon. A shared Proposed opening state is documented in §7.4 and `WORLD_DISTRICT_BIBLE.md` §13.1; it remains a proposal, not an established world fact.
- The city is fictional and compact; no real-world city or country is required. A bounded temperate four-season climate is proposed in Section 7.7; no real-world location is implied.
- The approved product direction requires two equivalent calendar presentations: Gregorian for English UI and Solar Hijri for Persian UI. Both display the same authoritative in-game day and time; language changes presentation only. Exact conversion/leap-year implementation remains a Proposed technical detail and must use a validated official Solar Hijri algorithm rather than a fixed 33-year approximation.
- Solar Hijri month lengths are six 31-day months, five 30-day months, and Esfand at 29/30 days. Leap years must follow a validated implementation of the official astronomical Solar Hijri calendar, not a fixed 33-year approximation.
- The exact initial temperature and weather are not approved as Canon; the values in §7.4 are a shared Proposed opening state only.

No example or tuning scenario in this document may be mistaken for a canon fact about the opening scenario.

## 3. Design Principles and Non-Goals

### 3.1 Principles
1. **One authoritative environment state:** Weather and environmental facts have a single owner; dependent systems consume them rather than inventing parallel versions.
2. **Causal effects:** A system changes only when a supported environmental input justifies that change.
3. **Readable feedback:** The player can infer relevant conditions from the world, audio, character response, and concise UI.
4. **Bounded realism:** Simulate what creates meaningful choices; abstract details that do not.
5. **Local variation with global coherence:** Conditions may differ by region, but transitions must remain plausible and consistent with the world model.
6. **No arbitrary punishment:** Weather is not a hidden difficulty multiplier.
7. **No constant chores:** Environmental preparation is a planning choice, not repeated meter maintenance.
8. **Performance-aware fidelity:** Detailed weather is active near the player; distant regions use compact state transitions.
9. **System ownership:** Environment supplies conditions; health, AI, navigation, agriculture, and economy own their respective consequences.
10. **MVP discipline:** Full weather, seasonal simulation, and regional environmental effects remain outside MVP 0.1.

### 3.2 Non-goals
- Real-world meteorological accuracy or a full atmospheric fluid simulation.
- Per-particle rain, snow, wind, or fog simulation as gameplay authority.
- A complex global climate model.
- Arbitrary seasonal disasters or mandatory seasonal chores.
- New diseases, temperature thresholds, or exposure rules not approved in the GDD.
- New zombie senses or environmental vulnerabilities beyond approved behavior.
- Fully simulated weather at every distant world coordinate every frame.
- A fixed real-world city, country, climate, or opening season.
- Expanding MVP 0.1.

## 4. System Architecture and Ownership

The environment system provides time-consistent environmental facts. It does not own all downstream gameplay calculations.

### 4.1 Environment authority
Owns:
- Weather state and transition state, advanced from the authoritative Session/Time world clock.
- Seasonal context derived from the approved world-calendar/time source; Environment does not create or advance a separate clock.
- Ambient temperature by relevant world region or local zone.
- Visibility conditions and broad atmospheric attenuation.
- Wind and precipitation intensity bands, with timestamped precipitation observations/history addressable by region/local zone and authoritative world-time interval.
- Wetness/precipitation exposure inputs where supported; plot-specific shelter/runoff interpretation and crop-demand offsets remain with their owning dependent systems.
- Environmental event identity, start/end basis, and provenance.
- Compact regional environment summaries for reduced-fidelity simulation.

### 4.2 Dependent system ownership

| System | Environment provides | Dependent system owns |
|---|---|---|
| Player health/exposure | Temperature, rain, wind, wetness context, shelter context | Exposure accumulation, thresholds, Health consequences, recovery |
| Zombie AI | Visibility and auditory attenuation, temperature band, relevant surface conditions | Detection, search, movement speed, attack behavior |
| Navigation/movement | Surface condition and environmental obstruction context | Traversal cost, traction, movement response, route validity |
| Lighting/rendering | Time, weather, cloud/fog/precipitation presentation state | Rendering, shadows, exposure, visual effects |
| Audio | Wind/rain masking context | Sound event emission, audibility, attenuation, mix |
| Agriculture | Season, temperature/weather history and forecast context if supported | Crop eligibility, growth, yield, loss and labor rules |
| Economy/storage | Environmental exposure conditions | Spoilage or damage only where a separately approved resource rule exists |
| Regional simulation | Compact local weather and seasonal state | Population activity, travel, production, and event consequences |

The environment system must not directly subtract Health, slow zombies, damage crops, or spoil inventory. It supplies authoritative inputs; the owning system applies its own approved rule.

### 4.3 Data flow
1. The authoritative world clock advances.
2. The environment authority advances weather/season state using bounded simulation steps.
3. It publishes a compact environment snapshot or change event.
4. Relevant dependent systems consume the snapshot.
5. Each dependent system applies its own rules once.
6. Persistent environmental changes are committed through the world persistence owner.

Avoid circular dependencies. For example, zombie movement must not change weather, and the health system must not rewrite ambient temperature to represent exposure.

## 5. Environmental State Model

### 5.1 Global and local context

Use a layered model:
- **World context:** Calendar/time basis, broad season, and world-level environmental identity.
- **Regional context:** Weather regime, ambient temperature range, and persistent regional conditions.
- **Local context:** Conditions relevant to the player's immediate position, building, route, or encounter.

Local conditions may differ from a regional summary because of elevation, indoor/outdoor state, shelter, shade, water proximity, or authored local effects where those are supported. Do not create a large arbitrary grid of independent weather cells without demonstrated value.

### 5.2 Environment snapshot

A compact snapshot may contain:
- World-time reference and update version.
- Region/local-zone identity.
- Season identifier or seasonal phase.
- Ambient temperature.
- Weather category and intensity band.
- Wind intensity/direction band where relevant.
- Precipitation type and intensity.
- Fog/atmospheric visibility band.
- Broad visibility and sound-masking modifiers.
- Wetness or surface-condition context where supported.
- Active environmental event references.
- Next transition basis or forecast summary, if the design supports player-facing forecasts.

Exact data structures, units, update cadence, and serialization format are engineering decisions. Do not create duplicate clocks or duplicate authoritative temperature fields in dependent systems.

### 5.3 Environmental categories

Use five primary weather states, matching the GDD:
- Clear.
- Cloudy / overcast.
- Rain (light, moderate or heavy intensity).
- Storm (rare combined severe rain/wind/thunder event).
- Snow (seasonal and temperature-gated).

Fog/dense fog and wind/strong wind are secondary environmental modifiers, not additional primary weather states. They may accompany a primary state when plausible. Snowfall occurs only in cold conditions; persistent deep snow and blizzard gameplay are excluded from the baseline. Heavy rain, severe storms and dense fog are uncommon rather than routine.

This is a bounded content taxonomy, not a forecast schedule. Do not add separate weather states unless they create a distinct player decision and are justified by the compact fictional setting.

### 5.4 Intensity bands

Use a small number of understandable bands (for example: light, moderate, heavy) where a system needs graded effects. The exact band thresholds and transitions must be tuned and documented.

Do not expose raw internal weather values to the player unless they support a meaningful decision. A readable description is usually preferable to a complex meteorological dashboard.

## 6. Weather State and Transitions

### 6.1 Transition behavior
Weather should transition plausibly rather than switch abruptly between unrelated states, except where a designed event explicitly justifies a rapid change.

A transition can define:
- Previous state.
- Target state.
- Start time and expected transition window.
- Current transition progress or stage.
- Region/local scope.
- Cause or scenario reference.
- Interruption or replacement rules.

The environment system should support deterministic or reproducible transitions where required by world seeds, saves, and QA. Exact weather randomness and seed policy are engineering decisions.

### 6.2 Event-driven changes
Weather may change due to:
- The selected regional weather model.
- Time and seasonal context.
- Authored scenario events.
- Explicit world events.
- Valid regional environmental rules.

Do not invent weather events solely to punish a player who is traveling, injured, or low on supplies. Event frequency and severity must respect the world's established climate and pacing.

### 6.3 Forecasting and uncertainty
A forecast feature is a proposed player-facing convenience, not an approved mandatory subsystem. If included:
- Forecasts should communicate a useful time window and broad confidence.
- Forecasts must not reveal perfect future knowledge if the fiction does not support it.
- An inaccurate forecast must have a documented cause, not random deception.
- The player must be able to make sensible plans without checking a forecast constantly.

### 6.4 Weather persistence
Weather transitions must not reset simply because the player leaves and re-enters a region. The environment authority stores the relevant current state and transition basis. A distant region may advance through compact time slices, but it must reach a state consistent with elapsed authoritative world time.

## 7. Seasons and Long-Term Environmental Progression

### 7.1 Seasonal role
Seasons provide long-term context for:
- Ambient temperature trends.
- Day length and lighting context.
- Weather probability profiles.
- Surface and travel conditions.
- Agricultural planning and production.
- Environmental appearance and vegetation.
- Community preparation and resource demand.
- Regional activity and route reliability.

Seasons should change the world gradually and create planning opportunities. They must not become a mandatory calendar checklist.

### 7.2 Seasonal phases
A proposed implementation may represent a season as a sequence of phases such as onset, established, transition, and end. This is a modeling option, not a decision about the number or names of seasons.

جزئیات اجرایی پیشنهادی برای تقویم دوگانه مصوب GDD دو نمایش واقعی و هم‌ارز را پیاده می‌کند:

- **English UI:** Gregorian calendar؛ ۱۲ ماه با طول واقعی، ۳۶۵ روز در سال عادی و ۳۶۶ روز در سال کبیسه. قاعده کبیسه: بخش‌پذیری بر ۴، به‌جز سال‌های قرنی که فقط در صورت بخش‌پذیری بر ۴۰۰ کبیسه‌اند.
- **Persian UI:** Solar Hijri calendar؛ فروردین تا شهریور هرکدام ۳۱ روز، مهر تا بهمن هرکدام ۳۰ روز و اسفند ۲۹ یا ۳۰ روز. کبیسه باید مطابق الگوریتم معتبر تقویم رسمی هجری شمسی و محاسبه نجومی اعتدال بهاری تعیین شود؛ چرخه ۳۳ساله ثابت و تقریبی کافی نیست.
- هر دو نمایش به یک زمان/روزشمار authoritative متصل‌اند. تغییر زبان فقط تاریخ و نام ماه را تبدیل می‌کند و نباید زمان، فصل، رویداد، کشاورزی، ذخیره یا شبیه‌سازی را تغییر دهد.
- فصل‌ها یک وضعیت مشترک در جهان‌اند و از زبان رابط مستقل هستند. در نمایش شمسی، بهار فروردین–خرداد (۹۳ روز)، تابستان تیر–شهریور (۹۳ روز)، پاییز مهر–آذر (۹۰ روز) و زمستان دی–اسفند (۸۹ روز در سال عادی و ۹۰ روز در سال کبیسه) هستند. در نمایش میلادی، همان لحظه‌های فصلی به تاریخ میلادی متناظر تبدیل می‌شوند؛ تغییر زبان نباید مرز فصل را جابه‌جا کند.
- تاریخ شروع بازی و فصل آغازین هنوز تعیین نشده‌اند. شهر همچنان خیالی و اقلیم آن مستقل از تقویم نمایشی باقی می‌ماند.

### 7.3 Calendar and leap-year rules

- The world clock has one authoritative day/time sequence. Calendar systems are presentation/conversion layers and cannot advance or alter simulation time.
- Gregorian display uses the real 12-month sequence and month lengths; common years have 365 days, leap years 366 days, using the Gregorian century rule.
- Solar Hijri display uses the real Persian month sequence: Farvardin–Shahrivar 31 days each; Mehr–Bahman 30 days each; Esfand 29 or 30 days. Leap years must use a validated official astronomical Solar Hijri algorithm, not a simplified fixed 33-year cycle.
- Persian UI displays Persian month names and Solar Hijri dates. English UI displays Gregorian month names and dates. Date conversion must be deterministic and bidirectional for the supported in-game date range.
- The four seasons are a single world-state classification independent of UI language. In Solar Hijri display: Spring (Farvardin–Khordad, 93 days), Summer (Tir–Shahrivar, 93 days), Autumn (Mehr–Azar, 90 days), Winter (Dey–Esfand, 89 days in common years / 90 in leap years). Gregorian UI displays the corresponding Gregorian dates for those same seasonal boundaries.
- The opening date and starting season remain a separate narrative choice; no opening date is invented by this calendar decision.
- The in-world calendar does not need to match the player's real current date or real-world clock.

### 7.4 Proposed shared opening state
The broad fictional climate profile is proposed in Section 7.7. The shared opening state is 12 Mehr 1405 / 4 October 2026, 07:30 local, early autumn, 16°C, overcast, light breeze and dry/no precipitation. It applies to S01–S03; scenario differences remain in resources, threats, community/service condition, routes and information access. This baseline is Proposed pending Product Owner review. The city remains fictional; no real-world location is implied.

### 7.5 Seasonal transitions
A seasonal transition should update the environment context and notify dependent systems. It must not:
- Reset weather arbitrarily.
- Instantly alter all temperatures without a plausible transition.
- Force every community into a fixed chore schedule.
- Create or destroy resources without an owning system and recorded cause.
- Re-run seasonal effects multiple times after save/load.

### 7.6 Seasonal preparation
Communities may prepare for environmental transitions through storage, clothing, shelter maintenance, route planning, and agricultural work where those systems exist. These activities depend on actual labor, materials, knowledge, and time.

No community should receive free preparation or output solely because a season changed. Regional activity design owns the eligibility and execution of these tasks.


### 7.7 Proposed fictional climate profile — temperate four-season

The city uses a **temperate continental-style four-season climate** as a broad fictional design profile. It is not tied to a real country, latitude, named region or exact real-world weather record.

| Season | Typical ambient temperature band | Broad weather tendency |
|---|---:|---|
| Spring | 8–22°C | Variable; moderate rain is common, with occasional fog and cool/windy periods. |
| Summer | 18–32°C | Generally warmer and drier; occasional short rain/storm events; temperatures above 30°C occur during warm spells. |
| Autumn | 7–20°C | Cooling and variable; moderate rain and occasional fog/wind are common. |
| Winter | -4–8°C | Cold; temperatures below 5°C are frequent; precipitation is usually cold rain with occasional snow. |

Rules:
- These are broad seasonal planning bands, not hard daily minimum/maximum limits. Individual weather periods may sit outside them without creating a new climate zone.
- Seasonal patterns make both approved temperature danger boundaries meaningful: cold exposure below 5°C occurs mainly in winter and cool transition periods; heat danger above 30°C occurs during summer warm spells.
- Snow is occasional and limited. Snow cover may persist briefly during sustained freezing conditions but does not become a deep-snow survival subsystem.
- Fog is occasional, most plausible during cool/moist periods; strong wind and severe storms are uncommon events.
- The baseline excludes tropical cyclones, monsoon seasons, desert climate, extreme blizzards and persistent catastrophic weather.
- The shared opening environmental date/time/season/weather state is defined in §7.4 of this document. The starting community and character composition is defined in WORLD_DISTRICT_BIBLE.md §13.1. These are scenario baselines, not a change to the general climate profile; GDD.md has no numbered §13.2 subsection.
- Environment owns the climate/weather context; Health, Zombie AI, Navigation, Agriculture, Economy and Audio own their respective consequences. No consequence is applied twice.


## 8. Temperature and Player Exposure Integration

### 8.1 Approved temperature bands

| Ambient temperature | Approved interpretation |
|---|---|
| Below 5°C | Cold danger |
| 5°C through 30°C | Non-critical temperature range |
| Above 30°C | Heatstroke danger |

These boundaries are strict. Do not round or reinterpret them into different thresholds.

### 8.2 Exposure inputs
The exposure system evaluates ambient temperature together with:
- Clothing and insulation.
- Indoor/outdoor state and shelter quality.
- Shade and direct environmental exposure.
- Wind.
- Rain and wetness.
- Available heat or cooling sources.
- Duration of exposure and relevant recovery opportunities.

The environment system supplies ambient conditions and weather context. The player health system calculates the 0–100 exposure index and its consequences.

### 8.3 Approved exposure consequences

| Exposure index | Approved consequence |
|---:|---|
| 25 | Warning |
| 50 | Performance reduced by 10% |
| 75 | 1 Health damage per hour |
| 90 | 2 Health damage per hour |

The exposure index is not a second temperature scale. It represents accumulated exposure under the approved health model.

### 8.4 Player counterplay
Environmental preparation should be strategic:
- Choose appropriate clothing.
- Use shelter.
- Seek shade or protection from wind and precipitation.
- Avoid unnecessary exposure windows.
- Use valid heat or cooling sources.
- Plan travel around weather and time.
- Recover in conditions that allow exposure to decline.

The game should not demand constant toggling of clothing, heating, or cooling. UI feedback should make a meaningful intervention clear without requiring continuous observation.

### 8.5 Indoor and sheltered conditions
A building or shelter should modify exposure only according to its authored protection properties. Indoor status alone must not guarantee complete protection if the structure is damaged, exposed, unheated, or otherwise unsuitable.

Detailed insulation, heating, cooling, and shelter-quality tiers are delegated to environment/level design and the player health system. They must not contradict the approved thresholds or add new exposure penalties without review.

### 8.6 Health ownership and persistence
Exposure accumulation, Health damage, warnings, and recovery are owned by the player survival/health system. The environment system supplies conditions and time. Save/load must not apply elapsed exposure or hourly damage twice.

## 9. Visibility, Lighting, and Exploration

### 9.1 Visibility layers
Distinguish:
- **Lighting:** Available illumination and contrast.
- **Atmospheric visibility:** Fog, precipitation, smoke, and other visibility-limiting conditions.
- **Occlusion:** Physical obstruction by walls, vegetation, structures, and objects.
- **Perception capability:** What a particular actor can detect under the current conditions.

These are related but not interchangeable. A dark scene is not automatically foggy; fog does not automatically block sound; an opaque wall is not a weather effect.

### 9.2 Player visibility
Lighting and weather should support readable navigation and threat recognition. Avoid visual effects that make essential traversal or combat information unfairly unreadable.

The player camera, indoor visibility management, and material occlusion rules remain governed by the camera and level design specifications.

### 9.3 Zombie visibility integration
The zombie AI system consumes environmental visibility inputs. The approved responses are:
- Dense fog reduces visual detection.
- Heavy rain reduces visual detection.
- Dense smoke can limit or fully block visual detection.
- Wind alone does not reduce visual detection.
- Darkness and lighting affect visual conditions according to the approved perception model.
- Heat does not impair zombie performance.
- Cold slows zombie movement but does not immobilize zombies.

The environment system must not directly set zombie detection success. Zombie AI remains responsible for evaluating its own sight and perception.

### 9.4 Day/night
The authoritative world clock drives day/night lighting and visibility context. Night is more dangerous, but not a hard lock on player movement.

Night danger should emerge from approved factors such as visibility, zombie activity, and encounter readability. Do not add arbitrary night-only damage or invisible accuracy penalties.

### 9.5 Visual presentation
Weather presentation may use layered effects, lighting changes, surface materials, ambient audio, and environmental animation. Presentation intensity must be separated from gameplay authority so that a visual particle effect does not determine collision, exposure, or detection.

## 10. Sound, Wind, and Precipitation

### 10.1 Environmental masking
Wind and heavy rain may mask sound. The environment supplies broad masking context; the audio and zombie perception systems determine the audibility of individual sound events.

Approved distinctions:
- Strong wind reduces the range or accuracy of zombie auditory response but does not eliminate hearing.
- Heavy rain can reduce auditory detection through rain noise, but does not eliminate hearing.
- Dense fog does not impair hearing.
- Smoke does not by itself block hearing.
- Wind does not by itself reduce visual detection.

### 10.2 Sound ownership
Footsteps, engines, alarms, impacts, and other sources continue to emit sound events under their own source rules. Weather must not silently change the source's authored loudness; it changes the environmental audibility context.

The same environmental masking must be applied consistently to relevant listeners. Avoid one weather rule for zombies and a contradictory rule for the same physical sound without an explicit gameplay reason.

### 10.3 Audio presentation
Rain, wind, thunder, vegetation, and building response may contribute to atmosphere. Audio mix must preserve critical cues and accessibility. The mix may prioritize nearby threats without granting the player impossible directional information.

## 11. Movement, Surfaces, and Travel

### 11.1 Surface conditions
Weather may change surface condition where the traversal model supports it. Candidate effects include:
- Wet or muddy ground.
- Snow-covered routes.
- Reduced traction or increased movement cost.
- Obstructed or slower travel on selected routes.
- Visibility-related navigation difficulty.

These are proposals for the full game. No exact movement multiplier, friction value, or universal route penalty is approved here.

### 11.2 Player movement
Movement consequences should be legible and limited. A wet or snow-covered surface should not randomly seize control or make ordinary movement unreliable without clear context.

The player movement system owns movement speed, traction, and handling. Environment supplies surface condition.

### 11.3 Vehicle travel
Weather may influence route condition, visibility, and travel cost if supported by the vehicle and traversal model. Do not introduce a complex vehicle physics/weather simulator by default.

Vehicle control and mechanical condition remain owned by the vehicle system. Any weather-related traction or visibility effect must be tuned against the approved accessible control experience.

### 11.4 Route and regional access
Regional simulation may use weather summaries to represent travel delay, temporary route difficulty, or exposed-work interruption where a real rule supports it. Weather must not mark routes impassable arbitrarily or teleport travelers.

A route status change must have a cause, time basis, and persistence behavior. The regional simulation system owns the route consequence.

## 12. Zombie Environmental Response Matrix

This matrix consolidates approved responses and defines system boundaries.

| Condition | Approved zombie response | Not permitted |
|---|---|---|
| Strong wind | Reduced range/accuracy of hearing other sounds | Total hearing immunity; reduced sight by wind alone |
| Dense fog | Reduced visual detection | Hearing impairment from fog alone |
| Heavy rain | Reduced visual detection; rain noise may reduce hearing range/accuracy | Total sensory shutdown |
| High temperature/heat | No meaningful movement or performance impairment | Heat damage, heat fatigue, or automatic slowdown |
| Cold/freezing | Reduced movement speed | Complete immobilization from cold alone |
| Toxic gas | No damage, slowdown, or incapacitation | Gas-based zombie kills |
| Dense smoke | Reduced or fully blocked visual detection | Hearing blocked by smoke alone |
| Darkness | Visual conditions change under the approved perception model | Automatic supernatural night vision or arbitrary omniscience |

The zombie AI document owns detailed detection, movement, and behavior implementation. This document owns the environmental inputs and their approved interpretation.

## 13. Resources, Agriculture, and Communities

### 13.1 Resource access
Weather and seasons may affect access to resources, travel routes, exposed work, and regional availability. The effect must be grounded in a real dependency:
- A route is physically or operationally affected.
- A work activity is exposed to the condition.
- A resource source has a defined seasonal or environmental constraint.
- A storage or production rule explicitly supports environmental sensitivity.

Do not create scarcity by simply reducing all loot or supplies during bad weather.

### 13.2 Agriculture
Seasonal agriculture may depend on season, temperature, water, soil/site, labor, inputs, and storage. The agriculture system owns crop eligibility, growth, output, and loss.

This document does not define crop species, planting dates, yields, frost tolerance, irrigation requirements, or harvest calendars. Those require a dedicated agriculture/content design and an approved world climate.

### 13.3 Storage and spoilage
Environmental effects on stored goods require explicit resource-specific rules. Do not assume every item spoils, freezes, rusts, or degrades due to weather.

Storage exposure may be relevant only where the item category and storage design justify it. Economy and inventory own the resulting quantity/condition changes.

### 13.4 Community preparation
Communities may prepare for seasonal transitions through available labor, resources, knowledge, and facilities. The world simulation system must ensure that:
- No labor or stock is invented.
- A task cannot complete without its requirements.
- The same seasonal task is not repeated after reload.
- Communities without capability are not granted free protection.
- Preparation is not a mandatory chore imposed on the player every cycle.

### 13.5 Regional simulation
Near and distant regions may use compact environment summaries and time-sliced updates. They must not run full local weather effects or replay every missed weather frame. Results must remain consistent with authoritative time and the owning regional rules.

## 14. Environmental Events and World Interaction

Environmental events may influence authored and dynamic world events where dependencies are explicit. Examples for design exploration include a storm delaying an exposed journey, heavy rain changing a local route condition, or a seasonal transition creating a preparation opportunity.

These are illustrative patterns, not approved named events or canon facts.

Each event should define:
- Trigger and environmental preconditions.
- Affected region and time window.
- Systems that own each consequence.
- Required resources, labor, or player information.
- Duration and termination condition.
- Persistence and replay protection.
- Whether the player can observe, anticipate, or respond.

Avoid event cascades that make one weather change trigger many unrelated penalties.

## 15. Time, Simulation Cadence, and Fidelity

### 15.1 Authoritative clock
The environment system consumes the approved SimulationClock. It must not create its own independent world clock.

Approved initial time rules:
- Ordinary time advances at 12x real time.
- Sleep/rest advances at 60x real time.
- Fixed step is one in-game second.
- Maximum six fixed steps per frame.
- Combat pause is allowed.
- Focus loss/minimize/suspend pauses the game without auto-resume.
- Frame drops must not cause runaway time advancement.

Any future change to these values requires the established product decision process.

### 15.2 Active local simulation
Near the player, update conditions with enough fidelity to support:
- Local weather presentation.
- Temperature/exposure inputs.
- Visibility and sound masking.
- Surface condition where supported.
- Local zombie and navigation responses.
- Relevant environmental transitions.

### 15.3 Near-region simulation
Use reduced update frequency and compact summaries for nearby regions. Preserve meaningful weather transitions, route conditions, and community activity without simulating every visual or physical detail.

### 15.4 Inactive/distant simulation
Use time slices or state transitions based on elapsed authoritative world time. Do not replay each missed rain frame, snow particle, wind gust, or lighting frame.

Distant simulation may update seasonal context, regional weather summaries, and supported consequences. It must preserve cause, time, and ownership.

### 15.5 Fidelity transition invariants
- One authoritative environment state per region/time interval.
- No duplicate application of a weather event.
- No double advancement by both active and aggregate simulation.
- Re-entering a region reconstructs conditions consistent with elapsed world time.
- A save/load cannot reset a transition or replay its consequences.
- No exact local weather detail is fabricated from a coarse summary without a valid reconstruction rule.

## 16. Persistence and Data Contracts

### 16.1 Persistent state
The exact schema is an engineering decision, but the environment authority may need to persist:
- World-time reference and calendar basis.
- Current season/phase identifier.
- Regional weather state.
- Active transition and its start/target/time basis.
- Temperature or environmental summary where it is not safely derivable.
- Relevant event identifiers and completion/application status.
- Deterministic seed or reproducibility reference where required.
- Version information for safe reconstruction.

### 16.2 Derived/transient state
Normally reconstruct rather than persist:
- Individual rain/snow particles.
- Per-frame wind animation.
- Render-only fog layers.
- Temporary audio mix values.
- Short-lived visual effects.
- Derived local presentation values that can be rebuilt from authoritative state.

### 16.3 Save/load invariants
- Weather and season do not reset on load.
- A transition is not applied twice.
- Elapsed time is advanced once.
- Exposure damage is not duplicated.
- Seasonal production or loss is not replayed.
- Regional summaries and active local state cannot both advance the same region.
- Unknown starting climate/season is not silently filled with an invented canon value.
- Schema changes follow the approved persistence/versioning process.

This document does not authorize a save-schema expansion for MVP 0.1.

### 16.4 Single-writer event and time handoff — PROPOSED

Environment owns season/phase, regional weather, active transition start/target and the non-derivable environmental summaries needed for deterministic reconstruction. Session/Time owns the authoritative world clock and time-scale; Environment stores a reference/time basis and never advances a parallel clock. Survival/Health owns exposure accumulation and health consequences; Agriculture/Husbandry owns crop/animal production or loss; World/Building owns durable local structural changes; Audio owns playback/presentation.

Environment emits a uniquely identified, versioned weather/season transition or consequence event. Each receiving domain validates and commits its own effect once. Environment may retain the source event/application cursor required to prevent duplicate emission, but it does not persist a second exposure, harvest, stock, injury or structural-damage ledger. Restore reconstructs transient particles, fog and wind presentation from authoritative environment state and the current world-time reference. Catch-up processes elapsed time once and does not replay already committed downstream outcomes.

This clarifies existing ownership only; it does not establish an unapproved starting climate/season, change temperature thresholds or authorize a save-schema expansion for MVP 0.1.

## 17. UI, Accessibility, and Player Communication

### 17.1 Information hierarchy
The player should receive environmental information when it supports a decision:
- Current broad weather condition.
- Meaningful temperature/exposure warning.
- Visible changes to route or surface condition.
- Relevant shelter or protection feedback.
- Time-of-day context.
- Forecast information only if that feature is later approved.

Do not require a permanent full-screen weather dashboard or a permanent exposure bar.

### 17.2 Feedback
Use environmental presentation and concise messages:
- Rain/wind/fog visible and audible in the world.
- Character reactions or contextual feedback when exposure becomes meaningful.
- Clear warning at the approved exposure warning threshold.
- Readable indication when a shelter or heat/cooling source is effective.
- Route feedback when a supported condition materially changes travel.

Avoid repeating warnings every frame or flooding the player with status notifications.

### 17.3 Accessibility
- Weather audio must not be the only way to understand a meaningful environmental change.
- Visual effects should include options for intensity where needed.
- Important warnings must remain legible across supported languages and UI scale.
- Weather presentation must not obscure critical threats or navigation.
- Do not encode critical information by color alone.

## 18. Tuning and Validation Plan

All unspecified numeric values are tuning parameters, not canon. Every test should record build/version, world time, region, environment state, player equipment, shelter, and relevant system settings.

### 18.1 Temperature and exposure
- Verify below 5°C, 5–30°C inclusive, and above 30°C boundaries.
- Verify exposure index thresholds at 25, 50, 75, and 90.
- Test clothing, shelter, shade, wind, rain, wetness, and heat/cold sources independently and in combinations.
- Confirm performance penalty and hourly Health damage are applied by the health system exactly once.
- Confirm no permanent HUD bar is required.
- Verify recovery and save/load do not duplicate elapsed exposure.

### 18.2 Weather transitions
- Transition between clear, cloudy, rain, fog, wind, and supported precipitation types.
- Verify transitions are not abrupt unless an authored event permits it.
- Leave and re-enter a region during a transition.
- Save/load during a transition.
- Advance distant regions through time slices.
- Confirm no duplicate event or consequence is applied.

### 18.3 Zombie perception
- Strong wind reduces auditory response but does not eliminate it.
- Dense fog reduces visual detection but leaves hearing unaffected by fog alone.
- Heavy rain reduces visual detection and can mask sound without total sensory shutdown.
- Heat does not slow zombies.
- Cold reduces zombie movement speed without immobilizing them.
- Toxic gas does not damage or slow zombies.
- Dense smoke limits sight but does not block hearing by itself.
- Darkness uses the approved visual perception rules.
- Environmental changes do not grant zombies knowledge of unseen players.

### 18.4 Movement and travel
- Test supported wet, muddy, snowy, and obstructed route conditions.
- Verify the player retains predictable control.
- Verify vehicle behavior remains within the approved handling model.
- Confirm route changes have a cause and are not arbitrary.
- Verify travel is not duplicated or teleported during regional time advancement.

### 18.5 Agriculture and resources
- Test only after the relevant crop/resource rules are separately defined.
- Confirm seasonal eligibility uses the authoritative season/time.
- Confirm no production without valid inputs, labor, capacity, and site conditions.
- Confirm weather does not create or destroy inventory without an owning rule.
- Confirm seasonal preparation is not mandatory or free.

### 18.6 UI and accessibility
- Exposure warning is readable and not excessively repetitive.
- Weather changes can be understood without audio alone.
- Rain/fog effects do not hide essential threats unfairly.
- UI supports localization and Persian RTL.
- Visual effect options do not change underlying gameplay simulation.

### 18.7 Performance
- Measure active local weather and visibility with representative scenes.
- Measure rain/fog presentation separately from gameplay calculations.
- Measure environment updates with multiple local listeners and dependent systems.
- Measure time-sliced updates across several inactive regions.
- Measure save/load and transition reconstruction.
- Profile on the actual target laptop and record frame-time distribution, CPU, memory, and test conditions.

Do not claim the hardware target is met based on design review or editor performance alone.

## 19. Explicit MVP 0.1 Boundary — Unchanged

The approved MVP 0.1 is the small authored connected vertical slice defined in `MVP.md`.

**This document does not add any of the following to MVP 0.1:**
- Full dynamic weather system.
- Seasonal calendar or season transitions.
- Regional weather simulation.
- Full temperature/exposure simulation.
- Rain, snow, fog, wind, storm, or surface-condition gameplay effects.
- Seasonal agriculture or community preparation.
- Weather-driven regional economy or resource access.
- Full environmental persistence or save-schema expansion.
- Advanced environment-driven zombie perception beyond the minimum already required by approved MVP acceptance criteria.

Only the narrowest static or scripted environmental presentation already required by an approved MVP scene may be used. It must not be presented as implementation of the full system.

Any proposed MVP scope change requires a separate review and explicit Product Owner approval.

## 20. Open Design and Engineering Work

The following work is delegated for future full-game production and evidence gathering:
1. Validate the Proposed temperate climate and regional environmental identity in Section 7.7 against the compact fictional city and the Agriculture seasonal roster; do not introduce a real-world location.
2. Preserve the documented calendar/season model and one authoritative world-time sequence; the opening date, season and weather remain narrative choices.
3. Prototype weather transitions and local/regional state representation.
4. Validate the environment snapshot contract and ownership boundaries.
5. Validate temperature/exposure integration against the approved player-health thresholds; do not redefine those thresholds in Environment.
6. Integrate visibility and sound masking with zombie perception.
7. Define supported surface conditions and test movement/vehicle handling.
8. Coordinate crop-specific seasonal and water requirements with the Agriculture design.
9. Define environmental UI, forecast policy and accessibility options.
10. Validate time-sliced regional simulation and persistence.
11. Benchmark active weather presentation and simulation on target hardware.

Escalate to the Product Owner before changing the fictional-city identity, approving an exact starting season/climate/calendar beyond the Proposed GDD model, changing approved temperature thresholds, adding new weather hazards, or expanding MVP 0.1. No real-world city or country needs to be selected.

## 21. Definition of Done

The full-game environment design is ready for implementation planning when:
- Every environmental fact has one authoritative owner.
- Approved temperature boundaries and exposure thresholds are preserved.
- Approved zombie responses to wind, fog, rain, heat, cold, toxic gas, and smoke are represented without contradiction.
- The broad climate profile is Proposed in Section 7.7; opening season, starting date, temperature and initial weather remain narrative choices, not missing climate-design rules.
- Weather transitions are causal, bounded, and persistent.
- Player exposure is calculated by the health system, not duplicated by environment.
- Visibility and sound masking are consumed by the relevant perception systems.
- Movement, vehicles, agriculture, economy, and regional simulation own their respective consequences.
- Active and distant regions remain consistent with authoritative world time.
- Save/load cannot replay environmental consequences or double-advance time.
- UI communicates meaningful conditions without constant micromanagement.
- Performance is measured on target hardware.
- MVP 0.1 remains unchanged.

**Guiding principle: The environment should shape the choices the player makes—not become another full-time job the player has to manage.**
