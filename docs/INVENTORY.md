# Read-only device inventory

The inventory is a planning and conflict-detection aid. It records configuration metadata without copying macro contents, current global values or credentials.

Schema: `config/device-inventory.schema.json`.

## What to record

- Device manufacturer, model, Android version and API level.
- MacroDroid version and broad license tier only; never record account details.
- Whether Root, Shizuku and ADB are available.
- Relevant permission states: granted, denied, not applicable or unknown.
- Macro names, categories, enabled state, trigger/action counts and referenced global names.
- Global variable names and types only.
- Whether email, cloud, plugin or webhook integrations are configured; provider name is optional.
- Whether a backup was created, verified and saved somewhere known.

## How to collect it safely

1. Open MacroDroid and review the macro list. Record metadata only; do not copy action contents, trigger payloads, notification text or embedded URLs.
2. Review global variables and record each name and type. Do not record current values.
3. Review the Android permission and special-access screens for MacroDroid.
4. Review installed plugins and integrations without exporting credentials or account identifiers.
5. Create a MacroDroid backup and verify that the backup file can be located.
6. Complete the inventory locally and use it to compare the target device before importing Essentials.

MacroDroid's private app database is not read or modified by this inventory procedure. Do not attempt to extract private databases or bypass Android app sandboxing. ADB preflight remains a separate, read-only device-connectivity check.

## Privacy restrictions

Never include:
- IMEI, serial number, Android ID, phone number or account email.
- Passwords, app passwords, OAuth tokens, API keys, webhook URLs or signed links.
- Global variable values.
- Macro action bodies, notification contents, message bodies or location history.
- Backup file contents.

Macro names and plugin names can still reveal personal information. Keep a full inventory local to the device owner; share only a reviewed, redacted copy.

## Comparing devices

Before migration, compare:
- MacroDroid version and license-dependent features.
- Android API level and manufacturer restrictions.
- Existing macro names and enabled state.
- Global variable names and types.
- Permission and special-access state.
- Integration availability and authentication state.

Resolve same-name global type conflicts manually. Preserve existing values and macro customizations. Never use an inventory report as permission to overwrite a device configuration.
