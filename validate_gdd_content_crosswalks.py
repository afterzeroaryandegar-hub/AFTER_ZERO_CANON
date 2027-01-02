#!/usr/bin/env python3
"""Focused static consistency checks for AFTER ZERO's proposed content crosswalks.

Run from any directory:
    python validate_gdd_content_crosswalks.py [repository-root]

This validates selected Markdown registries only. It does not validate game runtime,
balance, geometry, assets/licensing, localization completeness, save compatibility,
or Product Owner approval.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path


FILES = {
    "buildings": "BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md",
    "crafting": "CRAFTING_CONSTRUCTION_EQUIPMENT_PROGRESSION_DESIGN.md",
    "items": "ITEM_RESOURCE_CONTENT_CATALOG.md",
    "factions": "FACTION_DOSSIERS.md",
    "characters": "CHARACTER_BIBLE.md",
    "vehicles": "VEHICLE_DRIVING_TRANSPORTATION_SYSTEM_DESIGN.md",
    "agriculture": "AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md",
    "narrative": "MAIN_NARRATIVE_OUTLINE.md",
    "quests": "MAIN_QUEST_CATALOG.md",
    "events": "SIDE_QUEST_DYNAMIC_EVENTS_CATALOG.md",
    "world": "WORLD_DISTRICT_BIBLE.md",
    "roster": "FULL_GAME_CONTENT_ROSTER_AND_REFERENCE_REGISTER.md",
    "identity": "CONTENT_IDENTITY_AND_REFERENCE_CONTRACT.md",
    "timeline": "WORLD_TIMELINE_TRUTH_LEDGER.md",
    "art": "ART_VISUAL_ANIMATION_PRODUCTION_BIBLE.md",
    "dialogue": "DIALOGUE_CONVERSATION_BIBLE.md",
    "technical": "TECHNICAL_ARCHITECTURE.md",
    "qa": "QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md",
}
ITEM_EXPORT_FILE = "item_catalog_full_game_v1.proposed.json"
RECIPE_EXPORT_FILE = "recipe_catalog_full_game_v1.proposed.json"
MODULE_EXPORT_FILE = "construction_module_catalog_full_game_v1.proposed.json"
BUILDING_GRAPH_EXPORT_FILE = "building_graph_and_module_anchor_catalog_full_game_v1.proposed.json"


def section(text: str, start: str, end: str | None = None) -> str:
    if start not in text:
        raise ValueError(f"missing section heading: {start}")
    tail = text.split(start, 1)[1]
    if end is not None:
        if end not in tail:
            raise ValueError(f"missing end heading after {start}: {end}")
        tail = tail.split(end, 1)[0]
    return tail


def table_rows(text: str) -> list[list[str]]:
    rows: list[list[str]] = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|") or line.count("|") < 2:
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if not cells or all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells):
            continue
        rows.append(cells)
    return rows


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    docs = {key: (root / name).read_text(encoding="utf-8") for key, name in FILES.items()}
    export_data = json.loads((root / ITEM_EXPORT_FILE).read_text(encoding="utf-8"))
    recipe_export_data = json.loads((root / RECIPE_EXPORT_FILE).read_text(encoding="utf-8"))
    module_export_data = json.loads((root / MODULE_EXPORT_FILE).read_text(encoding="utf-8"))
    building_graph_export_data = json.loads((root / BUILDING_GRAPH_EXPORT_FILE).read_text(encoding="utf-8"))
    errors: list[str] = []

    building_doc = docs["buildings"]
    craft_doc = docs["crafting"]
    item_doc = docs["items"]

    # Domain-owned stable-ID roster checks. Mentions are counted only within
    # each authoritative owner document; the consolidated roster separates
    # active definitions from merged/retired aliases.
    def id_set(pattern: str, text: str) -> set[str]:
        return set(re.findall(pattern, text))

    faction_ids = id_set(r"\bFAC_[A-Z]+_\d+\b", docs["factions"])
    expected_factions = {
        "FAC_COMM_001", "FAC_LOG_002", "FAC_WORK_004",
        "FAC_MED_003", "FAC_SEC_005", "FAC_FIELD_006",
    }
    if faction_ids != expected_factions:
        errors.append(f"faction/legacy trace ID roster mismatch: {sorted(faction_ids)}")

    character_ids = id_set(r"\bCHR_NPC_\d+\b", docs["characters"])
    if len(character_ids) != 7 or character_ids != {f"CHR_NPC_{i:03d}" for i in range(1, 8)}:
        errors.append(f"expected CHR_NPC_001..007; found {sorted(character_ids)}")

    vehicle_ids = id_set(r"\bVEH_[A-Z]+_\d+\b", docs["vehicles"])
    if vehicle_ids != {"VEH_PASS_01", "VEH_UTIL_01", "VEH_CARGO_01"}:
        errors.append(f"vehicle archetype ID roster mismatch: {sorted(vehicle_ids)}")

    crop_ids = id_set(r"\bCROP_[A-Z0-9_]+\b", docs["agriculture"])
    animal_ids = id_set(r"\bANM_[A-Z0-9_]+\b", docs["agriculture"])
    if crop_ids != {"CROP_POTATO", "CROP_BEAN", "CROP_CABBAGE", "CROP_TOMATO"}:
        errors.append(f"crop archetype ID roster mismatch: {sorted(crop_ids)}")
    if animal_ids != {"ANM_POULTRY", "ANM_GOAT"}:
        errors.append(f"animal-group archetype ID roster mismatch: {sorted(animal_ids)}")

    main_quest_ids = id_set(r"\bMQ-\d{2}\b", docs["quests"])
    if main_quest_ids != {f"MQ-{i:02d}" for i in range(1, 17)}:
        errors.append(f"main quest ID roster mismatch: {sorted(main_quest_ids)}")
    main_thread_ids = id_set(r"\bMN-\d{2}\b", docs["narrative"])
    ending_ids = id_set(r"\bEND-[A-D]\b", docs["narrative"])
    if main_thread_ids != {f"MN-{i:02d}" for i in range(1, 9)} or ending_ids != {f"END-{x}" for x in "ABCD"}:
        errors.append(f"narrative thread/ending ID roster mismatch: threads={sorted(main_thread_ids)}, endings={sorted(ending_ids)}")
    scenario_ids = id_set(r"\bS0[1-3]\b", docs["world"])
    if scenario_ids != {"S01", "S02", "S03"}:
        errors.append(f"starting scenario ID roster mismatch: {sorted(scenario_ids)}")

    required_identity_families = ("FAC_*", "CHR_NPC_*", "VEH_*", "CROP_*", "ANM_*", "RCP_*", "MQ-*", "SQ-*", "DE-*", "MN-*", "END-*", "building.graph.*", "construction.module.repair.def.*", "item.*", "CONV_*", "NODE_*", "LINE_*", "CHOICE_*", "INFO_*", "MEM_*", "RUMOR_*", "T-*", "TR-*", "art.*", "D-*", "TA-*", "MVP-AT-*", "QA-FT-*")
    missing_identity_families = [family for family in required_identity_families if family not in docs["identity"]]
    if missing_identity_families:
        errors.append(f"identity contract missing domain ID family entries: {missing_identity_families}")

    timeline_period_ids = id_set(r"\bT-\d{2}\b", docs["timeline"])
    truth_record_ids = id_set(r"\bTR-\d{3}\b", docs["timeline"])
    if timeline_period_ids != {f"T-{i:02d}" for i in range(0, 7)}:
        errors.append(f"timeline period/event ID roster mismatch: {sorted(timeline_period_ids)}")
    if truth_record_ids != {f"TR-{i:03d}" for i in range(1, 16)}:
        errors.append(f"truth-record ID roster mismatch: {sorted(truth_record_ids)}")

    asset_ids = id_set(r"\bart\.[a-z0-9_.-]+\b", docs["art"])
    if len(asset_ids) != 20:
        errors.append(f"expected 20 unique proposed art asset IDs; found {len(asset_ids)}")
    architecture_trace_ids = id_set(r"\bTA-\d{3}\b", docs["technical"])
    if architecture_trace_ids != {f"TA-{i:03d}" for i in range(1, 11)}:
        errors.append(f"technical architecture trace ID roster mismatch: {sorted(architecture_trace_ids)}")
    mvp_test_ids = id_set(r"\bMVP-AT-\d{2}\b", docs["qa"])
    qa_full_test_ids = id_set(r"\bQA-FT-[A-Z0-9-]+\b", docs["qa"])
    if mvp_test_ids != {f"MVP-AT-{i:02d}" for i in range(1, 11)}:
        errors.append(f"MVP acceptance test ID roster mismatch: {sorted(mvp_test_ids)}")
    if len(qa_full_test_ids) != 10:
        errors.append(f"expected 10 proposed full-product QA test IDs; found {len(qa_full_test_ids)}")

    all_sq_ids = id_set(r"\bSQ-\d{3}\b", docs["events"])
    merged_sq_section = section(docs["roster"], "### 3.1 Side-quest aliases", "### 3.2 Dynamic-event aliases")
    merged_sq_ids = set(re.findall(r"(?m)^- (SQ-\d{3})\s*→", merged_sq_section))
    retained_sq_ids = all_sq_ids - merged_sq_ids
    all_de_ids = id_set(r"\bDE-\d{3}\b", docs["events"])
    all_de_ids.discard("DE-000")  # sample-only sentinel, not an active or alias definition
    merged_de_section = section(docs["roster"], "### 3.2 Dynamic-event aliases", "### 3.3 Building candidate disposition")
    merged_de_ids = set(re.findall(r"(?m)^- (DE-\d{3})\b", merged_de_section))
    active_de_ids = all_de_ids - merged_de_ids
    if retained_sq_ids != {"SQ-002", "SQ-004", "SQ-009", "SQ-015", "SQ-016"}:
        errors.append(f"retained side-quest roster mismatch: {sorted(retained_sq_ids)}")
    if len(all_sq_ids) != 16 or len(merged_sq_ids) != 11:
        errors.append(f"side-quest active/alias source counts mismatch: all={len(all_sq_ids)}, aliases={len(merged_sq_ids)}")
    if active_de_ids != {"DE-001", "DE-002", "DE-003", "DE-004", "DE-005", "DE-006", "DE-007", "DE-008", "DE-010", "DE-011", "DE-012", "DE-014", "DE-016"}:
        errors.append(f"active dynamic-event roster mismatch: {sorted(active_de_ids)}")
    if len(all_de_ids) != 16 or len(merged_de_ids) != 3:
        errors.append(f"dynamic-event active/alias source counts mismatch: all={len(all_de_ids)}, aliases={len(merged_de_ids)}")
    if "SQ-005 شناسهٔ قدیمیِ ادغام‌شده" not in docs["characters"] or "نباید به‌عنوان مأموریت مستقل فعال یا شمارش شود" not in docs["characters"]:
        errors.append("Character Bible SQ-005 reference is not explicitly marked as a merged alias")

    building_profiles = section(
        building_doc,
        "### 18.10 Proposed per-archetype blockout and capacity profiles",
        "**Shared definition fields for every row**",
    )
    graph_templates = section(
        building_doc,
        "### 18.11 Proposed semantic room/portal graph templates",
        "### 18.12 Construction-module anchor-to-room-graph binding",
    )
    binding_matrix = section(
        building_doc,
        "### 18.12 Construction-module anchor-to-room-graph binding",
        "**Resolver binding requirements**",
    )

    building_ids = [row[0] for row in table_rows(building_profiles) if row and row[0].startswith("building.def.")]
    graph_rows = [row for row in table_rows(graph_templates) if row and row[0].startswith("building.def.")]
    graph_building_ids = [row[0] for row in graph_rows]
    graph_ids = [row[1] for row in graph_rows if len(row) > 1 and row[1].startswith("building.graph.")]
    graph_id_set = set(graph_ids)
    binding_rows = [row for row in table_rows(binding_matrix) if row and row[0].startswith("construction.module.def.")]
    binding_module_ids = [row[0] for row in binding_rows]
    binding_graph_ids = set(re.findall(r"\bbuilding\.graph\.[a-z_.]+\.v1\b", binding_matrix))

    if len(building_ids) != 18 or len(set(building_ids)) != 18:
        errors.append(f"expected 18 unique active building profile rows; found {len(building_ids)}")
    if len(graph_building_ids) != 18 or len(set(graph_building_ids)) != 18:
        errors.append(f"expected 18 unique building graph rows; found {len(graph_building_ids)}")
    if len(graph_ids) != 18 or len(graph_id_set) != 18:
        errors.append(f"expected 18 unique graph definition IDs; found {len(graph_ids)}")
    if set(building_ids) != set(graph_building_ids):
        errors.append(f"building/graph roster mismatch: missing={sorted(set(building_ids)-set(graph_building_ids))}, extra={sorted(set(graph_building_ids)-set(building_ids))}")
    if not binding_graph_ids.issubset(graph_id_set):
        errors.append(f"module binding references unknown graph IDs: {sorted(binding_graph_ids-graph_id_set)}")

    room_grammar = section(building_doc, "## 7. Candidate interior and room archetypes", "## 8. Landmark and POI catalog")
    known_rooms = set(re.findall(r"room\.[a-z.]+", room_grammar))
    used_rooms = set(re.findall(r"room\.[a-z.]+", graph_templates))
    if not used_rooms.issubset(known_rooms):
        errors.append(f"graph templates reference unknown room archetypes: {sorted(used_rooms-known_rooms)}")

    landmark_section = section(building_doc, "### 8.1 Landmark roles", "### 8.2 POI roles")
    poi_section = section(building_doc, "### 8.2 POI roles — Proposed definition roster", "### 8.2.1 Landmark/POI identity and placement boundary")
    landmark_ids = id_set(r"landmark\.def\.[a-z.]+", landmark_section)
    poi_ids = id_set(r"poi\.def\.[a-z_.]+", poi_section)
    if len(known_rooms) != 23:
        errors.append(f"expected 23 semantic room archetypes; found {len(known_rooms)}")
    if len(landmark_ids) != 9:
        errors.append(f"expected 9 landmark definition IDs; found {len(landmark_ids)}")
    if len(poi_ids) != 10:
        errors.append(f"expected 10 POI definition IDs; found {len(poi_ids)}")

    graph_export_records = building_graph_export_data.get("graphs", [])
    graph_export_building_ids = [record.get("building_definition_id") for record in graph_export_records]
    graph_export_ids = [record.get("graph_id") for record in graph_export_records]
    source_graph_rows = {row[0]: row for row in graph_rows if len(row) >= 5}
    if building_graph_export_data.get("schema_id") != "building_graph_and_module_anchor_catalog.full_game.v1" or len(graph_export_records) != 18:
        errors.append("building graph JSON export must declare the expected schema and exactly 18 graphs")
    if len(set(graph_export_building_ids)) != 18 or set(graph_export_building_ids) != set(building_ids):
        errors.append("building graph JSON building IDs do not exactly match the 18-building roster")
    if len(set(graph_export_ids)) != 18 or set(graph_export_ids) != graph_id_set:
        errors.append("building graph JSON graph IDs do not exactly match the 18 source graph IDs")
    graph_export_by_building = {record.get("building_definition_id"): record for record in graph_export_records}
    for record in graph_export_records:
        building_id = record.get("building_definition_id", "<missing>")
        source_row = source_graph_rows.get(building_id, [])
        if record.get("graph_version") != 1 or record.get("status") != "PROPOSED":
            errors.append(f"building graph JSON version/status mismatch: {building_id}")
        if not record.get("graph_id", "").endswith(f".v{record.get('graph_version')}"):
            errors.append(f"building graph JSON ID/version suffix mismatch: {building_id}")
        if len(source_row) < 5 or record.get("graph_id") != source_row[1]:
            errors.append(f"building graph JSON source identity mismatch: {building_id}")
        source_expressions = record.get("source_expressions", {})
        if len(source_row) >= 4 and (source_expressions.get("nodes") != source_row[2] or source_expressions.get("portal_edges") != source_row[3]):
            errors.append(f"building graph JSON source expression mismatch: {building_id}")
        nodes = record.get("nodes", [])
        edges = record.get("portal_edges", [])
        node_keys = {node.get("local_key") for node in nodes}
        qualified_node_keys = {node.get("qualified_local_key_expression") for node in nodes}
        if not nodes or not edges or len(node_keys) != len(nodes):
            errors.append(f"building graph JSON has empty or duplicate nodes/edges: {building_id}")
        for node in nodes:
            room_id = node.get("room_archetype")
            if room_id and room_id not in known_rooms:
                errors.append(f"building graph JSON references unknown room archetype: {building_id}/{room_id}")
        for edge in edges:
            for endpoint in (edge.get("from_endpoint_expression"), edge.get("to_endpoint_expression")):
                if endpoint != "exterior" and endpoint not in node_keys and endpoint not in qualified_node_keys:
                    errors.append(f"building graph JSON has unresolved portal endpoint: {building_id}/{edge.get('local_portal_key')}/{endpoint}")


    module_roster = section(
        craft_doc,
        "### 11.2.2 Bounded functional construction-module roster",
        "### 11.2.3 Construction identity and placement limits",
    )
    active_modules = sorted(set(re.findall(r"construction\.module\.def\.[a-z_.]+", module_roster)))
    repair_profiles = section(
        craft_doc,
        "### 11.2.10 Module-specific diagnosed repair profiles",
        "### 11.3 Site suitability",
    )
    repair_rows = [row for row in table_rows(repair_profiles) if row and row[0].startswith("construction.module.def.")]
    repair_module_ids = [row[0] for row in repair_rows]
    repair_profile_ids = re.findall(r"construction\.module\.repair\.def\.[a-z_.]+\.v1", repair_profiles)
    fault_ids = re.findall(r"fault\.module\.[a-z_.]+", repair_profiles)
    if len(repair_profile_ids) != 12 or len(set(repair_profile_ids)) != 12:
        errors.append(f"expected 12 unique versioned module repair-profile IDs; found {len(repair_profile_ids)}")
    if len(fault_ids) != len(set(fault_ids)):
        errors.append("module repair fault IDs are not unique")
    if len(active_modules) != 12:
        errors.append(f"expected 12 active module definitions; found {len(active_modules)}")
    if len(repair_module_ids) != 12 or len(set(repair_module_ids)) != 12:
        errors.append(f"expected exactly one repair profile for each of 12 modules; found {len(repair_module_ids)} rows")
    if set(active_modules) != set(repair_module_ids):
        errors.append(f"module/repair profile mismatch: missing={sorted(set(active_modules)-set(repair_module_ids))}, extra={sorted(set(repair_module_ids)-set(active_modules))}")
    if set(active_modules) != set(binding_module_ids):
        errors.append(f"module/host binding mismatch: missing={sorted(set(active_modules)-set(binding_module_ids))}, extra={sorted(set(binding_module_ids)-set(active_modules))}")

    module_binding_records = building_graph_export_data.get("module_anchor_bindings", [])
    if len(module_binding_records) != 20 or building_graph_export_data.get("module_anchor_binding_count") != 20:
        errors.append("building graph JSON export must contain exactly 20 module anchor bindings")
    exported_binding_keys = [record.get("binding_key") for record in module_binding_records]
    if len(set(exported_binding_keys)) != 20:
        errors.append("module anchor binding keys are not unique")
    if any(not re.fullmatch(r"[a-z0-9][a-z0-9_-]*(?:\.[a-z0-9][a-z0-9_-]*)+", key or "") for key in exported_binding_keys):
        errors.append("module anchor binding keys violate the catalog-local token grammar")
    if {record.get("module_definition_id") for record in module_binding_records} != set(active_modules):
        errors.append("module anchor export does not cover exactly the active module roster")
    source_binding_by_key = {
        (row[0], row[1], row[2], row[3]): row
        for row in table_rows(binding_matrix)
        if len(row) >= 5 and row[0].startswith("construction.module.def.")
    }
    graph_to_building = {record.get("graph_id"): record.get("building_definition_id") for record in graph_export_records}
    for record in module_binding_records:
        module_id = record.get("module_definition_id", "<missing>")
        source_expr = record.get("source_expression", {})
        source_key = (module_id, source_expr.get("candidate_host"), source_expr.get("graph_and_local_key"), source_expr.get("fixture_binding"))
        source_row = source_binding_by_key.get(source_key)
        if source_row is None or record.get("eligibility_note") != source_row[4]:
            errors.append(f"module anchor binding does not match source row: {record.get('binding_key')}")
        if not set(record.get("candidate_host_definition_ids", [])).issubset(set(building_ids)):
            errors.append(f"module anchor binding references unknown host building: {record.get('binding_key')}")
        graph_id = record.get("graph_id")
        if graph_id and graph_id not in graph_id_set:
            errors.append(f"module anchor binding references unknown graph: {record.get('binding_key')}")
        if graph_id:
            host = graph_to_building.get(graph_id)
            if host not in record.get("candidate_host_definition_ids", []):
                errors.append(f"module anchor binding graph/host mismatch: {record.get('binding_key')}")
            graph_record = next((g for g in graph_export_records if g.get("graph_id") == graph_id), {})
            local_expression = record.get("room_or_portal_local_key_expression", "")
            for local_key in re.split(r"\s+OR\s+", local_expression):
                local_key = local_key.strip()
                if not any(local_key in {node.get("local_key"), node.get("qualified_local_key_expression")} for node in graph_record.get("nodes", [])) and not any(local_key in {edge.get("local_portal_key"), edge.get("qualified_local_portal_key_expression")} for edge in graph_record.get("portal_edges", [])):
                    errors.append(f"module anchor binding local key unresolved: {record.get('binding_key')}/{local_key}")


    module_export_records = module_export_data.get("records", [])
    module_export_ids = [record.get("module_id") for record in module_export_records]
    if module_export_data.get("schema_id") != "construction_module_catalog.full_game.v1" or len(module_export_records) != 12:
        errors.append("module JSON export must declare construction_module_catalog.full_game.v1 and exactly 12 records")
    if len(set(module_export_ids)) != 12 or set(module_export_ids) != set(active_modules):
        errors.append("module JSON export IDs do not exactly match the 12-module source roster")
    source_module_classes = {row[0]: row[1] for row in table_rows(module_roster) if len(row) > 1 and row[0].startswith("construction.module.def.")}
    source_repair_rows = {row[0]: row for row in repair_rows if len(row) > 1}
    for record in module_export_records:
        module_id = record.get("module_id", "<missing>")
        if record.get("definition_version") != 1 or record.get("status") != "PROPOSED":
            errors.append(f"module JSON version/status mismatch: {module_id}")
        if record.get("construction_class") != source_module_classes.get(module_id):
            errors.append(f"module JSON construction class mismatch: {module_id}")
        footprint = record.get("nominal_footprint", {})
        if not isinstance(footprint.get("width_m"), (int, float)) or footprint.get("width_m", 0) <= 0 or not isinstance(footprint.get("depth_m"), (int, float)) or footprint.get("depth_m", 0) <= 0:
            errors.append(f"module JSON footprint invalid: {module_id}")
        capacity = record.get("capacity", {})
        if not isinstance(capacity.get("value"), (int, float)) or capacity.get("value", 0) <= 0 or not capacity.get("unit"):
            errors.append(f"module JSON capacity invalid: {module_id}")
        if not isinstance(record.get("installation_work_duration_minutes"), int) or record.get("installation_work_duration_minutes", 0) <= 0:
            errors.append(f"module JSON installation duration invalid: {module_id}")
        if not isinstance(record.get("initial_integrity", {}).get("value"), int) or not 0 <= record["initial_integrity"]["value"] <= 100:
            errors.append(f"module JSON initial integrity invalid: {module_id}")
        repair = record.get("repair_profile", {})
        source_repair = source_repair_rows.get(module_id, [])
        source_profile_id = re.search(r"construction\.module\.repair\.def\.[a-z_.]+\.v1", source_repair[1]) if len(source_repair) > 1 else None
        source_faults = set(re.findall(r"fault\.module\.[a-z_.]+", source_repair[2])) if len(source_repair) > 2 else set()
        if not source_profile_id or repair.get("repair_profile_id") != source_profile_id.group(0):
            errors.append(f"module JSON repair profile mismatch: {module_id}")
        if repair.get("definition_version") != 1:
            errors.append(f"module JSON repair profile version mismatch: {module_id}")
        if set(repair.get("fault_ids", [])) != source_faults or len(repair.get("fault_ids", [])) != len(source_faults):
            errors.append(f"module JSON repair fault IDs mismatch: {module_id}")
        if not isinstance(repair.get("work_duration_minutes"), int) or repair.get("work_duration_minutes", 0) <= 0:
            errors.append(f"module JSON repair duration invalid: {module_id}")


    item_crosswalk = section(
        item_doc,
        "### 6.13 Per-entry common-field and condition-policy crosswalk",
        "### 6.14 Stable profile, localization, asset and persistence binding policy",
    )
    item_rows = table_rows(item_crosswalk)
    item_id_rows = [row[1] for row in item_rows if len(row) > 1 and row[1].startswith("item.")]
    item_ids = set(item_id_rows)
    repair_item_refs = set(re.findall(r"item\.(?:material|tool)\.[a-z.]+", repair_profiles))
    if len(item_id_rows) != 50 or len(item_ids) != 50:
        errors.append(f"expected 50 unique item IDs in §6.13; found {len(item_id_rows)} rows / {len(item_ids)} unique IDs")
    if not repair_item_refs.issubset(item_ids):
        errors.append(f"module repair references unknown item IDs: {sorted(repair_item_refs-item_ids)}")

    for record in module_export_records:
        module_id = record.get("module_id", "<missing>")
        for field in ("installation_inputs",):
            for requirement in record.get(field, []):
                item_ref = requirement.get("item_id")
                quantity = requirement.get("quantity", {})
                if item_ref not in item_ids or not isinstance(quantity.get("value"), (int, float)) or quantity.get("value", 0) <= 0 or not quantity.get("unit"):
                    errors.append(f"module JSON installation input invalid: {module_id}/{item_ref}")
        repair = record.get("repair_profile", {})
        for requirement in repair.get("repair_inputs", []):
            item_ref = requirement.get("item_id")
            quantity = requirement.get("quantity", {})
            if item_ref not in item_ids or not isinstance(quantity.get("value"), (int, float)) or quantity.get("value", 0) <= 0 or not quantity.get("unit"):
                errors.append(f"module JSON repair input invalid: {module_id}/{item_ref}")


    item_tags_section = section(
        item_doc,
        "### 6.15 Proposed functional tag registry and per-entry arrays",
        "## 7. Consumable effect profiles",
    )
    tag_assignments, _, tag_registry = item_tags_section.partition("#### 6.15.1 Canonical functional-tag vocabulary")
    item_tag_rows = [row for row in table_rows(tag_assignments) if row and row[0].startswith("item.")]
    tag_item_ids = [row[0] for row in item_tag_rows]
    assigned_tags = {tag.strip() for row in item_tag_rows if len(row) > 1 for tag in row[1].split(";")}
    registered_tags = set(re.findall(r"tag\.[a-z_.]+", tag_registry))
    if len(item_tag_rows) != 50 or len(set(tag_item_ids)) != 50:
        errors.append(f"expected 50 unique per-item functional-tag rows; found {len(item_tag_rows)}")
    if set(tag_item_ids) != item_ids:
        errors.append(f"item/tag row mismatch: missing={sorted(item_ids-set(tag_item_ids))}, extra={sorted(set(tag_item_ids)-item_ids)}")
    if assigned_tags != registered_tags or len(registered_tags) != 72:
        errors.append(f"functional tag registry mismatch: assigned={len(assigned_tags)}, registered={len(registered_tags)}, missing={sorted(assigned_tags-registered_tags)}, extra={sorted(registered_tags-assigned_tags)}")
    expected_item_tags: dict[str, list[str]] = {}
    expected_item_categories: dict[str, str] = {}
    for row in item_tag_rows:
        if len(row) > 1:
            tags = [tag.strip() for tag in row[1].split(";")]
            if len(tags) != len(set(tags)):
                errors.append(f"duplicate functional tag in item row: {row[0]}")
            if tags != sorted(tags):
                errors.append(f"item functional tags are not lexicographically sorted: {row[0]}")
            expected_item_tags[row[0]] = tags
        if len(row) > 2:
            expected_item_categories[row[0]] = row[2]

    expected_category_counts = {
        "food_drink": 8,
        "medical_care": 4,
        "materials_components": 11,
        "tools_field_equipment": 4,
        "weapons_ammunition": 7,
        "clothing_protection": 6,
        "utility_access_information": 5,
        "agriculture_animal": 5,
    }
    actual_category_counts: dict[str, int] = {}
    for category in expected_item_categories.values():
        actual_category_counts[category] = actual_category_counts.get(category, 0) + 1
    if actual_category_counts != expected_category_counts:
        errors.append(f"item category-tag distribution mismatch: {actual_category_counts}")

    exported_records = export_data.get("records", [])
    exported_ids = [record.get("item_id") for record in exported_records]
    if export_data.get("catalog_revision") != "item_catalog.full_game.v1" or len(exported_records) != 50:
        errors.append("item JSON export must declare item_catalog.full_game.v1 and exactly 50 records")
    if len(set(exported_ids)) != 50 or set(exported_ids) != item_ids:
        errors.append("item JSON export IDs do not exactly match the 50-row Markdown item crosswalk")
    for record in exported_records:
        item_id = record.get("item_id", "<missing>")
        if record.get("definition_version") != 1 or record.get("status") != "PROPOSED":
            errors.append(f"item JSON version/status mismatch: {item_id}")
        if record.get("functional_tags") != expected_item_tags.get(item_id):
            errors.append(f"item JSON functional_tags mismatch: {item_id}")
        category = expected_item_categories.get(item_id)
        if record.get("category") != category:
            errors.append(f"item JSON category mismatch: {item_id}")
        if "category_tag" in record:
            errors.append(f"item JSON must keep typed category separate from functional tags: {item_id}")
        if record.get("tags") != expected_item_tags.get(item_id, []):
            errors.append(f"item JSON tags[] must equal functional_tags[] only: {item_id}")
        for field in ("recipe_tags", "trade_tags", "loot_tags", "storage_tags"):
            if not isinstance(record.get(field), list) or record[field]:
                errors.append(f"item JSON {field} must be an empty optional projection for this release: {item_id}")
        if record.get("asset_refs", {}).get("status") != "UNASSIGNED_NOT_SHIP":
            errors.append(f"item JSON asset status must remain UNASSIGNED_NOT_SHIP: {item_id}")
        weight = record.get("base_weight", {}).get("value")
        if not isinstance(weight, (int, float)) or weight <= 0 or not isinstance(record.get("max_stack"), int) or record["max_stack"] < 1:
            errors.append(f"item JSON weight/stack invalid: {item_id}")

    if len(binding_rows) != 20:
        errors.append(f"expected 20 module candidate-binding rows; found {len(binding_rows)}")

    recipe_crosswalk = section(
        craft_doc,
        "### 4.2.1 Per-recipe definition-field validation",
        "### 4.2.2 Recipe metadata defaults and unresolved-field policy",
    )
    recipe_rows = [row for row in table_rows(recipe_crosswalk) if row and row[0].startswith("RCP_")]
    recipe_ids = [row[0].split()[0] for row in recipe_rows]
    if len(recipe_ids) != 9 or len(set(recipe_ids)) != 9:
        errors.append(f"expected 9 unique representative recipe rows; found {len(recipe_ids)}")

    recipe_tags_section = section(
        craft_doc,
        "### 4.2.3 Proposed functional tag arrays for the nine representative recipes",
        "### 4.3 Vehicle repair ownership exception",
    )
    recipe_tag_rows = [row for row in table_rows(recipe_tags_section) if row and row[0].startswith("RCP_")]
    recipe_tag_ids = [row[0].split()[0] for row in recipe_tag_rows]
    recipe_local_registry = recipe_tags_section.split("Canonical recipe-tag vocabulary", 1)[-1].split("Acceptance and exclusions", 1)[0]
    recipe_declared_tags = set(re.findall(r"tag\.[a-z_.]+", recipe_local_registry))
    recipe_declared_tags = {tag.rstrip(".") for tag in recipe_declared_tags}
    if len(recipe_declared_tags) != 30:
        errors.append(f"expected 30 unique recipe-local vocabulary tags; found {len(recipe_declared_tags)}")
    item_declared_tags = set(re.findall(r"tag\.[a-z_.]+", item_tags_section))
    recipe_used_tags: set[str] = set()
    if len(recipe_tag_rows) != 9 or len(set(recipe_tag_ids)) != 9:
        errors.append(f"expected 9 unique recipe functional-tag rows; found {len(recipe_tag_rows)}")
    if set(recipe_tag_ids) != set(recipe_ids):
        errors.append(f"recipe/tag row mismatch: missing={sorted(set(recipe_ids)-set(recipe_tag_ids))}, extra={sorted(set(recipe_tag_ids)-set(recipe_ids))}")
    for row in recipe_tag_rows:
        if len(row) > 1:
            tags = [tag.strip() for tag in row[1].split(";")]
            if len(tags) != len(set(tags)):
                errors.append(f"duplicate functional tag in recipe row: {row[0]}")
            if tags != sorted(tags):
                errors.append(f"recipe functional tags are not lexicographically sorted: {row[0]}")
            recipe_used_tags.update(tags)
    undeclared_recipe_tags = recipe_used_tags - recipe_declared_tags - item_declared_tags
    if undeclared_recipe_tags:
        errors.append(f"recipe functional tags are undeclared: {sorted(undeclared_recipe_tags)}")

    if recipe_export_data.get("typed_quantity_contract", {}).get("schema_version") != 1:
        errors.append("recipe JSON export missing typed quantity contract schema version 1")
    recipe_export_records = recipe_export_data.get("records", [])
    recipe_export_ids = [record.get("recipe_id") for record in recipe_export_records]
    expected_recipe_tags = {row[0].split()[0]: [tag.strip() for tag in row[1].split(";")] for row in recipe_tag_rows if len(row) > 1}
    if recipe_export_data.get("record_count") != 9 or len(recipe_export_records) != 9:
        errors.append("recipe JSON export must declare exactly nine records")
    if len(set(recipe_export_ids)) != 9 or set(recipe_export_ids) != set(recipe_ids):
        errors.append("recipe JSON export IDs do not exactly match the nine Markdown recipe rows")
    for record in recipe_export_records:
        recipe_id = record.get("recipe_id", "<missing>")
        if record.get("definition_version") != 1 or record.get("status") != "PROPOSED":
            errors.append(f"recipe JSON version/status mismatch: {recipe_id}")
        if record.get("functional_tags") != expected_recipe_tags.get(recipe_id):
            errors.append(f"recipe JSON functional_tags mismatch: {recipe_id}")
        if not set(record.get("input_item_refs", [])).issubset(item_ids) or not set(record.get("output_item_refs", [])).issubset(item_ids):
            errors.append(f"recipe JSON contains unknown item references: {recipe_id}")

        input_requirements = record.get("input_requirements")
        if not isinstance(input_requirements, list) or not input_requirements:
            errors.append(f"recipe JSON missing typed input_requirements: {recipe_id}")
            input_requirements = []
        typed_input_refs: set[str] = set()
        allowed_modes = {"REQUIRED", "ALL", "ONE_OF_BRANCHES", "TARGET_PROFILE_DECLARED_SET"}
        for group in input_requirements:
            if group.get("mode") not in allowed_modes:
                errors.append(f"recipe JSON has invalid input mode: {recipe_id}/{group.get('requirement_id')}")
            requirement_items = list(group.get("items", []))
            for branch in group.get("branches", []):
                requirement_items.extend(branch.get("requirements", []))
            for requirement in requirement_items:
                item_ref = requirement.get("item_id")
                quantity = requirement.get("quantity", {})
                if item_ref not in item_ids:
                    errors.append(f"recipe JSON typed input references unknown item: {recipe_id}/{item_ref}")
                else:
                    typed_input_refs.add(item_ref)
                if not isinstance(quantity.get("value"), (int, float)) or quantity.get("value", 0) <= 0:
                    errors.append(f"recipe JSON typed input quantity invalid: {recipe_id}/{item_ref}")
                if not quantity.get("unit") or quantity.get("unit_status") != "NORMALIZED_TO_ITEM_CATALOG":
                    errors.append(f"recipe JSON typed input unit missing/source status invalid: {recipe_id}/{item_ref}")
        if typed_input_refs != set(record.get("input_item_refs", [])):
            errors.append(f"recipe JSON typed input refs mismatch: {recipe_id}")

        output_spec = record.get("output_spec", {})
        output_kind = output_spec.get("kind")
        if output_kind not in {"ITEM_BATCH", "TARGET_EFFECT", "MODULE_INSTANCE", "TARGET_STATE_TRANSITION"}:
            errors.append(f"recipe JSON output kind invalid: {recipe_id}")
        typed_output_refs = {
            item.get("item_id") for item in output_spec.get("items", [])
        }
        for output_item in output_spec.get("items", []):
            quantity = output_item.get("quantity", {})
            if not isinstance(quantity.get("value"), (int, float)) or quantity.get("value", 0) <= 0 or not quantity.get("unit"):
                errors.append(f"recipe JSON typed output quantity invalid: {recipe_id}/{output_item.get('item_id')}")
        target_items = set(output_spec.get("target", {}).get("target_items", []))
        if not typed_output_refs.issubset(item_ids) or not target_items.issubset(item_ids):
            errors.append(f"recipe JSON typed output/target references unknown item: {recipe_id}")
        if typed_output_refs != set(record.get("output_item_refs", [])):
            errors.append(f"recipe JSON typed output refs mismatch: {recipe_id}")
        if output_kind == "MODULE_INSTANCE" and output_spec.get("module_id") not in active_modules:
            errors.append(f"recipe JSON typed output references unknown module: {recipe_id}")
        if output_kind in {"TARGET_EFFECT", "TARGET_STATE_TRANSITION"}:
            if not output_spec.get("effect", {}).get("effect_id") or not output_spec.get("target"):
                errors.append(f"recipe JSON target effect/state transition incomplete: {recipe_id}")


    print("AFTER ZERO focused content crosswalk validation")
    print(f"  active buildings: {len(building_ids)}; graph templates/IDs: {len(graph_building_ids)}/{len(graph_id_set)}")
    print(f"  active modules/export: {len(active_modules)}/{len(module_export_records)}; repair profiles: {len(repair_module_ids)}; candidate bindings: {len(binding_rows)}/{len(module_binding_records)}; building graphs: {len(graph_export_records)}")
    print(f"  domain IDs: factions {len(faction_ids)}; characters {len(character_ids)}; vehicles {len(vehicle_ids)}; crops/animals {len(crop_ids)}/{len(animal_ids)}; quests/threads/endings {len(main_quest_ids)}/{len(main_thread_ids)}/{len(ending_ids)}; scenarios {len(scenario_ids)}")
    print(f"  retained side quests/events: {len(retained_sq_ids)}/{len(active_de_ids)}; rooms/landmarks/POIs: {len(known_rooms)}/{len(landmark_ids)}/{len(poi_ids)}")
    print(f"  timeline/truth IDs: {len(timeline_period_ids)}/{len(truth_record_ids)}; art assets: {len(asset_ids)}; architecture/test IDs: {len(architecture_trace_ids)}/{len(mvp_test_ids)}/{len(qa_full_test_ids)}")
    print(f"  room archetypes referenced: {len(used_rooms)}; item definitions/export: {len(item_ids)}/{len(exported_records)}; functional tags: {len(registered_tags)}; recipe rows/export: {len(recipe_ids)}/{len(recipe_export_records)}; recipe tags: {len(recipe_used_tags)}")
    if errors:
        print("FAIL")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("PASS — selected ID/count/reference crosswalks are internally consistent.")
    print("NOTE — this is not runtime, geometry, balance, asset-rights, localization or save-compatibility validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
