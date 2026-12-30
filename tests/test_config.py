import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ConfigTests(unittest.TestCase):
    def test_capability_modes_are_complete(self):
        data = json.loads((ROOT / "config/capabilities.json").read_text())
        modes = data["accessMethods"]
        self.assertEqual(set(modes), {"standard", "shizuku", "root"})
        self.assertTrue(modes["shizuku"]["recommended"])
        self.assertFalse(modes["shizuku"]["rootRequired"])
        self.assertTrue(modes["root"]["rootRequired"])

    def test_secrets_are_never_enabled(self):
        data = json.loads((ROOT / "config/capabilities.json").read_text())
        self.assertFalse(data["safety"]["storeCredentials"])
        self.assertTrue(data["safety"]["backupBeforeChanges"])

    def test_wizard_assets_exist(self):
        for rel in ("wizard/index.html", "wizard/wizard.js", "wizard/styles.css"):
            self.assertTrue((ROOT / rel).is_file(), rel)

if __name__ == "__main__":
    unittest.main()
