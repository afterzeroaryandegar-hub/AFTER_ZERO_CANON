# AFTER ZERO — Audio, Music & Sound Design Bible

- Status: **LEGACY OVERVIEW — PROPOSED; NOT AN INDEPENDENT AUTHORITY**
- Detailed controlling specification: `AUDIO_MUSIC_SOUNDscape_BIBLE.md`. If any wording, number or rule differs, the Soundscape Bible controls. This file is retained as a concise historical overview; do not create new requirements from it.
- Authority: approved GDD.md, DECISIONS.md and the UX/UI/accessibility/localization specification.
- Scope: music direction, world ambience, character/zombie/vehicle/weapon sound, spatial behavior, mixing, subtitles/captions, accessibility and audio-content governance.
- Product identity: grounded Stylized Realistic 3D survival experience in one compact fictional city; one primary classic zombie archetype.
- MVP boundary: this document does not expand MVP 0.1. Only audio needed by the approved MVP slice may be produced for that stage.

## 1. Purpose and governing principles

Audio is a primary source of atmosphere, threat readability and emotional identity. It must reinforce what the player can legitimately perceive, not reveal hidden simulation state.

1. **World-first sound:** environmental and physical sounds establish place and consequence.
2. **Causal threat cues:** every audible threat cue comes from a real source and obeys distance, obstruction and environmental attenuation.
3. **Cinematic but restrained score:** music supports emotion and pacing; silence and ambience remain essential.
4. **Readable hierarchy:** important gameplay sounds remain distinguishable from music, ambience and UI.
5. **No audio omniscience:** sound must not reveal an enemy or event the player could not hear under the world rules.
6. **Accessible without cheating:** captions and visual alternatives represent only information the player is entitled to perceive.
7. **Commercially usable content:** every sound, voice, composition and recording must have documented commercial-use rights.

## 2. Audio identity

The overall sound should feel grounded, tense and human. Avoid constant horror stingers, exaggerated monster roars, continuous dramatic music, or generic apocalyptic sound beds.

The contrast between abandoned urban spaces and active survivor communities is central:
- abandoned spaces feel acoustically sparse, exposed and uncertain;
- occupied community spaces contain restrained human activity, practical work sounds and signs of rebuilding;
- danger emerges through credible movement, contact, impact and sound propagation rather than constant musical warning.

## 3. Music direction

### 3.1 Musical identity

The GDD's approved direction is a prominent cinematic score that changes with exploration, danger, narrative and important gameplay moments. The score should have a recognizable AFTER ZERO identity, but it must not run continuously.

Proposed musical language:
- restrained orchestral and textural foundation;
- selective acoustic/electronic elements where they support the scene;
- human-scale motifs for community, memory, loss and rebuilding;
- tension through rhythm, harmony, space and controlled dissonance rather than repeated jump-scare hits;
- silence and exposed ambience are deliberate musical states.

No specific real-world composer, existing soundtrack, franchise imitation, instrument list or licensed melody is mandated.

### 3.2 Adaptive music states

| State | Intended use | Music behavior |
|---|---|---|
| Exploration | Ordinary travel and scavenging | Sparse, low-density motif or no score |
| Tension | Credible danger or uncertain exposure | Gradual texture/rhythm increase; no exact enemy locator |
| Combat | Active encounter | Stronger pulse and urgency; world impacts and threat audio remain clear |
| Safehouse / community | Shelter, planning and human activity | Warmer, restrained motif; never celebratory by default |
| Narrative / legacy | Major authored story or generational moments | Distinct authored theme or controlled silence |
| Silence / aftermath | Loss, exhaustion, isolation or deliberate pacing | Score fades out; ambience and world sound carry the scene |

- State changes use smooth transitions, not abrupt stingers for routine events.
- Proposed transition crossfade: approximately 2–4 seconds, shortened only for a major authored event.
- Music intensity must not disclose exact zombie count, hidden positions, infection state unknown to the player, or unseen world events.
- The same threat must not cause repeated music restarts as the player crosses a boundary.

## 4. World and gameplay sound

