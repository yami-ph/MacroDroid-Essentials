#!/usr/bin/env python3
"""Validate MacroDroid .macro exports against the dependency manifest."""

import argparse
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "config/macro-dependencies.json"

EXPECTED_TRIGGER_TYPES = {
    "01-battery-monitor": {
        "BatteryLevelTrigger": 1,
        "ExternalPowerTrigger": 2,
        "BatteryTemperatureTrigger": 3,
    },
    "02-network-monitor": {
        "WifiConnectionTrigger": 2,
        "NetworkTransportChangeTrigger": 1,
        "BootTrigger": 1,
        "RegularIntervalTrigger": 1,
    },
    "03-security-monitor": {"FailedLoginTrigger": 1},
    "04-security-escalation": {"FailedLoginTrigger": 1},
    "05-master-automation-controller": {"QuickSettingsTileTrigger": 2},
    "06-notification-manager": {"QuickSettingsTileTrigger": 2},
    "07-backup-manager": {"TimerTrigger": 1, "QuickSettingsTileTrigger": 1},
}


def normalize_macro_name(value):
    """Ignore harmless punctuation and spacing differences in names."""
    return re.sub(r"[^a-z0-9]", "", value.casefold()) if isinstance(value, str) else ""


def variable_name(value):
    if isinstance(value, dict):
        name = value.get("m_name")
        return name if isinstance(name, str) else None
    return None


def collect_dependencies(node, reads, writes):
    """Find global variable references, excluding assignment targets."""
    if isinstance(node, dict):
        class_type = node.get("m_classType")

        if class_type in ("SetVariableAction", "ConnectivityCheckAction"):
            field = (
                "variable"
                if class_type == "ConnectivityCheckAction"
                else "m_variable"
            )
            target = variable_name(node.get(field))
            if target and target.startswith("g_"):
                writes.add(target)

            # These fields are output/assignment targets, not reads.
            for key, value in node.items():
                if key != field:
                    collect_dependencies(value, reads, writes)
            return

        reference = variable_name(node.get("m_variable"))
        if reference and reference.startswith("g_"):
            reads.add(reference)

        for key, value in node.items():
            if key != "m_variable":
                collect_dependencies(value, reads, writes)

    elif isinstance(node, list):
        for item in node:
            collect_dependencies(item, reads, writes)


def collect_class_types(node):
    if isinstance(node, dict):
        class_type = node.get("m_classType")
        if isinstance(class_type, str):
            yield class_type
        for value in node.values():
            yield from collect_class_types(value)
    elif isinstance(node, list):
        for item in node:
            yield from collect_class_types(item)


def validate_macro_export(export, expected):
    errors = []
    macro = export.get("macro")

    if not isinstance(macro, dict):
        return ["missing or invalid top-level 'macro' object"]

    actual_name = macro.get("m_name")
    if normalize_macro_name(actual_name) != normalize_macro_name(expected["name"]):
        errors.append(
            f"name mismatch: expected {expected['name']!r}, got {actual_name!r}"
        )

    actual_category = macro.get("m_category")
    if actual_category != expected["category"]:
        errors.append(
            f"category mismatch: expected {expected['category']!r}, "
            f"got {actual_category!r}"
        )

    reads, writes = set(), set()
    collect_dependencies(macro.get("m_actionList", []), reads, writes)
    collect_dependencies(macro.get("m_constraintList", []), reads, writes)
    collect_dependencies(macro.get("m_triggerList", []), reads, writes)

    expected_reads = set(expected.get("reads", []))
    expected_writes = set(expected.get("writes", []))

    if reads != expected_reads:
        errors.append(
            f"global reads mismatch: expected {sorted(expected_reads)}, "
            f"got {sorted(reads)}"
        )

    if writes != expected_writes:
        errors.append(
            f"global writes mismatch: expected {sorted(expected_writes)}, "
            f"got {sorted(writes)}"
        )

    expected_triggers = EXPECTED_TRIGGER_TYPES.get(expected["id"])
    if expected_triggers is None:
        errors.append(f"no trigger specification for {expected['id']}")
    else:
        trigger_types = [
            item for item in collect_class_types(macro.get("m_triggerList", []))
            if item.endswith("Trigger")
        ]
        actual_triggers = Counter(trigger_types)
        expected_counter = Counter(expected_triggers)

        if actual_triggers != expected_counter:
            errors.append(
                f"trigger mismatch: expected {dict(expected_counter)}, "
                f"got {dict(actual_triggers)}"
            )

    return errors


def validate_archive(archive_path, manifest_path=MANIFEST):
    errors = []
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    expected_macros = manifest["macros"]
    expected_by_name = {normalize_macro_name(item["name"]): item for item in expected_macros}

    if not zipfile.is_zipfile(archive_path):
        return ["input is not a valid ZIP archive"]

    found = {}

    try:
        with zipfile.ZipFile(archive_path) as archive:
            entries = [
                name for name in archive.namelist()
                if name.lower().endswith(".macro") and not name.endswith("/")
            ]

            if not entries:
                return ["archive contains no .macro exports"]

            for entry in entries:
                try:
                    export = json.loads(archive.read(entry).decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    errors.append(f"{entry}: invalid JSON: {exc}")
                    continue

                macro = export.get("macro", {})
                name = macro.get("m_name") if isinstance(macro, dict) else None

                normalized_name = normalize_macro_name(name)
                if normalized_name not in expected_by_name:
                    errors.append(f"{entry}: unexpected macro name {name!r}")
                    continue

                if normalized_name in found:
                    errors.append(f"duplicate export for {name!r}: {entry}")
                    continue

                found[normalized_name] = (entry, export)

    except (OSError, zipfile.BadZipFile) as exc:
        return [f"could not read archive: {exc}"]

    for normalized_name, expected in expected_by_name.items():
        if normalized_name not in found:
            errors.append(f"missing export: {expected['name']}")
            continue

        entry, export = found[normalized_name]
        for issue in validate_macro_export(export, expected):
            errors.append(f"{entry}: {issue}")

    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Validate MacroDroid exports against macro-dependencies.json"
    )
    parser.add_argument("archive", help="Path to MacroDroid-macros.zip")
    args = parser.parse_args()

    print("[INFO] Validating MacroDroid macro exports")
    print(f"[INFO] Archive: {args.archive}")

    try:
        errors = validate_archive(args.archive)
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"[FAIL] Could not complete validation: {exc}")
        return 1

    if errors:
        print(f"[FAIL] Found {len(errors)} validation issue(s):")
        for error in errors:
            print(f"  - {error}")
        return 1

    macro_count = len(json.loads(MANIFEST.read_text(encoding="utf-8"))["macros"])
    print(f"[SUCCESS] All {macro_count} macro exports match the dependency manifest.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
