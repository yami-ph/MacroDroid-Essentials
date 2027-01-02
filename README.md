# MacroDroid Essentials

A portable, offline-first setup toolkit for preparing and deploying MacroDroid consistently across Android devices.

## TL;DR

MacroDroid Essentials is a seven-macro Android automation collection for battery and network monitoring, security alerts, notifications, master controls and backups. It also includes six reusable Action Blocks.

- **Requires:** MacroDroid 6+; Pro is not a project-wide requirement.
- **Setup:** Review shared globals and Action Blocks, then import the macros in the documented order.
- **Permissions:** Grant only the access needed by the features you enable; configure security email separately.
- **Safe defaults:** Security Monitor, Security Escalation and Backup Manager are disabled until you configure and enable them.
- **Status:** All seven macro exports pass validation. Security Monitor, Security Escalation and Backup Manager are disabled by default; Action Block linkage and remaining device checks are still pending.

Start with the [beginner setup guide](docs/SETUP-GUIDE.md) or [macro import order](docs/MACRO-IMPORT-ORDER.md).

**Supported setup paths**
- Standard non-rooted Android
- Non-rooted Android with **Shizuku (recommended advanced path)**
- Rooted Android

> **Project status:** Working foundation release candidate. The browser wizard provides guided checklists, manifest reviews and a local setup-profile export. It does not grant permissions, pair Shizuku, execute privileged operations, create globals, or import macros automatically. The seven-macro collection remains subject to the release checks in the macro import guide.

## Start here

Open [the project homepage](index.html) or [START-HERE.html](START-HERE.html), then launch the [interactive setup wizard](wizard/index.html).

## What works now

- Guided Standard, Shizuku and Root preparation paths.
- Local checklists for MacroDroid settings, shared globals, integrations and migration inventory.
- Privacy-conscious JSON setup-profile export.
- Seven-macro dependency map and documented manual import order.
- Six reusable Action Block exports, including the five used by the core macros.
- Reproducible manual setup bundle generation.
- Offline validation tests and GitHub Actions CI.

The wizard records setup progress; it does not apply settings or create variables on the device.

## Initial setup manifests

- [MacroDroid application configuration](config/app-configuration.json) — version/license, app behavior, notification channels, Android access review and backup.
- [Shared global variables](config/global-variables.json) — the 16-variable Essentials contract: 12 active and 4 reserved, with safe migration rules.
- [Manifest setup guide](docs/APP-AND-GLOBAL-SETUP.md) and [beginner setup guide](docs/SETUP-GUIDE.md) — explains manual review, import order and conflict handling.
- [Integrations manifest](config/integrations.json) and [integration setup guide](docs/INTEGRATIONS.md) — email, cloud storage, plugins and webhooks with credential-safety rules.
- [Gmail SMTP and security-alert email guide](docs/EMAIL-SETUP.md) — reusable failed-login HTML template, Gmail App Password setup, plus-addressing, public-IP lookup and tested STARTTLS configuration.
- [Android capability matrix](config/android-capabilities.json) and [compatibility guide](docs/ANDROID-COMPATIBILITY.md) — API-level permission and background behavior.
- [Device inventory schema](config/device-inventory.schema.json) and [inventory guide](docs/INVENTORY.md) — privacy-minimized, read-only migration planning.
- [Macro dependency manifest](config/macro-dependencies.json) and [import-order guide](docs/MACRO-IMPORT-ORDER.md) — seven-macro ordering, six Action Blocks, dependency checks and release blockers.
- [Standalone Action Block exports](action-blocks/exports/) — six reusable blocks; the macro exports also carry embedded copies of the blocks they call.
- [Shizuku guide](docs/SHIZUKU.md) and [Xiaomi HyperOS/MIUI notes](docs/XIAOMI-HYPEROS.md) — setup, reboot and manufacturer-specific checks.
- [Target-device verification record](docs/DEVICE-VERIFICATION.md) — observed Shizuku startup, reboot recovery and MacroDroid execution results.

## Safety principles

- Offline-first; no account or network connection is required by the wizard.
- Read-only preflight before configuration changes.
- Explicit user approval for privileged operations.
- Never store passwords, tokens, pairing codes, ADB keys, or private keys.
- Never silently overwrite existing macros or global variables.
- Shizuku is an enhancement, not root and not a universal permission bypass.
- Every future operation must declare its access requirements and verification steps.

## Repository layout

- `index.html`, `site.css` — project homepage.
- `wizard/` — browser-based setup experience.
- `config/` — capability, application setup and global-variable manifests.
- `macros/exports/` and `action-blocks/exports/` — seven macros and six reusable Action Blocks.
- `scripts/` — read-only diagnostics and local checkpoint.
- `docs/` — installation, security, recovery, CI and setup guidance.
- `tests/` — offline validation.

## Development

Requirements: Python 3.10+ for tests. The wizard uses plain HTML, CSS and JavaScript.

Build a manual setup bundle (seven macros, six Action Blocks and setup guides):

```sh
python scripts/package_release_candidate.py
```

Run the local checkpoint:

```sh
sh scripts/checkpoint.sh
```

Or run unit tests directly:

```sh
python -m unittest discover -s tests -v
```

The ADB preflight is read-only:

```sh
sh scripts/preflight-adb.sh
```

See [docs/CI.md](docs/CI.md) for automated checks and [docs/TERMUX-CHECKPOINT.md](docs/TERMUX-CHECKPOINT.md) for Android/Termux instructions.

## Compatibility

Recommended baseline: MacroDroid version 6 and newer. Pro is not a project-wide requirement; license-dependent features will be identified individually. All seven current macro exports pass MacroDroid macro validation. Six standalone Action Block exports are included, and the macro exports contain embedded definitions for the blocks they call. Device import/linkage and Android permission compatibility still require target-device verification.

## Project status

See [docs/ROADMAP.md](docs/ROADMAP.md) for milestones and acceptance criteria.
