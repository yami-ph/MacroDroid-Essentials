# Macro collection dependency and import order

The collection contains seven macros and six reusable Action Blocks. Import order follows the numeric macro filenames so that the guide, package contents and file names are easy to follow.

## TL;DR

- Back up MacroDroid and review the **16 shared globals** (12 active, 4 reserved).
- Review/create only the missing active globals first; preserve existing values and resolve type conflicts manually.
- Import macros in numeric order: **01 → 02 → 03 → 04 → 05 → 06 → 07**.
- Macro exports embed the Action Block definitions they call. The six standalone Action Block files are optional reusable copies, not a separate prerequisite.
- Configure security email placeholders and required permissions before enabling security features.
- Keep Security Monitor, Security Escalation and Backup Manager disabled during initial inspection.
- All seven exports pass macro validation, but that does **not** prove successful device import or runtime behavior.

## Recommended installation order

1. **Back up MacroDroid.** Keep the backup private and confirm that it is non-empty.
2. **Review shared globals.** Compare the 16-variable contract (12 active, 4 reserved) with existing variables. Create only missing active variables; resolve same-name type conflicts manually and preserve existing values. Set `default_path` to the writable MacroDroid root with a trailing slash before enabling path-dependent macros.
3. **01 - Battery Monitor.** Import `01_-_Battery_Monitor.macro`.
4. **02 - Network Monitor.** Import `02_-_Network_Monitor.macro`.
5. **03 - Security Monitor.** Import `03_-_Security_Monitor.macro`; keep disabled while reviewing location, camera, file and email settings.
6. **04 - Security Escalation.** Import `04_-_Security_Escalation.macro`; keep disabled while reviewing video storage and email settings.
7. **05 - Master Automation Controller.** Import `05_-_Master_Automation_Controller.macro` and add its Quick Settings tile.
8. **06 - Notification Manager.** Import `06_-_Notification_Manager.macro` and add its Quick Settings tile.
9. **07 - Backup Manager.** Import `07_-_Backup_Manager.macro` after reviewing All Files Access and the `default_path/Backups` destination.
10. **Review the complete setup.** Check every macro's enabled state, category, triggers, actions, constraints and global references before enabling the collection.

The sequence is deliberately numeric. MacroDroid does not require the master and notification controller macros to be imported first for the other macros' Action Block definitions to resolve: each macro export carries embedded definitions for the Action Blocks it calls. However, keep dependent macros disabled until the master/notification controls have been installed and checked. Security Escalation remains after Security Monitor because it is the second stage of the security workflow.

**Safe import defaults:** Security Monitor, Security Escalation and Backup Manager are disabled in the public exports. Leave them disabled while reviewing permissions, security email settings and backup destination; enable them only after verification.

## Action Block dependencies

Six standalone `.ablock` exports are included under [action-blocks/exports](../action-blocks/exports/). Macro exports embed the definitions they call, so standalone imports are optional and should not create duplicate Action Blocks.

| Action Block | Used by | Purpose |
|---|---|---|
| AB-01 — Ensure MacroDroid Subfolder | 03, 04, 07 | Creates a requested subfolder under `default_path`. |
| AB-02 — Collect Public Network Information | 03 | Returns public IP and IP-derived city, country and flag. |
| AB-03 — Collect Local Device Information | Optional standalone utility | Returns local device details; not called by the current seven macros. |
| AB-04 — Collect Network States | 02 | Collects Wi-Fi, mobile-data and internet-reachability state. |
| AB-05 — Collect Device Location | 03 | Returns fresh GPS coordinates, accuracy, timestamp and map link. |
| AB-06 — Deliver Alert | 01 | Speaks alerts or displays a notification according to call and speech-mute state. |

AB-06 reads `g_speech_muted`. The optional Speech Mute companion macro is not part of the seven-macro release; `g_speech_muted` defaults to `false`. Verify embedded and standalone Action Block import/linkage on the target device. Do not import duplicate copies if the corresponding Action Blocks are already present.

## Current macro dependency map

| Macro | Category | Shared globals read | Shared globals written | Device status |
|---|---|---|---|---|
| 01 Battery Monitor | Battery | g_charging, g_master_enabled | g_charging | Tested |
| 02 Network Monitor | Connectivity | g_master_enabled | g_mobile_data_enabled, g_network_available, g_network_type, g_wifi_connected | Tested |
| 03 Security Monitor | Security | g_master_enabled, g_notifications_enabled, g_security_enabled | g_last_security_event; public_ip is populated through the shared lookup Action Block | Safe import/configuration check pending |
| 04 Security Escalation | Security | g_master_enabled, g_notifications_enabled, g_security_enabled | — | Video and attachment tested |
| 05 Master Automation Controller | Quick Setting Tiles | — | g_master_enabled | Tested |
| 06 Notification Manager | Notifications | — | g_notifications_enabled | Tested |
| 07 Backup Manager | Backup | g_notifications_enabled | — | Device test pending |

## Global-variable preservation

- Back up MacroDroid before changing the global-variable set.
- Review existing variables by exact name and type.
- Create only missing active variables after review.
- Never assume importing a macro or same-name variable preserves or merges existing values.
- A target-device test on 2026-12-30 confirmed that `g_test_import_preserve` (Integer, value `731942`) remained present with the same value after importing the nine-macro ZIP using **Add**. This verifies only that variable and import path; test other types and import modes before distributing a globals package.
- Do not overwrite or change the type/value of an existing user variable as part of setup.

## Security email setup

The reusable failed-login HTML body is maintained separately at [the security-alert email template](../templates/failed-login-security-alert.html). Follow the [Gmail SMTP and security-alert email setup guide](EMAIL-SETUP.md) to configure the sender, recipient alias, SMTP authentication, public-IP lookup and photo attachment.

The tested Gmail example is `smtp.gmail.com:587` with STARTTLS enabled. Both security exports use the literal placeholders `[SENDER_EMAIL]` and `[RECIPIENT_EMAIL]`. Replace them in each Send Email action with the intended addresses before enabling. Never publish SMTP passwords or App Passwords. The Security Monitor email includes a clickable map link and a captured photo. Security Escalation sends a separate email with its 30-second SD-quality MP4 attached. Keep the actual attachment comfortably below the provider's 10 MB limit because MIME encoding adds overhead.

## Release blockers

- Review and configure personal sender/recipient addresses in both security exports before public distribution.
- Safely import and inspect Security Monitor on the target device; keep it disabled during review and do not induce failed unlock attempts.
- Import and verify Backup Manager permissions, destination and a non-empty backup on-device.
- Verify standalone and embedded Action Block import/linkage on the target device.
- Expand global-variable preservation checks to additional variable types and supported import paths. The completed Add test is recorded in [the target-device verification record](DEVICE-VERIFICATION.md).
- Resolve same-name global type conflicts manually; preserve existing macro customizations and do not silently replace same-name macros.

## Backup Manager

**07 - Backup Manager** exports every macro currently stored in MacroDroid, including macros outside Essentials. It runs every Sunday at 3:00 AM and can also be run manually by long-pressing its Quick Settings tile (Tile 3). The destination is `default_path/Backups`; set `default_path` to the MacroDroid root with a trailing slash to use `MacroDroid/Backups`. AB-01 creates the missing `Backups` folder before export. Grant MacroDroid All Files Access. Each export uses a timestamped `.mdr` filename so earlier backups are retained. The current export is unencrypted and may contain SMTP credentials or other sensitive macro settings. Keep it local and private; do not upload it to a public repository or share it. See [Backup and restore guide](BACKUP-RESTORE.md).
