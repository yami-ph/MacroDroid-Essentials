import json
import sys
import unittest
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_macro_exports import validate_macro_export, validate_archive


def variable(name):
    return {"m_name": name}


def action(target, value=None):
    result = {
        "m_classType": "SetVariableAction",
        "m_variable": variable(target),
    }
    if value is not None:
        result["m_value"] = value
    return result


def constraint(name):
    return {
        "m_classType": "MacroDroidVariableConstraint",
        "m_variable": variable(name),
    }


def fixture(expected, triggers, actions=None, constraints=None):
    return {
        "macro": {
            "m_name": expected["name"],
            "m_category": expected["category"],
            "m_triggerList": [
                {"m_classType": item} for item in triggers
            ],
            "m_actionList": actions or [],
            "m_constraintList": constraints or [],
        }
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

    def test_network_export_detects_reads_writes_and_ignores_locals(self):
        expected = self.macros["02-network-monitor"]
        export = fixture(
            expected,
            ["NetworkTransportChangeTrigger", "BootTrigger"],
            actions=[
                action("g_network_type"),
                action("g_wifi_connected"),
                action("l_network_temporary"),
            ],
            constraints=[
                constraint("g_master_enabled"),
                constraint("g_network_type"),
            ],
        )
        self.assertEqual(validate_macro_export(export, expected), [])

    def test_security_export_requires_both_control_switches(self):
        expected = self.macros["03-security-monitor"]
        export = fixture(
            expected,
            ["FailedLoginTrigger"],
            actions=[action("g_last_security_event")],
            constraints=[constraint("g_security_enabled")],
        )
        errors = validate_macro_export(export, expected)
        self.assertTrue(any("global reads mismatch" in item for item in errors))
        self.assertTrue(any("g_master_enabled" in item for item in errors))

    def test_security_export_passes_with_both_controls(self):
        expected = self.macros["03-security-monitor"]
        export = fixture(
            expected,
            ["FailedLoginTrigger"],
            actions=[action("g_last_security_event")],
            constraints=[
                constraint("g_master_enabled"),
                constraint("g_security_enabled"),
            ],
        )
        self.assertEqual(validate_macro_export(export, expected), [])

    def test_notification_toggle_is_not_a_security_dependency(self):
        expected = self.macros["03-security-monitor"]
        export = fixture(
            expected,
            ["FailedLoginTrigger"],
            actions=[action("g_last_security_event")],
            constraints=[
                constraint("g_master_enabled"),
                constraint("g_security_enabled"),
                # No g_notifications_enabled reference.
            ],
        )
        self.assertEqual(validate_macro_export(export, expected), [])

    def test_master_controller_requires_two_tile_triggers(self):
        expected = self.macros["04-master-automation-controller"]
        export = fixture(
            expected,
            ["QuickSettingsTileTrigger", "QuickSettingsTileTrigger"],
            actions=[action("g_master_enabled")],
        )
        self.assertEqual(validate_macro_export(export, expected), [])

    def test_export_name_punctuation_difference_is_accepted(self):
        expected = self.macros["01-battery-monitor"]
        export = fixture(
            expected,
            ["BatteryLevelTrigger", "ExternalPowerTrigger",
             "ExternalPowerTrigger"],
            actions=[action("g_charging")],
            constraints=[constraint("g_master_enabled")],
        )
        export["macro"]["m_name"] = "01 - Battery Monitor"
        self.assertEqual(validate_macro_export(export, expected), [])

    def test_wrong_trigger_count_is_rejected(self):
        expected = self.macros["05-notification-manager"]
        export = fixture(
            expected,
            ["QuickSettingsTileTrigger"],
            actions=[action("g_notifications_enabled")],
        )
        errors = validate_macro_export(export, expected)
        self.assertTrue(any("trigger mismatch" in item for item in errors))


class MacroArchiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest_path = ROOT / "config/macro-dependencies.json"
        cls.manifest = json.loads(
            cls.manifest_path.read_text(encoding="utf-8")
        )
        cls.macros = cls.manifest["macros"]

    def make_export(self, expected):
        trigger_map = {
            "01-battery-monitor": [
                "BatteryLevelTrigger",
                "ExternalPowerTrigger",
                "ExternalPowerTrigger",
            ],
            "02-network-monitor": [
                "NetworkTransportChangeTrigger",
                "BootTrigger",
            ],
            "03-security-monitor": ["FailedLoginTrigger"],
            "04-master-automation-controller": [
                "QuickSettingsTileTrigger",
                "QuickSettingsTileTrigger",
            ],
            "05-notification-manager": [
                "QuickSettingsTileTrigger",
                "QuickSettingsTileTrigger",
            ],
        }
        return {
            "globalVariables": [],
            "macroExportVersion": 1,
            "macro": {
                "m_name": expected["name"],
                "m_category": expected["category"],
                "m_triggerList": [
                    {"m_classType": kind}
                    for kind in trigger_map[expected["id"]]
                ],
                "m_actionList": [
                    action(name) for name in expected.get("writes", [])
                ],
                "m_constraintList": [
                    constraint(name) for name in expected.get("reads", [])
                ],
                "localVariables": [],
            },
        }

    def audit_entries(self, entries):
        with tempfile.TemporaryDirectory() as temp:
            archive_path = Path(temp) / "exports.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                for name, content in entries:
                    archive.writestr(name, content)
            return validate_archive(archive_path, self.manifest_path)

    def valid_entries(self):
        return [
            (
                f"{macro['id']}.macro",
                json.dumps(self.make_export(macro)),
            )
            for macro in self.macros
        ]

    def test_complete_zip_archive_passes(self):
        self.assertEqual(self.audit_entries(self.valid_entries()), [])

    def test_missing_macro_export_is_rejected(self):
        errors = self.audit_entries(self.valid_entries()[:-1])
        self.assertTrue(any("missing export" in error for error in errors))

    def test_duplicate_macro_export_is_rejected(self):
        entries = self.valid_entries()
        entries.append(entries[0])
        errors = self.audit_entries(entries)
        self.assertTrue(any("duplicate export" in error for error in errors))

    def test_malformed_macro_json_is_rejected(self):
        entries = self.valid_entries()
        entries[0] = ("broken.macro", "{not valid JSON")
        errors = self.audit_entries(entries)
        self.assertTrue(any("invalid JSON" in error for error in errors))
        self.assertTrue(any("missing export" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
