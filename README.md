# MacroDroid Essentials

A portable, offline-first setup toolkit for preparing and deploying MacroDroid consistently across Android devices.

**Supported setup paths**
- Standard non-rooted Android
- Non-rooted Android with **Shizuku (recommended advanced path)**
- Rooted Android

> **Project status:** Foundation release. The wizard provides guided checklists and a local setup-profile export. It does not grant permissions, pair Shizuku, execute privileged operations, or import macros automatically.

## Start here

Open [START-HERE.html](START-HERE.html), or open [wizard/index.html](wizard/index.html).

## Safety principles

- Offline-first; no account or network connection is required by the wizard.
- Read-only preflight before configuration changes.
- Explicit user approval for privileged operations.
- Never store passwords, tokens, pairing codes, ADB keys, or private keys.
- Never silently overwrite existing macros or global variables.
- Shizuku is an enhancement, not root and not a universal permission bypass.
- Every future operation must declare its access requirements and verification steps.

## Repository layout

- `wizard/` — browser-based setup experience.
- `config/` — capability and setup metadata.
- `scripts/` — read-only diagnostics and local checkpoint.
- `docs/` — installation, security, recovery, CI and architecture guidance.
- `tests/` — offline validation.

## Development

Requirements: Python 3.10+ for tests. The wizard uses plain HTML, CSS and JavaScript.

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

Initial target: MacroDroid 6.4.3 Pro. Macro exports will be independently schema-validated before inclusion. Android permission behavior must be verified on each target OS and manufacturer.

## Project status

See [docs/ROADMAP.md](docs/ROADMAP.md) for milestones and acceptance criteria.
