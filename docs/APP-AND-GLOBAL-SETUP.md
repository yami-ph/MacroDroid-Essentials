# MacroDroid application and shared-variable baseline

This release defines two declarative manifests for MacroDroid version 6 and newer. They are setup references, not executable installers. Pro is not required for the Essentials baseline; individual features may have separate license requirements.

## Application configuration

`config/app-configuration.json` groups the first-run review into:
- MacroDroid version 6+ verification and optional review of license-dependent features.
- Background/startup, battery, notification channels, logs and macro defaults.
- Android permission and special-access review.
- Backup creation and verification.

Items are intentionally manual because settings and permission labels vary across Android releases and manufacturers. Optional access should be granted only when an enabled macro needs it.

## Shared global variables

`config/global-variables.json` defines the shared 14-variable contract. Ten variables are active in the current seven-macro set; four are reserved for future modules and should not be created until a selected feature requires them.

| Name | Type | Status | Initial value |
|---|---|---|
| `g_master_enabled` | Boolean | Active | `true` |
| `g_security_enabled` | Boolean | Active | `true` |
| `g_notifications_enabled` | Boolean | Active | `true` |
| `g_battery_saver_active` | Boolean | Reserved | `false` (do not create yet) |
| `g_charging` | Boolean | Active | `false` |
| `g_wifi_connected` | Boolean | Active | `false` |
| `g_network_type` | String | Active | `Unknown` |
| `g_mobile_data_enabled` | Boolean | Active | `false` |
| `g_network_available` | Boolean | Active | `false` |
| `public_ip` | String | Active | `Unavailable` |
| `g_last_alert_time` | Integer | Reserved | `0` (do not create yet) |
| `g_last_backup_time` | Integer | Reserved | `0` (do not create yet) |
| `g_last_security_event` | String | Active | empty |
| `g_automation_status` | String | Reserved | `Normal` (do not create yet) |

### Import and migration safety

- Back up MacroDroid before importing any macro or variable.
- Create an active global only when it is missing and the user approves.
- Keep reserved globals in the contract for compatibility, but do not create them during initial setup unless a selected feature requires one.
- Never overwrite a same-name variable's current value.
- Never silently change an existing variable's type.
- Show conflicts for manual resolution; do not reset variables during migration.
- Local variables are declared only in the macros that need them. They are not a separate global import collection.

The seven current macro exports are maintained in `macros/exports/` and are independently checked by the MacroDroid macro validator. The manifests remain setup references, not automatic installers.
