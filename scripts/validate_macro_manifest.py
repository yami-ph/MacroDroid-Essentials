#!/usr/bin/env python3
"""Check consistency between MacroDroid dependency and shared-global manifests."""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPENDENCIES = ROOT / "config/macro-dependencies.json"
GLOBALS = ROOT / "config/global-variables.json"


def validate_manifests(dependencies, globals_manifest):
    errors = []
    macros = dependencies.get("macros")
    variables = globals_manifest.get("variables")
    coverage = dependencies.get("globalCoverage")
    import_order = dependencies.get("importOrder")

    if not isinstance(macros, list) or not macros:
        return ["dependency manifest must contain a non-empty macros array"]
    if not isinstance(variables, list):
        return ["global manifest must contain a variables array"]
    if not isinstance(coverage, list):
        return ["dependency manifest must contain a globalCoverage array"]
    if not isinstance(import_order, list):
        return ["dependency manifest must contain an importOrder array"]

    macro_ids = [m.get("id") for m in macros if isinstance(m, dict)]
    macro_names = [m.get("name") for m in macros if isinstance(m, dict)]
    if len(macro_ids) != len(macros) or any(not x for x in macro_ids):
        errors.append("every macro must be an object with a non-empty id")
    if len(set(macro_ids)) != len(macro_ids):
        errors.append("macro IDs must be unique")
    if any(not isinstance(x, str) or not x.strip() for x in macro_names):
        errors.append("every macro must have a non-empty name")
    if len(set(macro_names)) != len(macro_names):
        errors.append("macro names must be unique")

    global_names = [v.get("name") for v in variables if isinstance(v, dict)]
    if len(global_names) != len(variables) or any(not x for x in global_names):
        errors.append("every global variable must be an object with a non-empty name")
    if len(set(global_names)) != len(global_names):
        errors.append("global variable names must be unique")
    global_set = set(global_names)

    expected_reads = {name: set() for name in global_names}
    expected_writes = {name: set() for name in global_names}
    for macro in macros:
        if not isinstance(macro, dict):
            continue
        macro_id = macro.get("id")
        if not isinstance(macro.get("category"), str) or not macro["category"].strip():
            errors.append(f"{macro_id}: missing MacroDroid category")
        for field, target in (("reads", expected_reads), ("writes", expected_writes)):
            refs = macro.get(field)
            if not isinstance(refs, list) or any(not isinstance(x, str) for x in refs):
                errors.append(f"{macro_id}: {field} must be a string array")
                continue
            if len(set(refs)) != len(refs):
                errors.append(f"{macro_id}: duplicate {field} dependency")
            for name in refs:
                if name not in global_set:
                    errors.append(f"{macro_id}: {field} references undeclared global {name}")
                else:
                    target[name].add(macro_id)

    coverage_by_name = {}
    for item in coverage:
        if not isinstance(item, dict) or not isinstance(item.get("name"), str):
            errors.append("each globalCoverage entry must contain a name")
            continue
        name = item["name"]
        if name in coverage_by_name:
            errors.append(f"duplicate globalCoverage entry: {name}")
        coverage_by_name[name] = item

    if set(coverage_by_name) != global_set:
        missing = sorted(global_set - set(coverage_by_name))
        extra = sorted(set(coverage_by_name) - global_set)
        if missing:
            errors.append(f"globalCoverage missing globals: {missing}")
        if extra:
            errors.append(f"globalCoverage has undeclared globals: {extra}")

    for name in global_set & set(coverage_by_name):
        item = coverage_by_name[name]
        for field, expected in (("readBy", expected_reads[name]), ("writtenBy", expected_writes[name])):
            actual = item.get(field)
            if not isinstance(actual, list) or set(actual) != expected or len(actual) != len(set(actual)):
                errors.append(
                    f"{name}: {field} mismatch; expected {sorted(expected)}, got {actual!r}"
                )

    order_ids = [item.get("id") for item in import_order if isinstance(item, dict)]
    if len(order_ids) != len(import_order):
        errors.append("every importOrder entry must be an object")
    if len(order_ids) != len(set(order_ids)):
        errors.append("importOrder IDs must be unique")
    expected_order_ids = set(macro_ids) | {"shared-global-foundation"}
    if set(order_ids) != expected_order_ids:
        errors.append(
            f"importOrder coverage mismatch; expected {sorted(expected_order_ids)}, got {sorted(order_ids)}"
        )
    for item in import_order:
        if not isinstance(item, dict):
            continue
        if item.get("id") != "shared-global-foundation" and item.get("id") not in set(macro_ids):
            continue
        if item.get("id") != "shared-global-foundation":
            macro = next((m for m in macros if isinstance(m, dict) and m.get("id") == item.get("id")), None)
            if macro and item.get("macro") != macro.get("name"):
                errors.append(f"importOrder {item.get('id')}: macro name does not match dependency manifest")
        if not isinstance(item.get("order"), int):
            errors.append(f"importOrder {item.get('id')}: order must be an integer")
    positions = [item.get("order") for item in import_order if isinstance(item, dict) and isinstance(item.get("order"), int)]
    if positions != sorted(positions) or len(positions) != len(import_order):
        errors.append("importOrder entries must have unique, ascending integer order values")
    if not dependencies.get("releaseBlockers"):
        errors.append("draft manifest must retain explicit releaseBlockers")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dependencies", type=Path, default=DEPENDENCIES)
    parser.add_argument("--globals", type=Path, default=GLOBALS)
    args = parser.parse_args()
    try:
        dependencies = json.loads(args.dependencies.read_text(encoding="utf-8"))
        globals_manifest = json.loads(args.globals.read_text(encoding="utf-8"))
        errors = validate_manifests(dependencies, globals_manifest)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[FAIL] Could not load manifests: {exc}")
        return 1
    if errors:
        print(f"[FAIL] Found {len(errors)} manifest consistency issue(s):")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("[SUCCESS] Macro dependencies, import order and shared-global coverage are consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
