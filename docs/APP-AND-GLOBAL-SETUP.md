# MacroDroid application and shared-variable baseline

This guide describes the manual MacroDroid 6+ application review and the shared global-variable contract. These manifests are setup references, not executable installers. Pro is not required for the Essentials baseline; individual features may have separate license requirements.

## Application configuration

`config/app-configuration.json` groups the first-run review into:

- MacroDroid version 6+ verification and optional review of license-dependent features.
- Background/startup, battery, notification channels, logs and macro defaults.
- Android permission and special-access review.
- Backup creation and verification.

Items are intentionally manual because settings and permission labels vary across Android releases and manufacturers. Grant optional access only when an enabled macro needs it.

## Shared global variables

`config/global-variables.json` defines the current **16-variable contract: 12 active and 4 reserved**. Review the names and types against the variables already present in MacroDroid before importing macros. The shared global foundation is a review step, not a separate macro file.

| Name | Type | Status | Default if genuinely missing |
|---|---|---|---|
| `g_master_enabled` | Boolean | Active | `true` |
| `g_security_enabled` | Boolean | Active | `true` |
| `g_notifications_enabled` | Boolean | Active | `true` |
| `g_battery_saver_active` | Boolean | Reserved | `false` — do not create yet |
| `g_charging` | Boolean | Active | `false` |
| `g_wifi_connected` | Boolean | Active | `false` |
| `g_network_type` | String | Active | `Unknown` |
| `g_last_alert_time` | Integer | Reserved | `0` — do not create yet |
| `g_last_backup_time` | Integer | Reserved | `0` — do not create yet |
| `g_last_security_event` | String | Active | Empty string |
| `g_automation_status` | String | Reserved | `Normal` — do not create yet |
| `g_mobile_data_enabled` | Boolean | Active | `false` |
| `g_network_available` | Boolean | Active | `false` |
| `public_ip` | String | Active | `Unavailable` |
| `default_path` | String | Active | Empty; configure before enabling path-dependent macros |
| `g_speech_muted` | Boolean | Active | `false` |

### Import and migration safety

- Back up MacroDroid before importing any macro or changing globals.
- Create an active global only when it is missing and you approve its creation.
- Keep reserved globals in the contract for compatibility, but do not create them during initial setup unless a selected feature requires one.
- Never overwrite a same-name variable's current value.
- Never silently change an existing variable's type.
- Resolve name/type conflicts manually; do not reset variables during migration.
- Set `default_path` to a writable MacroDroid root directory and include a trailing slash (for example, `/storage/emulated/0/MacroDroid/`) before enabling macros that create folders or backups.
- Local variables are declared only in the macros that need them; they are not part of the shared global import.

## Macro import order

After reviewing the shared globals, import the seven macro exports in numeric order:

1. 01 — Battery Monitor
2. 02 — Network Monitor
3. 03 — Security Monitor
4. 04 — Security Escalation
5. 05 — Master Automation Controller
6. 06 — Notification Manager
7. 07 — Backup Manager

The macro exports embed the Action Block definitions they call. Six standalone `.ablock` files are also provided for separate reuse; avoid importing duplicate copies. Keep Security Monitor, Security Escalation and Backup Manager disabled during initial configuration review. See the [beginner setup guide](SETUP-GUIDE.md) and [macro dependency/import-order guide](MACRO-IMPORT-ORDER.md) for the complete procedure.

The seven current macro exports are maintained in `macros/exports/` and checked by the MacroDroid macro validator. The manifests remain setup references, not automatic installers.
