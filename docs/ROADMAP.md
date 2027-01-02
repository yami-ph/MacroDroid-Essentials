# Roadmap

## TL;DR — current status

- **Working:** Offline homepage and setup wizard, seven-macro dependency manifest, export validation and hosted CI.
- **Device-checked:** Shizuku recovery, MacroDroid shell execution, core controller/monitor behavior, Security Escalation video attachment and one scoped global-preservation test.
- **Still pending:** Safe Security Monitor and Backup Manager device checks, Action Block import/linkage verification, broader global-preservation testing, and a distributable package with safe migration.
- **Release note:** Passing tests and export validation do not certify device import, permissions or runtime behavior.


## M0 — Repository and web foundation
- [x] Offline project homepage and responsive styling
- [x] Browser-based setup wizard
- [x] Standard, Shizuku and Root access-method selection
- [x] Local setup-profile export
- [x] Capability metadata
- [x] Read-only ADB preflight scaffold
- [x] Automated unit tests
- [x] GitHub Actions CI workflow
- [x] First successful hosted CI run

## M1 — Device and MacroDroid baseline
- [x] MacroDroid version 6+ application-configuration manifest
- [x] Shared 16-global-variable contract (12 active, 4 reserved)
- [x] Global-variable conflict and migration safety rules
- [x] Wizard review for app configuration and shared globals
- [ ] Verify setting labels and behavior across representative MacroDroid 6+ releases and license tiers
- [x] Define Android/API-level capability matrix
- [x] Define privacy-safe read-only inventory schema and capture procedure
- [ ] Capture and verify a target-device inventory
- [x] Xiaomi HyperOS/MIUI device-specific setup notes
- [x] Document Shizuku startup and reboot recovery requirements
- [x] Validate Shizuku startup and reboot recovery on a Xiaomi/Redmi Android 16 target device
- [x] Verify MacroDroid Shizuku shell execution before and after reboot recovery

## M2 — Safe bootstrap
- [ ] ADB preflight and explicit command preview
- [ ] Shizuku authorization checks
- [ ] Root capability detection
- [ ] Per-operation permission matrix
- [ ] Dry-run, confirmation, execution and post-check contracts

## M3 — Macro suite integration
- [x] Draft import-order/dependency manifest aligned with the current seven-macro collection
- [x] Add six reusable Action Block exports and embedded macro dependencies
- [ ] Verify standalone and embedded Action Block import/linkage on the target device
- [x] Custom dependency validation for exported macro JSON
- [x] Validate all seven complete macro exports with the current MacroDroid macro validator
- [ ] Verify Security Monitor import/configuration safely on-device
- [ ] Verify Backup Manager import, permissions and a non-empty backup on-device
- [x] Verify global-variable import preservation for a disposable Integer variable using Add
- [ ] Expand global-variable preservation checks to additional variable types and supported import paths
- [x] Add a reproducible manual setup bundle with seven macros, six Action Blocks and setup guides
- [ ] Complete target-device verification and broader global-variable preservation checks before a public release
- [ ] Preserve existing user customizations

## M4 — Integrations and migration
- [x] General integrations manifest and guided email/cloud/plugin/webhook setup
- [x] Credential, TLS, authorization and export-sanitization safeguards
- [ ] Provider-specific email guides and on-device test workflow
- [ ] Provider-specific cloud and plugin compatibility notes
- [ ] Backup and restore workflow
- [ ] Device-to-device migration report

## Current working scope

The homepage and browser wizard are usable as an offline guide. The wizard builds checklists and exports a local profile; it does not configure Android or MacroDroid automatically. The macro dependency map is documentation and validation metadata, not a verified import archive.

The dependency manifest documents seven macro exports and six reusable Action Blocks. The export validator checks the seven macro exports; separate regression tests check the standalone Action Block files, sanitized variable snapshots and embedded links. All seven macro exports pass the current schema/structure and dependency checks. Target-device Action Block import/linkage remains pending. These checks do not certify device import, permissions or runtime behavior.

Shizuku's wireless-debugging startup, post-reboot recovery and MacroDroid shell execution have been exercised on one Xiaomi/Redmi Android 16 device. A disposable Integer global was also confirmed to retain its value through one ZIP Add import. These are scoped target-device checks, not broad compatibility certification.

## Acceptance criteria

- No secrets in repository, exported profile or macro package.
- No privileged command runs without explicit confirmation.
- Every operation has prerequisites, rollback guidance and a verification step.
- Missing Shizuku/root access degrades gracefully.
- Existing macros and variables are never silently overwritten.
- Tests pass before a release package is produced.
