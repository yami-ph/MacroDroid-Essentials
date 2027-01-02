import contextlib
import io
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_macro_exports import (
    EXPECTED_TRIGGER_TYPES,
    main,
    normalize_macro_name,
    validate_macro_export,
    validate_archive,
)

# Independent fixtures: deliberately do not derive these contracts
# from macro-dependencies.json.
CONTRACTS = {
    "01-battery-monitor": {
        "name": "01 - Battery Monitor",
        "category": "Battery",
        "reads": ["g_charging", "g_master_enabled"],
        "writes": ["g_charging"],
        "triggers": [
            "BatteryLevelTrigger",
            "ExternalPowerTrigger", "ExternalPowerTrigger",
            "BatteryTemperatureTrigger",
            "BatteryTemperatureTrigger",
            "BatteryTemperatureTrigger",
        ],
    },
    "02-network-monitor": {
        "name": "02 - Network Monitor",
        "category": "Connectivity",
        "reads": ["g_master_enabled"],
        "writes": [
            "g_mobile_data_enabled", "g_network_available",
            "g_network_type", "g_wifi_connected",
        ],
        "triggers": [
            "WifiConnectionTrigger", "WifiConnectionTrigger",
            "NetworkTransportChangeTrigger", "BootTrigger",
            "RegularIntervalTrigger",
        ],
    },
    "03-security-monitor": {
        "name": "03 - Security Monitor",
        "category": "Security",
        "reads": [
            "g_master_enabled", "g_notifications_enabled",
            "g_security_enabled",
        ],
        "writes": ["g_last_security_event"],
        "triggers": ["FailedLoginTrigger"],
    },
    "04-security-escalation": {
        "name": "04 - Security Escalation",
        "category": "Security",
        "reads": [
            "g_master_enabled", "g_notifications_enabled",
            "g_security_enabled",
        ],
        "writes": [],
        "triggers": ["FailedLoginTrigger"],
    },
    "05-master-automation-controller": {
        "name": "05 - Master Automation Controller",
        "category": "Quick Setting Tiles",
        "reads": [],
        "writes": ["g_master_enabled"],
        "triggers": [
            "QuickSettingsTileTrigger", "QuickSettingsTileTrigger",
        ],
    },
    "06-notification-manager": {
        "name": "06 - Notification Manager",
        "category": "Notifications",
        "reads": [],
        "writes": ["g_notifications_enabled"],
        "triggers": [
            "QuickSettingsTileTrigger", "QuickSettingsTileTrigger",
        ],
    },
    "07-backup-manager": {
        "name": "07 - Backup Manager",
        "category": "Security",
        "reads": ["g_notifications_enabled"],
        "writes": [],
        "triggers": ["TimerTrigger", "QuickSettingsTileTrigger"],
    },
}


def variable(name):
    return {"m_name": name}


def action(target, value=None):
    if target == "g_network_available":
        return {
            "m_classType": "ConnectivityCheckAction",
            "variable": variable(target),
        }

    item = {
        "m_classType": "SetVariableAction",
        "m_variable": variable(target),
    }
    if value is not None:
        item["m_value"] = value
    return item


def constraint(name):
    return {
        "m_classType": "MacroDroidVariableConstraint",
        "m_variable": variable(name),
    }


def fixture(contract, triggers=None, reads=None, writes=None,
            name=None, category=None):
    return {
        "globalVariables": [],
        "macroExportVersion": 1,
        "macro": {
            "m_name": name if name is not None else contract["name"],
            "m_category": (
                category if category is not None else contract["category"]
            ),
            "m_triggerList": [
                {"m_classType": item}
                for item in (
                    contract["triggers"] if triggers is None else triggers
                )
            ],
            "m_actionList": [
                action(item) for item in (
                    contract["writes"] if writes is None else writes
                )
            ],
            "m_constraintList": [
                constraint(item) for item in (
                    contract["reads"] if reads is None else reads
                )
            ],
            "localVariables": [],
        },
    }


class MacroExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads(
            (ROOT / "config/macro-dependencies.json").read_text(
                encoding="utf-8"
            )
        )
        cls.macros = {
            item["id"]: item for item in cls.manifest["macros"]
        }

    def test_manifest_contains_exact_seven_macro_contracts(self):
        self.assertEqual(set(self.macros), set(CONTRACTS))

    def test_trigger_specification_matches_independent_expectations(self):
        from collections import Counter

        expected = {
            macro_id: dict(Counter(contract["triggers"]))
            for macro_id, contract in CONTRACTS.items()
        }
        self.assertEqual(EXPECTED_TRIGGER_TYPES, expected)

    def test_all_seven_macro_fixtures_pass(self):
        for macro_id, contract in CONTRACTS.items():
            with self.subTest(macro=macro_id):
                self.assertEqual(
                    validate_macro_export(
                        fixture(contract), self.macros[macro_id]
                    ),
                    [],
                )

    def test_network_monitor_reads_and_writes_are_distinct(self):
        expected = self.macros["02-network-monitor"]
        self.assertEqual(set(expected["reads"]), {"g_master_enabled"})
        self.assertEqual(
            set(expected["writes"]),
            {
                "g_mobile_data_enabled", "g_network_available",
                "g_network_type", "g_wifi_connected",
            },
        )

    def test_connectivity_check_output_counts_as_a_global_write(self):
        contract = CONTRACTS["02-network-monitor"]
        export = fixture(contract)
        matches = [
            item for item in export["macro"]["m_actionList"]
            if item.get("m_classType") == "ConnectivityCheckAction"
        ]
        self.assertEqual(len(matches), 1)
        self.assertEqual(
            validate_macro_export(
                export, self.macros["02-network-monitor"]
            ),
            [],
        )

    def test_backup_manager_constraint_global_read_is_counted(self):
        contract = CONTRACTS["07-backup-manager"]
        self.assertEqual(contract["reads"], ["g_notifications_enabled"])
        export = fixture(contract)
        self.assertEqual(
            export["macro"]["m_constraintList"][0]["m_variable"]["m_name"],
            "g_notifications_enabled",
        )
        self.assertEqual(
            validate_macro_export(
                export, self.macros["07-backup-manager"]
            ),
            [],
        )

    def test_network_local_variable_is_ignored(self):
        contract = CONTRACTS["02-network-monitor"]
        export = fixture(contract)
        export["macro"]["m_actionList"].append(action("l_network_temporary"))
        self.assertEqual(
            validate_macro_export(
                export, self.macros["02-network-monitor"]
            ),
            [],
        )

    def test_assignment_target_is_not_counted_as_a_read(self):
        contract = CONTRACTS["05-master-automation-controller"]
        export = fixture(contract)
        self.assertEqual(
            validate_macro_export(
                export, self.macros["05-master-automation-controller"]
            ),
            [],
        )

    def test_security_monitor_requires_both_control_switches_and_notifications(self):
        contract = CONTRACTS["03-security-monitor"]
        expected = self.macros["03-security-monitor"]

        for missing in (
            "g_master_enabled",
            "g_security_enabled",
            "g_notifications_enabled",
        ):
            with self.subTest(missing=missing):
                reads = [item for item in contract["reads"] if item != missing]
                errors = validate_macro_export(
                    fixture(contract, reads=reads), expected
                )
                self.assertTrue(
                    any("global reads mismatch" in item for item in errors)
                )
                self.assertTrue(
                    any(missing in item for item in errors)
                )

    def test_security_monitor_passes_with_all_three_controls(self):
        contract = CONTRACTS["03-security-monitor"]
        self.assertEqual(
            validate_macro_export(
                fixture(contract), self.macros["03-security-monitor"]
            ),
            [],
        )

    def test_notification_toggle_is_a_security_dependency(self):
        contract = CONTRACTS["03-security-monitor"]
        export = fixture(
            contract,
            reads=["g_master_enabled", "g_security_enabled"],
        )
        errors = validate_macro_export(
            export, self.macros["03-security-monitor"]
        )
        self.assertTrue(any("g_notifications_enabled" in item for item in errors))

    def test_master_controller_requires_two_tile_triggers(self):
        contract = CONTRACTS["05-master-automation-controller"]
        expected = self.macros["05-master-automation-controller"]
        export = fixture(
            contract, triggers=["QuickSettingsTileTrigger"]
        )
        errors = validate_macro_export(export, expected)
        self.assertTrue(any("trigger mismatch" in item for item in errors))

    def test_name_punctuation_difference_is_accepted(self):
        contract = CONTRACTS["01-battery-monitor"]
        export = fixture(contract, name="01 Battery Monitor")
        self.assertEqual(
            validate_macro_export(
                export, self.macros["01-battery-monitor"]
            ),
            [],
        )

    def test_wrong_category_is_rejected(self):
        contract = CONTRACTS["01-battery-monitor"]
        export = fixture(contract, category="Other")
        errors = validate_macro_export(
            export, self.macros["01-battery-monitor"]
        )
        self.assertTrue(any("category mismatch" in item for item in errors))

    def test_wrong_global_write_is_rejected(self):
        contract = CONTRACTS["05-master-automation-controller"]
        export = fixture(contract, writes=["g_notifications_enabled"])
        errors = validate_macro_export(
            export, self.macros["05-master-automation-controller"]
        )
        self.assertTrue(any("global writes mismatch" in item for item in errors))

    def test_missing_macro_object_is_rejected(self):
        self.assertTrue(
            validate_macro_export({}, self.macros["01-battery-monitor"])
        )

    def test_name_normalization_ignores_punctuation_and_case(self):
        self.assertEqual(
            normalize_macro_name("01 - Battery Monitor"),
            normalize_macro_name("01_battery-monitor"),
        )


class MacroArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest_path = ROOT / "config/macro-dependencies.json"
        cls.manifest = json.loads(
            cls.manifest_path.read_text(encoding="utf-8")
        )

    def valid_entries(self):
        return [
            (
                f"{contract['name']}.macro",
                json.dumps(fixture(contract)),
            )
            for contract in CONTRACTS.values()
        ]

    def audit(self, entries):
        with tempfile.TemporaryDirectory() as temp:
            archive_path = Path(temp) / "exports.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                for name, content in entries:
                    archive.writestr(name, content)
            return validate_archive(archive_path, self.manifest_path)

    def test_complete_archive_passes(self):
        self.assertEqual(self.audit(self.valid_entries()), [])

    def test_missing_macro_export_is_rejected(self):
        errors = self.audit(self.valid_entries()[:-1])
        self.assertTrue(any("missing export" in item for item in errors))

    def test_duplicate_macro_export_is_rejected(self):
        entries = self.valid_entries()
        entries.append(entries[0])
        errors = self.audit(entries)
        self.assertTrue(any("duplicate export" in item for item in errors))

    def test_malformed_macro_json_is_rejected(self):
        entries = self.valid_entries()
        entries[0] = ("broken.macro", "{not valid JSON")
        errors = self.audit(entries)
        self.assertTrue(any("invalid JSON" in item for item in errors))
        self.assertTrue(any("missing export" in item for item in errors))

    def test_unexpected_macro_name_is_rejected(self):
        entries = self.valid_entries()
        data = json.loads(entries[0][1])
        data["macro"]["m_name"] = "Unexpected Macro"
        entries[0] = (entries[0][0], json.dumps(data))
        errors = self.audit(entries)
        self.assertTrue(any("unexpected macro name" in item for item in errors))

    def test_archive_without_macro_files_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            archive_path = Path(temp) / "empty.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("readme.txt", "no macro files")
            errors = validate_archive(archive_path, self.manifest_path)
        self.assertTrue(any("no .macro exports" in item for item in errors))

    def test_non_zip_input_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "not-a-zip.zip"
            path.write_text("not a zip", encoding="utf-8")
            errors = validate_archive(path, self.manifest_path)
        self.assertTrue(any("valid ZIP" in item for item in errors))

    def test_cli_success_path_prints_macro_count(self):
        with tempfile.TemporaryDirectory() as temp:
            archive_path = Path(temp) / "valid.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                for name, content in self.valid_entries():
                    archive.writestr(name, content)

            output = io.StringIO()
            with patch.object(sys, "argv", ["validator", str(archive_path)]):
                with contextlib.redirect_stdout(output):
                    result = main()

        self.assertEqual(result, 0)
        self.assertIn("All 7 macro exports", output.getvalue())


if __name__ == "__main__":
    unittest.main()
