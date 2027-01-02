import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from package_release_candidate import PACKAGE_INFO, build_package


class ReleasePackageTests(unittest.TestCase):
    def test_manual_setup_bundle_contains_exports_and_guides(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "MacroDroid-Essentials-manual-setup.zip"
            result = build_package(ROOT, output)
            self.assertTrue(result.is_file())
            with ZipFile(result) as archive:
                names = set(archive.namelist())

        self.assertIn("PACKAGE-INFO.txt", names)
        self.assertIn("README.md", names)
        self.assertIn("config/global-variables.json", names)
        self.assertIn("config/macro-dependencies.json", names)
        self.assertIn("docs/SETUP-GUIDE.md", names)
        self.assertIn("docs/MACRO-IMPORT-ORDER.md", names)
        self.assertIn("docs/BACKUP-RESTORE.md", names)
        self.assertIn("docs/EMAIL-SETUP.md", names)
        self.assertIn("docs/DEVICE-VERIFICATION.md", names)
        self.assertEqual(sum(name.endswith(".macro") for name in names), 7)
        self.assertEqual(sum(name.endswith(".ablock") for name in names), 6)
        self.assertIn("manual setup bundle", PACKAGE_INFO)
        self.assertIn("disabled by default", PACKAGE_INFO)


if __name__ == "__main__":
    unittest.main()
