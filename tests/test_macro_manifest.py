import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_macro_manifest import validate_manifests


class MacroManifestConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dependencies = json.loads(
            (ROOT / "config/macro-dependencies.json").read_text(encoding="utf-8")
        )
        cls.globals_manifest = json.loads(
            (ROOT / "config/global-variables.json").read_text(encoding="utf-8")
        )

    def test_current_manifests_are_consistent(self):
        self.assertEqual(
            validate_manifests(self.dependencies, self.globals_manifest), []
        )

    def test_missing_global_coverage_is_rejected(self):
        data = copy.deepcopy(self.dependencies)
        data["globalCoverage"].pop()
        errors = validate_manifests(data, self.globals_manifest)
        self.assertTrue(any("globalCoverage missing globals" in e for e in errors))

    def test_stale_reader_is_rejected(self):
        data = copy.deepcopy(self.dependencies)
        data["globalCoverage"][0]["readBy"].append("05-notification-manager")
        errors = validate_manifests(data, self.globals_manifest)
        self.assertTrue(any("readBy mismatch" in e for e in errors))

    def test_undeclared_global_reference_is_rejected(self):
        data = copy.deepcopy(self.dependencies)
        data["macros"][0]["reads"].append("g_missing")
        errors = validate_manifests(data, self.globals_manifest)
        self.assertTrue(any("undeclared global g_missing" in e for e in errors))

    def test_duplicate_macro_id_is_rejected(self):
        data = copy.deepcopy(self.dependencies)
        data["macros"][1]["id"] = data["macros"][0]["id"]
        errors = validate_manifests(data, self.globals_manifest)
        self.assertTrue(any("macro IDs must be unique" in e for e in errors))

    def test_missing_import_order_entry_is_rejected(self):
        data = copy.deepcopy(self.dependencies)
        data["importOrder"].pop()
        errors = validate_manifests(data, self.globals_manifest)
        self.assertTrue(any("importOrder coverage mismatch" in e for e in errors))

    def test_schema_validation_passed_but_security_device_check_is_pending(self):
        security = next(
            item for item in self.dependencies["macros"]
            if item["id"] == "03-security-monitor"
        )
        self.assertFalse(security["verifiedOnDevice"])
        self.assertTrue(security["exportValidated"])
        self.assertFalse(self.dependencies["safety"]["deviceImportVerified"])
        self.assertTrue(self.dependencies["safety"]["macroExportsSchemaValidated"])

    def test_global_import_verification_is_scoped_and_recorded(self):
        verification = self.dependencies["globalVariableImportVerification"]
        self.assertEqual(verification["result"], "passed")
        self.assertEqual(verification["importMethod"], "Add")
        self.assertEqual(
            verification["disposableVariable"],
            {
                "name": "g_test_import_preserve",
                "type": "Integer",
                "valueBefore": 731942,
                "valueAfter": 731942,
                "presentAfterImport": True,
            },
        )
        self.assertIn("does not verify Clear Existing", verification["scope"])
        self.assertTrue(any(
            "additional variable types" in blocker
            for blocker in self.dependencies["releaseBlockers"]
        ))

    def test_category_is_required(self):
        data = copy.deepcopy(self.dependencies)
        data["macros"][0]["category"] = ""
        errors = validate_manifests(data, self.globals_manifest)
        self.assertTrue(any("missing MacroDroid category" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