### 4.1 Environmental ambience

Use a small set of layered ambient beds and localized sources. The four map areas have distinct but restrained sound character:

| Map area | Ambient identity |
|---|---|
| Residential | Wind through streets, loose household objects, distant domestic traces, occasional structural creaks |
| Central / Commercial | Open urban air, signage and shutters, distant hollow street reflections, sparse civic/commercial remnants |
| Industrial / Services | Metal resonance, loose sheet material, distant mechanical hum only where a real source remains active |
| Outskirts | Wind, vegetation, soil/road movement, birds or other ordinary wildlife where the local environment supports them |

These are sound profiles within the four existing areas, not new districts or additional geography.

Weather and time-of-day alter ambience through a few coherent layers: wind, rain, thunder, wet surfaces, night insects/wildlife where appropriate, and indoor attenuation. Do not create a unique ambient simulation for every building.

### 4.2 Player movement and interaction

- Footsteps vary by broad surface family and movement type.
- Walking and fast movement are more audible than stealth movement.
- Stealth footsteps are substantially quieter, never completely silent.
- Interaction sounds are short and source-specific: doors, containers, pickups, work surfaces and switches.
- Repeated routine interactions must not create excessive sound spam.
- The audio event source is the actual player/world position at the time of the event.

### 4.3 Zombies

The primary zombie sound identity is human-origin, degraded and instinctive:
- low, irregular breathing/groaning and restrained vocalization;
- shuffle, foot drag and contact sounds consistent with slow movement;
- distinct anticipation, attack contact, hit reaction, fall and incapacitation sounds;
- limited variation by damage/capability state, without new zombie archetypes or supernatural vocal powers.

Zombie vocalization is not a permanent proximity detector. It occurs only when the zombie actually produces the sound. No smell, telepathy, global chorus or omniscient audio cue is introduced.

### 4.4 Combat and weapons

- Melee impacts distinguish material and broad weapon role without requiring a unique sound for every item variant.
- Firearms have recognizable report, mechanical handling and reload sounds; sound propagation follows the world hearing model.
- Hit confirmation must not play as if damage occurred before the authoritative hit event.
- Weapon condition changes sound only where the condition has a real audible consequence; do not add random jam sounds to the no-random-jam baseline.
- Bite contact, ordinary impact and blocked contact must be audibly distinguishable where needed for player comprehension.

### 4.5 Vehicles

- Engine start, idle, acceleration, movement, braking, collision and alarm sounds are source-positioned.
- Vehicle class and engine state may alter the sound profile.
- Surface-dependent tire/ground noise uses broad authored categories, not per-surface simulation.
- Vehicle alarms remain a high-salience, long-range stimulus under the GDD's approved rules.
- A stopped engine stops engine-driven sound; attracted zombies may continue investigating the last audible source location under Zombie AI rules.

### 4.6 Human voices and community activity

- Important recurring characters receive distinctive but restrained voice presentation.
- Routine survivors use a bounded set of contextual lines and work/ambient vocalizations; avoid constant repeated chatter.
- Dialogue must preserve speaker identity, intent and localization context.
- Community ambience scales with actual occupancy and activity; never imply people, workers or services that are not present.

## 5. Spatialization, obstruction and sound propagation

- Use positional 3D audio for world sources that need direction or distance.
- Apply coarse distance attenuation and a small set of obstruction categories (open, partial, closed/strong obstruction).
- Closed structures and walls attenuate or block sound according to authored categories; avoid expensive full acoustic ray tracing as a default.
- Indoor reverberation may use a small number of room/space profiles; it must not make every room a bespoke acoustic simulation.
- Rain, wind and other weather may reduce the range/clarity of selected sounds as already defined by Environment and Zombie AI.
- Sound source position is fixed to the event source; it must not follow the player after the event.
- A moving source, such as a vehicle, updates its audible position only through new valid sound events.
- Do not play a sound at a false location to make the player look in the wrong direction.

## 6. Mixing and audio controls

