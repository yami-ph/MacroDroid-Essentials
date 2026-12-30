# Architecture

## Components
- Static HTML/CSS/JavaScript wizard: offline UI and local checklist.
- `config/capabilities.json`: declarative access-method metadata.
- Bootstrap scripts: narrowly scoped diagnostics and later explicit operations.
- Macro package: independently validated MacroDroid exports.
- Tests: configuration, script safety and wizard behavior.

## Execution boundary
The browser wizard cannot directly access ADB, Shizuku, root or Android system APIs. A future execution bridge must be a separately installed and explicitly authorized component. Until then, the wizard exports a non-sensitive setup profile and presents manual instructions.

## Planned operation contract
Every future privileged operation must declare:
- Stable operation ID
- Supported Android/API levels and access methods
- Prerequisites
- Exact command/action preview
- Confirmation requirement
- Expected result
- Verification procedure
- Rollback/recovery guidance
