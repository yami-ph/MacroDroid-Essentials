# Roadmap

## M0 — Repository foundation
- [x] Offline landing page
- [x] Browser-based setup wizard skeleton
- [x] Access-method selection
- [x] Local setup-profile export
- [x] Capability metadata
- [x] Read-only ADB preflight scaffold
- [x] Automated unit tests
- [x] GitHub Actions CI workflow added
- [ ] First successful hosted CI run

## M1 — Device inventory and compatibility
- [ ] Define Android/API-level capability matrix
- [ ] MacroDroid 6.4.3 Pro feature/schema inventory
- [ ] Read-only inventory of macros and globals
- [ ] Xiaomi HyperOS/MIUI setup notes
- [ ] Shizuku startup and reboot recovery validation

## M2 — Safe bootstrap
- [ ] ADB preflight and explicit command preview
- [ ] Shizuku authorization checks
- [ ] Root capability detection
- [ ] Per-operation permission matrix
- [ ] Dry-run, confirmation, execution and post-check contracts

## M3 — Macro suite integration
- [ ] Shared-variable manifest and migration rules
- [ ] Import-order/dependency manifest
- [ ] Validated macro exports
- [ ] Preserve existing user customizations

## M4 — Integrations and migration
- [ ] Email provider guides
- [ ] Cloud/plugin/webhook setup guides
- [ ] Backup and restore workflow
- [ ] Device-to-device migration report

## Acceptance criteria
- No secrets in repository, exported profile or macro package.
- No privileged command runs without explicit confirmation.
- Every operation has prerequisites, rollback guidance and a verification step.
- Missing Shizuku/root access degrades gracefully.
- Existing macros and variables are never silently overwritten.
- Tests pass before a release package is produced.
