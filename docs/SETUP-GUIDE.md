# Beginner setup guide

This guide walks through the seven MacroDroid Essentials macros on MacroDroid 6 and newer. Setup is manual: this repository does not grant Android permissions, create globals or import macros automatically.

## TL;DR

1. Back up your existing MacroDroid configuration.
2. Review the 16 shared globals (12 active, 4 reserved); preserve existing values and resolve type conflicts before importing.
3. Import the macros in numeric order: **01 → 02 → 03 → 04 → 05 → 06 → 07**.
4. Review the six reusable Action Blocks. Macro exports embed the definitions they call; standalone Action Block files are optional separate imports.
5. Configure permissions, `default_path` and security email placeholders before enabling the relevant features.
6. Keep Security Monitor, Security Escalation and Backup Manager disabled during review. Verify Backup Manager creates a non-empty `.mdr` file before relying on it.

Pro is not a project-wide requirement. Individual MacroDroid features may have separate license or Android-version requirements; follow feature-specific prompts shown by your installed version.

## Before you begin

- Install MacroDroid 6 or newer and open it once.
- Download the seven `.macro` files from [macros/exports](../macros/exports/).
- Review the six standalone `.ablock` files in [action-blocks/exports](../action-blocks/exports/). They are provided for separate reuse; you do not need to import duplicate copies when the embedded Action Blocks arrive with the macros.
- Back up your existing MacroDroid configuration.
- Review [the shared global-variable manifest](../config/global-variables.json) and [the dependency map](../config/macro-dependencies.json).
- Decide which trusted email address should receive security alerts. Keep your SMTP App Password private.

## Action Block exports

Six reusable Action Blocks are included. Five are called by the seven core macros; AB-03 is a standalone device-information utility.

| Action Block | Used by |
|---|---|
| AB-01 — Ensure MacroDroid Subfolder | Security Monitor, Security Escalation, Backup Manager |
| AB-02 — Collect Public Network Information | Security Monitor |
| AB-03 — Collect Local Device Information | Standalone reusable utility |
| AB-04 — Collect Network States | Network Monitor |
| AB-05 — Collect Device Location | Security Monitor |
| AB-06 — Deliver Alert | Battery Monitor |

The macro exports contain embedded definitions for the Action Blocks they call. The standalone `.ablock` files are optional reusable copies. Import them separately only when needed, and avoid duplicate Action Blocks with the same names. AB-06 reads `g_speech_muted`; the optional Speech Mute companion macro is outside the seven-macro release, and the default value `false` leaves speech enabled. Verify import/linkage on the target device before relying on the collection.

## 1. Review shared global variables

The collection defines 16 shared globals: 12 active and 4 reserved. Compare the names and types in the manifest with the variables already present in MacroDroid before importing.

Active variables:

| Variable | Type | Purpose |
|---|---|---|
| `g_master_enabled` | Boolean | Master automation switch |
| `g_security_enabled` | Boolean | Enables or disables security macros |
| `g_notifications_enabled` | Boolean | Optional on-device notifications |
| `g_charging` | Boolean | Current charging state |
| `g_wifi_connected` | Boolean | Actual Wi-Fi connection state |
| `g_mobile_data_enabled` | Boolean | Mobile-data switch state |
| `g_network_available` | Boolean | Internet connectivity-check result |
| `g_network_type` | String | Active network transport |
| `g_last_security_event` | String | Latest failed-unlock event record |
| `public_ip` | String | Public IP returned by the shared security lookup Action Block |
| `default_path` | String | User-configured writable base directory for shared file and backup actions |
| `g_speech_muted` | Boolean | Suppresses spoken Essentials alerts when enabled |

Four variables remain reserved: `g_battery_saver_active`, `g_last_alert_time`, `g_last_backup_time` and `g_automation_status`. Do not create reserved variables unless a selected feature needs them.

Create only missing active variables. Set `default_path` to the writable MacroDroid root directory, including a trailing slash (for example, `/storage/emulated/0/MacroDroid/`), before enabling macros that use shared file paths. If a same-name variable already exists with a different type, stop and resolve the conflict manually. Never reset an existing value just to match a default.

## 2. Import the macros in numeric order

Use MacroDroid's Import function. Import one macro at a time and, after each import, check its name, category and enabled state. Do not replace an existing customized macro without reviewing the conflict.

1. **01 - Battery Monitor** — Battery
2. **02 - Network Monitor** — Connectivity
3. **03 - Security Monitor** — Security
4. **04 - Security Escalation** — Security
5. **05 - Master Automation Controller** — Quick Setting Tiles
6. **06 - Notification Manager** — Notifications
7. **07 - Backup Manager** — Backup

The numeric filenames are the installation order. The shared global foundation is reviewed first because the macros depend on its variables. Security Escalation follows Security Monitor because it is the second stage of the security workflow. The two controllers are installed later in the sequence, but keep the dependent automations disabled until the controllers and shared switches have been checked.

