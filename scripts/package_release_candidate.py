#!/usr/bin/env python3
"""Build a reproducible manual setup bundle for MacroDroid Essentials."""

import argparse
import json
import re
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
MACRO_DIR = Path("macros/exports")
ACTION_BLOCK_DIR = Path("action-blocks/exports")
SUPPORT_FILES = (
    "README.md",
    "config/global-variables.json",
    "config/macro-dependencies.json",
    "docs/SETUP-GUIDE.md",
    "docs/MACRO-IMPORT-ORDER.md",
    "docs/BACKUP-RESTORE.md",
    "docs/EMAIL-SETUP.md",
    "docs/DEVICE-VERIFICATION.md",
)
SECURITY_MACROS = (
    "03_-_Security_Monitor.macro",
    "04_-_Security_Escalation.macro",
    "07_-_Backup_Manager.macro",
)
EMAIL_RE = re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.IGNORECASE)
IPV4_RE = re.compile(r"(?<!\d)(?:\d{1,3}\.){3}\d{1,3}(?!\d)")

PACKAGE_INFO = """MacroDroid Essentials — manual setup bundle

Contents:
- Seven MacroDroid macro exports.
- Six reusable Action Block exports.
- Shared-global and dependency manifests.
- Setup, import-order, backup, email and device-verification guides.

Requirements: MacroDroid 6+.
This is a manual setup bundle, not an automatic installer.
Follow docs/MACRO-IMPORT-ORDER.md and docs/SETUP-GUIDE.md.
Security Monitor, Security Escalation and Backup Manager are disabled by default.
Configure default_path and review permissions before enabling dependent features.
Keep backups, sender/recipient addresses and SMTP credentials private.
"""


def collect_package_files(root=ROOT):
    root = Path(root)
    macros = sorted((root / MACRO_DIR).glob("*.macro"))
    action_blocks = sorted((root / ACTION_BLOCK_DIR).glob("*.ablock"))
    if len(macros) != 7:
        raise ValueError(f"expected 7 macro exports, found {len(macros)}")
    if len(action_blocks) != 6:
        raise ValueError(f"expected 6 Action Block exports, found {len(action_blocks)}")

    support = [root / relative for relative in SUPPORT_FILES]
    missing = [str(path.relative_to(root)) for path in support if not path.is_file()]
    if missing:
        raise ValueError(f"missing required package files: {', '.join(missing)}")

    for path in macros + action_blocks:
        content = path.read_text(encoding="utf-8")
        if EMAIL_RE.search(content):
            raise ValueError(f"email-like personal value found in {path.relative_to(root)}")
        if IPV4_RE.search(content):
            raise ValueError(f"IPv4-like value found in {path.relative_to(root)}")

    for filename in SECURITY_MACROS:
        data = json.loads((root / MACRO_DIR / filename).read_text(encoding="utf-8"))
        if data.get("macro", {}).get("m_enabled") is not False:
            raise ValueError(f"{filename} must be disabled by default")

    return macros + action_blocks + support


def build_package(root=ROOT, output_path=Path("dist/MacroDroid-Essentials-manual-setup.zip")):
    root = Path(root)
    output_path = Path(output_path)
    if not output_path.is_absolute():
        output_path = root / output_path
    files = collect_package_files(root)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with ZipFile(output_path, "w", compression=ZIP_DEFLATED) as archive:
        for path in files:
            archive.write(path, arcname=path.relative_to(root).as_posix())
        archive.writestr("PACKAGE-INFO.txt", PACKAGE_INFO)

    return output_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("dist/MacroDroid-Essentials-manual-setup.zip"),
        help="output ZIP path (default: dist/MacroDroid-Essentials-manual-setup.zip)",
    )
    args = parser.parse_args()

    print("[START] Building MacroDroid Essentials manual setup bundle")
    try:
        output = build_package(ROOT, args.output)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"[ERROR] {exc}")
        return 1

    print("[OK] Seven macros, six Action Blocks and support documentation packaged")
    print(f"[DONE] {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
