# Security model

## Non-negotiable rules
1. Never request or store passwords, OAuth tokens, Shizuku pairing codes, ADB keys or root-manager credentials.
2. Never silently grant permissions or run privileged commands.
3. Display the exact command, target, required access and expected effect before execution.
4. Default all scripts to read-only or dry-run.
5. Require explicit confirmation immediately before any state-changing operation.
6. Verify the resulting state and explain how to undo it.
7. Do not disable Android security controls globally as a convenience workaround.

## Shizuku
Shizuku is an authorization bridge for supported APIs. It is not root. Its service lifecycle and available operations depend on Android version, manufacturer and startup method. Do not assume pairing or service state survives reboot.

## Root
Root operations must be individually justified. Avoid broad `su` shells, recursive permission changes, system partition modifications and persistent boot scripts unless a separately reviewed feature requires them.

## Setup profiles
Profiles contain only setup choices and checklist state. They must not contain device serials, account identifiers, precise location, credentials or pairing material.