Proposed independent mix groups:
1. Master
2. Music
3. Ambience
4. Effects (movement, weapons, doors, vehicles, weather and infected; internal Combat/Infected sub-buses may be used but are not separate required player sliders)
5. Dialogue / Voices
6. UI

- Each control affects only its intended group; master scales all groups.
- Default mix: all groups at 100% relative to Master; Master starts at 100%.
- Important threat and interaction sounds retain headroom over music.
- Music may duck modestly during critical dialogue or important player-facing cues, but must not erase world sound.
- Avoid sudden extreme peaks; provide a reduced dynamic-range option.
- UI sounds must be distinct from world threat sounds and should not imitate zombie or weapon cues.
- Repeated UI sounds are coalesced or rate-limited.

## 7. Subtitles, captions and accessibility

- Dialogue subtitles are enabled by default.
- Subtitles identify the speaker when known and distinguish dialogue from non-verbal vocalizations.
- Subtitle size and background opacity are independently adjustable through UX settings.
- Optional critical-audio captions describe only relevant, perceivable cues (for example, an audible nearby impact or a clearly audible zombie vocalization).
- Do not caption every ambient sound by default.
- A visual cue for an important sound must respect the same perceptual eligibility as the sound: it cannot reveal a hidden source through walls or beyond audible range.
- Critical information must not rely solely on audio, but accessibility cues must not change stealth or zombie perception.
- Provide separate levels for Music, Ambience, World Effects, Dialogue/Voices and UI, plus Master.
- Reduced dynamic range and vibration/visual cue options follow the UX specification.

## 8. Audio content scope and production rules

Prioritize:
- one coherent ambient bed per map area plus reusable weather/time layers;
- player footsteps for a small set of surface/movement families;
- one bounded zombie vocal/movement/attack set with damage-state variations;
- the five active weapon roles and their meaningful handling/impact sounds;
- the three vehicle archetypes and alarm/engine states;
- essential interaction/UI feedback;
- authored dialogue/score only for high-value narrative moments.

Do not create a unique sound asset for every prop, room, survivor task or cosmetic variant unless it materially improves recognition or narrative value.

All third-party libraries, recordings, performances and music must have clear commercial-use rights and provenance. User-generated or AI-generated audio must also be checked for licensing, rights and platform restrictions before release.

## 9. Audio ownership and persistence

- Gameplay systems emit authoritative sound events; the audio layer renders them and does not create gameplay truth.
- Zombie AI owns hearing eligibility and stimulus interpretation.
- Environment owns weather/ambient context.
- Vehicle owns engine/alarm state.
- Combat owns weapon/action event timing.
- Narrative owns dialogue and authored score triggers.
- UX owns volume preferences, subtitles/captions and visual accessibility presentation.
- Audio playback state is not gameplay save state. Persistent world events are reconstructed from authoritative world state; transient one-shot audio is not replayed on load.

## 10. Validation and acceptance

Review the soundscape in:
- quiet residential exploration;
- central/commercial scavenging;
- industrial/service spaces;
- outskirts and exposed routes;
- indoor and outdoor zombie encounters;
- stealth movement versus ordinary movement;
- firearm use and vehicle alarm events;
- safehouse/community activity;
- major narrative and aftermath moments.

Acceptance checks:
- every important sound has a valid source and correct spatial position;
- distance/obstruction/weather do not contradict the Zombie AI hearing model;
- stealth is quieter but not silent;
- music does not reveal hidden threats or mask critical world cues;
- UI sounds cannot be confused with threat sounds;
- subtitles/captions are accurate and do not reveal imperceptible sources;
- mix controls affect the intended groups and persist as user preferences;
- all content has documented commercial-use rights.

## 11. Explicitly open production details

The following remain production choices, not missing product rules:
- final score composition, themes, instrumentation and composer/performer selection;
- final asset count, recording method, voice cast and localization recordings;
- exact loudness targets, compression/limiter settings and mastering format;
- exact reverb profiles and per-source attenuation curves;
- final middleware/toolchain and import settings.

These details must preserve the design rules above and must not expand the world, add new zombie senses or change gameplay perception.
