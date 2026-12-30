# Continuous integration

GitHub Actions runs the same baseline checks used by the local checkpoint.

## Workflow

`.github/workflows/ci.yml` runs on:
- Pushes to `main` and `feature/**` branches.
- Pull requests targeting `main`.
- Manual dispatch from the Actions tab.

The job uses Ubuntu, Python 3.12 and Node.js 22. It checks:
1. Python unit tests.
2. Capability JSON parsing.
3. Shell syntax for the checkpoint and ADB preflight scripts.
4. Wizard JavaScript syntax.

No secrets, repository write permissions, Android emulator, ADB device, root access or Shizuku service are required.

## Local equivalent

Run:

```sh
sh scripts/checkpoint.sh
```

Node.js is optional in the local checkpoint; GitHub Actions installs it so JavaScript syntax is always checked in CI.

## Status interpretation

A workflow file being present does not mean hosted CI has passed. Confirm the latest run in the Actions tab. A green run is required before treating hosted CI as verified.
