# Macro collection dependency and import order

The current foundation contains five device-tested macros. Their dependency map is recorded in config/macro-dependencies.json.

This manifest is intentionally marked draft-needs-export-verification. Device-side functionality has been tested, but the original exports have not yet been schema-validated as a distributable collection. Do not treat this manifest as an import package.

## Recommended installation order

1. Back up MacroDroid.
2. Review the shared global-variable contract and create only missing variables after conflict review.
3. Import the Master Automation Controller and Notification Manager.
4. Import Battery Monitor and Network Monitor.
5. Import Security Monitor after importing and testing the corrected master/security constraints.
6. Verify every macro's enabled state, category, trigger/action configuration and global references before enabling the collection.

The controllers are installed before their dependent automations so the user can control the master and notification switches before enabling the monitors.

## Current macro dependency map

| Macro | Category | Reads | Writes |
|---|---|---|---|
| 01 Battery Monitor | Battery | g_master_enabled | g_charging |
| 02 Network Monitor | Connectivity | g_master_enabled, g_network_type | g_network_type, g_wifi_connected |
| 03 Security Monitor | Security | g_master_enabled, g_security_enabled | g_last_security_event |
| 04 Master Automation Controller | System | — | g_master_enabled |
| 05 Notification Manager | System | — | g_notifications_enabled |

These dependencies are a starting map based on the existing tested foundation. Confirm every read and write against the actual exported macro before packaging.

## Release blockers

- Verify MacroDroid's behavior when importing macros that reference same-name global variables. Never assume import preserves existing values.
- Validate each complete macro export against the current MacroDroid schema.
- Security Monitor requires both g_master_enabled and g_security_enabled. Its critical security alerts intentionally remain independent of g_notifications_enabled.
- Determine which future modules will use currently reserved globals such as g_battery_saver_active, g_last_alert_time, g_last_backup_time and g_automation_status.
- Preserve existing macro customizations and do not silently replace same-name macros.

Each macro must include its MacroDroid category, declare its global dependencies and be tested on the target device before a collection release.
