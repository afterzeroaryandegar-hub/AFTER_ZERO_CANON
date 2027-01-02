#!/usr/bin/env python3
"""Read-only inventory check for Markdown links and numbered-section references.

Run from any directory:
    python validate_gdd_section_endpoints.py [repository-root]

This is a discovery/consistency aid for the GDD documentation package. It does
not replace semantic owner review and does not validate game/runtime behavior.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

HEADING_RE = re.compile(r"^#{1,6}\s+(.*)$")
NUMBERED_HEADING_RE = re.compile(r"^(\d+(?:\.\d+)*)\b")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
REF_LINK_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)")
EXPLICIT_SECTION_RE = re.compile(
    r"(?P<file>[A-Za-z0-9_.-]+\.md)`?(?:\s*[—–:-]\s*)?\s*§{1,2}\s*"
    r"(?P<refs>\d+(?:\.\d+)*(?:\s*[–-]\s*\d+(?:\.\d+)*)?"
    r"(?:\s*,\s*\d+(?:\.\d+)*(?:\s*[–-]\s*\d+(?:\.\d+)*)?)*)",
    re.IGNORECASE,
)
STEM_SECTION_RE = re.compile(
    r"(?P<stem>[A-Z][A-Z0-9_]{2,})\s+§{1,2}\s*"
    r"(?P<refs>\d+(?:\.\d+)*(?:\s*[–-]\s*\d+(?:\.\d+)*)?"
    r"(?:\s*,\s*\d+(?:\.\d+)*(?:\s*[–-]\s*\d+(?:\.\d+)*)?)*)"
)
ALIAS_SECTION_RE = re.compile(
    r"(?P<alias>Full Game Design Completion Audit|Progress/Recovery|"
    r"Content Identity(?: and Reference)? Contract|Identity Contract|"
    r"Item Catalog|Crafting(?:/Construction)?|Building Catalog|"
    r"Building/Level Design|World District|Faction Dossiers|Character Bible|"
    r"Dialogue(?: Conversation)? Bible|Soundscape Bible|Audio Bible|"
    r"UX/UI(?: Spec)?|Technical Architecture|MVP Acceptance Traceability|"
    r"QA Strategy|QA|Completion Audit|Portal Audit|Documentation Review(?: and Production Order)?|MVP Vertical Slice(?: Level Design Brief)?|" 
    r"Ownership Matrix|Economy|Vehicle|Agriculture|Main Narrative(?: Outline)?|"
    r"Main Quest Catalog|Side Quest(?:/Dynamic Events)? Catalog|"
    r"Full Game Content Roster|Roster Register|Specialist Document Register|"
    r"Specialist Register|Open Questions|P0 Execution Plan|GDD|W7|Matrix|"
    r"Save/Load|Persistence|Art/Visual Production Bible|Art Bible|"
    r"Zombie AI|Combat|Actor[- ]Profile(?: Contract)?|Actor Movement(?: Contract)?|Actor Contract|" 
    r"Survival/Health|Survival|Building Access|World Environment|Environment|"
    r"Faction Simulation|Progression|Timeline/Truth Ledger|Narrative Content Bible|"
    r"UX|Construction|Actor|Community(?: Simulation)?|Regional Simulation|World Simulation|"
    r"Narrative & Content Bible|Player Survival|Player Progression|World Timeline|Art|Audio)",
    re.IGNORECASE,
)
SECTION_AFTER_ALIAS_RE = re.compile(
    r"\s+§{1,2}\s*(\d+(?:\.\d+)*(?:\s*[–-]\s*\d+(?:\.\d+)*)?"
    r"(?:\s*,\s*\d+(?:\.\d+)*(?:\s*[–-]\s*\d+(?:\.\d+)*)?)*)"
)
REF_TOKEN_RE = re.compile(r"(\d+(?:\.\d+)*)(?:\s*[–-]\s*(\d+(?:\.\d+)*))?")

ALIASES = {
    "full game design completion audit": "FULL_GAME_DESIGN_COMPLETION_AUDIT.md",
    "progress/recovery": "FULL_GAME_DESIGN_PROGRESS_AND_RECOVERY.md",
    "content identity contract": "CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md",
    "content identity and reference contract": "CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md",
    "identity contract": "CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md",
    "item catalog": "ITEM_RESOURCE_CONTENT_CATALOG.md",
    "crafting": "CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md",
    "crafting/construction": "CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md",
    "building catalog": "BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md",
    "building/level design": "BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md",
    "world district": "WORLD_DISTRICT_BIBLE.md",
    "faction dossiers": "FACTION_DOSSIERS.md",
    "character bible": "CHARACTER_BIBLE.md",
    "dialogue bible": "DIALOGUE_CONVERSATION_BIBLE.md",
    "dialogue conversation bible": "DIALOGUE_CONVERSATION_BIBLE.md",
    "soundscape bible": "AUDIO_MUSIC_SOUNDscape_BIBLE.md",
    "audio bible": "AUDIO_MUSIC_SOUNDscape_BIBLE.md",
    "ux/ui": "UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md",
    "ux/ui spec": "UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md",
    "technical architecture": "TECHNICAL_ARCHITECTURE.md",
    "mvp acceptance traceability": "MVP_ACCEPTANCE_TEST_TRACEABILITY.md",
    "qa strategy": "QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md",
    "qa": "QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md",
    "economy": "ECONOMY_TRADE_RESOURCE_DISTRIBUTION_DESIGN.md",
    "vehicle": "VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md",
    "agriculture": "AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md",
    "main narrative": "MAIN_NARRATIVE_OUTLINE.md",
    "main narrative outline": "MAIN_NARRATIVE_OUTLINE.md",
    "main quest catalog": "MAIN_QUEST_CATALOG.md",
    "side quest catalog": "SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md",
    "side quest/dynamic events catalog": "SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md",
    "full game content roster": "FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md",
    "roster register": "FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md",
    "specialist document register": "SPECIALIST_DOCUMENT_REGISTER_AND_CONSISTENCY_REVIEW.md",
    "specialist register": "SPECIALIST_DOCUMENT_REGISTER_AND_CONSISTENCY_REVIEW.md",
    "open questions": "OPEN_QUESTIONS.md",
    "p0 execution plan": "P0_EXECUTION_PLAN.md",
    "gdd": "GDD.md",
    "w7": "W7_WHOLE_DESIGN_INTEGRATION_REVIEW.md",
    "matrix": "CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md",
    "save/load": "SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md",
    "persistence": "SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md",
    "art/visual production bible": "ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md",
    "art bible": "ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md",
    "zombie ai": "ZOMBIE_AI_PERCEPTION_BEHAVIOR_SYSTEM_DESIGN.md",
    "combat": "COMBAT_WEAPONS_DAMAGE_SYSTEM_DESIGN.md",
    "mvp": "MVP.md",
    "decisions": "DECISIONS.md",
    "actor profile": "ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md",
    "actor profile contract": "ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md",
    "actor-profile contract": "ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md",
    "actor movement": "ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md",
    "actor movement contract": "ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md",
    "actor contract": "ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md",
    "survival": "PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md",
    "survival/health": "PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md",
    "building access": "BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md",
    "world environment": "WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md",
    "environment": "WORLD_ENVIRONMENT_WEATHER_SEASONAL_SYSTEM_DESIGN.md",
    "faction simulation": "FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md",
    "progression": "PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md",
    "timeline/truth ledger": "WORLD_TIMELINE_TRUTH_LEDGER.md",
    "narrative content bible": "NARRATIVE_CONTENT_BIBLE.md",
    "ux": "UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md",
    "construction": "CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md",
    "completion audit": "FULL_GAME_DESIGN_COMPLETION_AUDIT.md",
    "portal audit": "BUILDING_PORTAL_ACCESS_EGRESS_PERSISTENCE_AUDIT.md",
    "actor": "ACTOR_MOVEMENT_COLLISION_CAMERA_PROFILE_CONTRACT.md",
    "documentation review": "DOCUMENTATION_REVIEW_AND_PRODUCTION_ORDER.md",
    "documentation review and production order": "DOCUMENTATION_REVIEW_AND_PRODUCTION_ORDER.md",
    "mvp vertical slice": "MVP_VERTICAL_SLICE_LEVEL_DESIGN_BRIEF.md",
    "mvp vertical slice level design brief": "MVP_VERTICAL_SLICE_LEVEL_DESIGN_BRIEF.md",
    "ownership matrix": "CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md",
    "world simulation": "WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md",
    "community": "FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md",
    "community simulation": "FACTION_SIMULATION_COMMUNITY_MANAGEMENT_DESIGN.md",
    "regional simulation": "WORLD_SIMULATION_REGIONAL_ACTIVITY_DESIGN.md",
    "narrative & content bible": "NARRATIVE_CONTENT_BIBLE.md",
    "player survival": "PLAYER_SURVIVAL_HEALTH_MEDICAL_SYSTEM_DESIGN.md",
    "player progression": "PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md",
    "world timeline": "WORLD_TIMELINE_TRUTH_LEDGER.md",
    "art": "ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md",
    "audio": "AUDIO_MUSIC_SOUNDscape_BIBLE.md",
}

def github_slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"[*_~]", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return re.sub(r"\s+", "-", text)

def load_headings(text: str) -> tuple[set[str], set[str]]:
    numbered: set[str] = set()
    anchors: set[str] = set()
    counts: Counter[str] = Counter()
    for line in text.splitlines():
        match = HEADING_RE.match(line)
        if not match:
            continue
        heading = match.group(1).strip()
        number = NUMBERED_HEADING_RE.match(heading)
        if number:
            numbered.add(number.group(1))
        slug = github_slug(heading)
        suffix = counts[slug]
        counts[slug] += 1
        anchors.add(slug if suffix == 0 else f"{slug}-{suffix}")
        custom = re.search(r"\{#([^}]+)\}\s*$", heading)
        if custom:
            anchors.add(custom.group(1))
    anchors.update(re.findall(r"<a\s+(?:id|name)=[\"']([^\"']+)[\"']", text, re.IGNORECASE))
    return numbered, anchors

def expand_refs(expression: str) -> list[str]:
    refs: list[str] = []
    for match in REF_TOKEN_RE.finditer(expression):
        start, end = match.group(1), match.group(2)
        refs.append(start)
        if end:
            a = start.split(".")
            b = end.split(".")
            if len(a) == len(b) and a[:-1] == b[:-1]:
                first, last = int(a[-1]), int(b[-1])
                if 0 <= last - first <= 100:
                    refs.extend([".".join(a[:-1] + [str(n)]) for n in range(first + 1, last)])
            elif len(a) == len(b) == 1:
                first, last = int(a[0]), int(b[0])
                if 0 <= last - first <= 100:
                    refs.extend(str(n) for n in range(first + 1, last))
            refs.append(end)
    return refs

def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    files = sorted(root.glob("*.md"))
    if not files:
        print("ERROR: no root Markdown files found")
        return 2

    content = {p.name: p.read_text(encoding="utf-8") for p in files}
    headings = {name: load_headings(text) for name, text in content.items()}
    casefold_names = {name.casefold(): name for name in content}

    broken_links: list[str] = []
    link_count = 0
    for source, text in content.items():
        destinations = [m.group(1) for m in LINK_RE.finditer(text)]
        destinations.extend(m.group(1) for m in REF_LINK_RE.finditer(text))
        for raw in destinations:
            target = raw.strip().split()[0].strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:", "data:")):
                continue
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            path_part = unquote(parsed.path)
            anchor = unquote(parsed.fragment)
            if not path_part:
                target_name = source
            else:
                resolved = (root / path_part).resolve()
                try:
                    resolved.relative_to(root)
                except ValueError:
                    broken_links.append(f"{source}: link escapes repository root: {raw}")
                    continue
                if not resolved.exists() or not resolved.is_file():
                    broken_links.append(f"{source}: missing local link target: {raw}")
                    continue
                target_name = casefold_names.get(resolved.name.casefold(), resolved.name)
            link_count += 1
            if anchor and target_name in headings and anchor not in headings[target_name][1]:
                broken_links.append(f"{source}: missing anchor #{anchor} in {target_name}")

    invalid_sections: list[str] = []
    ambiguous_sections: list[str] = []
    ambiguous_by_file: Counter[str] = Counter()
    ambiguous_examples: dict[str, list[str]] = {}
    explicit_count = 0
    alias_count = 0

    def validate(target: str, expression: str, source: str, line_no: int, kind: str) -> None:
        nonlocal explicit_count, alias_count
        actual = casefold_names.get(target.casefold())
        if kind == "explicit":
            explicit_count += 1
        else:
            alias_count += 1
        if actual is None:
            invalid_sections.append(f"{source}:{line_no}: missing section target file {target}")
            return
        available = headings[actual][0]
        for ref in expand_refs(expression):
            if ref not in available:
                invalid_sections.append(f"{source}:{line_no}: {actual} has no numbered heading §{ref}")

    for source, text in content.items():
        for line_no, line in enumerate(text.splitlines(), 1):
            consumed: list[tuple[int, int]] = []
            for match in EXPLICIT_SECTION_RE.finditer(line):
                target = casefold_names.get(match.group("file").casefold(), match.group("file"))
                validate(target, match.group("refs"), source, line_no, "explicit")
                consumed.append(match.span())

            for stem_match in STEM_SECTION_RE.finditer(line):
                if any(stem_match.start() < end and stem_match.end() > start for start, end in consumed):
                    continue
                stem = stem_match.group("stem").casefold()
                exact_candidates = [
                    name for name in content
                    if Path(name).stem.casefold() == stem
                ]
                candidates = exact_candidates or [
                    name for name in content
                    if Path(name).stem.casefold().startswith(stem + "_")
                ]
                if len(candidates) == 1:
                    validate(candidates[0], stem_match.group("refs"), source, line_no, "explicit")
                    consumed.append(stem_match.span())
                elif len(candidates) > 1:
                    ambiguous_sections.append(f"{source}:{line_no}: ambiguous filename stem {stem_match.group('stem')}")
                    ambiguous_by_file[source] += 1
                    examples = ambiguous_examples.setdefault(source, [])
                    if len(examples) < 5:
                        examples.append(f"{line_no}: {line.strip()[:150]}")
                    consumed.append(stem_match.span())

            for alias_match in ALIAS_SECTION_RE.finditer(line):
                section_match = SECTION_AFTER_ALIAS_RE.match(line, alias_match.end())
                if not section_match:
                    continue
                if any(alias_match.start() < end and section_match.end() > start for start, end in consumed):
                    continue
                alias = alias_match.group("alias").casefold()
                target = ALIASES.get(alias)
                if target:
                    validate(target, section_match.group(1), source, line_no, "alias")
                else:
                    ambiguous_sections.append(f"{source}:{line_no}: {alias_match.group('alias')}")
                    ambiguous_by_file[source] += 1
                    examples = ambiguous_examples.setdefault(source, [])
                    if len(examples) < 5:
                        examples.append(f"{line_no}: {line.strip()[:150]}")

            # Bare §n expressions without an explicit filename/known alias are
            # intentionally reported as ambiguous, not failed automatically.
            bare = list(re.finditer(r"§{1,2}\s*\d+(?:\.\d+)*(?:\s*[–-]\s*\d+(?:\.\d+)*)?", line))
            if bare and not consumed and not ALIAS_SECTION_RE.search(line):
                local_sections = headings[source][0]
                bare_refs = [
                    ref for match in bare
                    for ref in expand_refs(match.group(0).lstrip("§"))
                ]
                if bare_refs and all(ref in local_sections for ref in bare_refs):
                    # Conservative same-document inference: every referenced
                    # number must be an actual heading in this source file.
                    self_inferred_count += len(bare)
                else:
                    ambiguous_sections.append(f"{source}:{line_no}: {line.strip()[:180]}")
                    ambiguous_by_file[source] += 1
                    examples = ambiguous_examples.setdefault(source, [])
                    if len(examples) < 5:
                        examples.append(f"{line_no}: {line.strip()[:150]}")

    print("AFTER ZERO Markdown section/link endpoint scan")
    print(f"  root Markdown files: {len(files)}")
    print(f"  local Markdown links checked: {link_count}")
    print(f"  explicit filename-section references checked: {explicit_count}")
    print(f"  known-alias section references checked: {alias_count}")\n    print(f"  same-document section references inferred from existing headings: {self_inferred_count}")
    print(f"  implicit/ambiguous section references requiring semantic review: {len(ambiguous_sections)}")
    print("  ambiguous references by source file (top 20):")
    for name, count in ambiguous_by_file.most_common(20):
        print(f"    {name}: {count}")
        for example in ambiguous_examples.get(name, []):
            print(f"      REVIEW-EXAMPLE: {example}")
    print(f"  broken local links/anchors: {len(broken_links)}")
    print(f"  invalid explicit/alias section endpoints: {len(invalid_sections)}")

    for issue in broken_links[:100]:
        print(f"LINK ERROR: {issue}")
    for issue in invalid_sections[:200]:
        print(f"SECTION ERROR: {issue}")
    for issue in ambiguous_sections[:100]:
        print(f"REVIEW: {issue}")
    if len(broken_links) > 100 or len(invalid_sections) > 200 or len(ambiguous_sections) > 100:
        print("NOTE: additional findings omitted from this console summary; rerun locally or inspect the full job log.")

    if broken_links or invalid_sections:
        print("FAIL — broken local links/anchors or invalid explicit section endpoints found.")
        return 1
    if ambiguous_sections:
        print("PARTIAL — explicit endpoints and local links resolve; implicit references still require semantic owner review.")
    else:
        print("PASS — all discovered local links and explicit/known-alias section endpoints resolve.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