The public Security Monitor, Security Escalation and Backup Manager exports are disabled by default. Keep them disabled while reviewing permissions, paths and email configuration; enable each only after its checks pass.

## 3. Add the Quick Settings tiles

Add the MacroDroid Quick Settings tiles to Android's Quick Settings panel using the panel's Edit option.

- **Master Control** toggles `g_master_enabled`. Turn this off to pause dependent automations.
- **Notifications** toggles `g_notifications_enabled`. This controls optional on-device notifications; it does not turn off security email delivery.
- **Backup Manager** uses Tile 3 as a non-toggle tile; long-press it to create a manual backup.

After adding the controller tiles, test each by switching it on and off and confirming that the corresponding global value and tile state stay synchronized.

## 4. Review permissions

Grant only the permissions required by the macros you enable. Labels and prompts vary by Android version and manufacturer.

| Macro | Access to review |
|---|---|
| Battery Monitor | Battery-state access and notification permission if notifications are desired |
| Network Monitor | Wi-Fi/network state and mobile-data state access as requested by MacroDroid |
| Security Monitor | Failed-unlock trigger support, location, camera, notifications and MacroDroid All Files Access for folder creation/photo storage |
| Security Escalation | Failed-unlock trigger support, camera and MacroDroid All Files Access for folder creation and MP4 storage/attachment |
| Backup Manager | MacroDroid All Files Access and writable access to the `default_path/Backups` destination |

Keep MacroDroid allowed to run in the background if your Android device offers battery/background restriction settings. Xiaomi/HyperOS devices may require additional background and autostart review; see the [Xiaomi guide](XIAOMI-HYPEROS.md).

## 5. Configure security email

Both security macros use separate email actions. Each export contains explicit placeholders: replace `[SENDER_EMAIL]` and `[RECIPIENT_EMAIL]` in the corresponding Send Email action with your own addresses before enabling either macro. The repository intentionally does not publish personal email addresses or SMTP credentials.

The maintainer-tested Gmail example is:

- Server: `smtp.gmail.com`
- Port: `587`
- Security: STARTTLS enabled
- Authentication: enabled
- Username: your full Gmail address
- Password: a Google App Password, not your normal Google password

Follow the [Gmail SMTP setup guide](EMAIL-SETUP.md) for App Password instructions and a safe test procedure. Never put the App Password in a macro export, repository, screenshot or support message.

The Security Monitor email attaches a photo and includes device/location information. Security Escalation attaches a 30-second SD-quality MP4. Keep the actual file comfortably below the provider's 10 MB limit because MIME encoding adds overhead. Send only to an inbox you control.

## 6. Safe verification

- Toggle Master Control on/off and confirm dependent automations are gated by it.
- Toggle Notifications on/off and confirm optional security notifications follow the setting.
- Check Battery Monitor while charging and unplugging; observe the charging-state global and milestone behavior without deliberately heating the device.
- Toggle Wi-Fi and mobile data independently. Check `g_wifi_connected`, `g_mobile_data_enabled`, `g_network_type` and `g_network_available`. Internet reachability can update with a delay.
- Test SMTP with a harmless test message and verify HTML rendering and attachments.
- Do not intentionally fail device unlocks to test Security Monitor or Security Escalation. Keep both disabled during safe import/configuration review. Use only an authorized, controlled test method if one is available.

## 7. Configure Backup Manager

Grant MacroDroid **All Files Access**. Set `default_path` to the writable MacroDroid root directory with a trailing slash. Import **07 - Backup Manager** and add its **Backup Manager** Quick Settings tile (Tile 3) to the panel. The macro creates a `Backups` folder under `default_path`. Long-press the tile for a manual backup; automatic backups run every Sunday at 3:00 AM. Confirm that a timestamped, non-empty `.mdr` file appears before relying on the feature. The export includes **all macros on the device**, not just Essentials.

The current export is unencrypted and may contain sensitive macro settings, including SMTP credentials. Keep the backup in private local storage, protect it with your device's security, and do not upload it to a public repository or share it. Test restore only with care: importing an export can add or change macros and settings.

## Privacy and troubleshooting

Security emails can contain a photo, device name, timestamp, GPS coordinates, Wi-Fi name and public IP address. Keep the recipient private and protect the mailbox with strong authentication.

If an alert does not arrive, check internet access, SMTP host/port/STARTTLS settings, App Password, recipient, MacroDroid background access and relevant permissions. Security Monitor and Security Escalation create an `intruders` folder under `default_path` before saving evidence; if a photo or video is missing, check camera permission, All Files Access and the saved file path.

If a macro imports but does not run, check that it is enabled, its master/security constraints are true, required permissions are granted and the trigger is supported by the installed MacroDroid/Android version. Schema validation alone does not confirm runtime compatibility.
