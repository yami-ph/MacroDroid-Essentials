# Macro collection dependency and import order

The current foundation contains seven macros. Five have recorded device behavior checks: Battery Monitor, Network Monitor, both Quick Settings controllers and Security Escalation (including its video attachment). Security Monitor and Backup Manager still need device import/configuration checks.

## TL;DR

- Back up MacroDroid and review the **16 shared globals** (12 active, 4 reserved).
- Import in this order: **05 Master Controller → 06 Notification Manager → 01 Battery → 02 Network → 03 Security Monitor → 04 Security Escalation → 07 Backup Manager**.
- Configure security email placeholders and required permissions before enabling security features.
- Keep Security Monitor disabled during initial inspection; verify Backup Manager creates a non-empty backup.
- All seven exports pass macro validation, but that does **not** prove successful device import or runtime behavior.

All seven complete `.macro` exports passed the current MacroDroid macro validator, including export structure, feature class types, control-flow balance and declared variable references. Schema validation does not prove device import behavior, permissions or runtime behavior.

## Recommended installation order

1. Back up MacroDroid.
2. Review the 16-variable shared global contract (12 active, 4 reserved). Create only missing active variables after conflict review; preserve existing values and types.
3. Import **05 - Master Automation Controller** and add its Quick Settings tile.
4. Import **06 - Notification Manager** and add its Quick Settings tile.
5. Import **01 - Battery Monitor**.
6. Import **02 - Network Monitor**.
7. Configure and import **03 - Security Monitor**.
8. Import **04 - Security Escalation** after Security Monitor.
9. Import **07 - Backup Manager** after reviewing and granting All Files Access; verify its destination and a non-empty backup.
10. Review every macro's enabled state, category, triggers, actions, constraints and global references before enabling the collection.

The two controllers are installed first so the user can control the master and optional-notification switches before enabling the monitors. Security Escalation is installed after Security Monitor because it is the second stage of the security workflow.

**Safe import defaults:** Security Monitor, Security Escalation and Backup Manager are disabled in the public exports. Leave them disabled while reviewing permissions, security email settings and backup destination; enable them only after verification.


## Reusable Action Block dependencies

The seven macro exports embed the Action Blocks they call. Six standalone `.ablock` exports are also included under [action-blocks/exports](../action-blocks/exports/).

| Action Block | Used by | Purpose |
|---|---|---|
| AB-01 — Ensure MacroDroid Subfolder | 03, 04, 07 | Creates a requested subfolder under `default_path`. |
| AB-02 — Collect Public Network Information | 03 | Returns public IP and IP-derived city, country and flag. |
| AB-03 — Collect Local Device Information | Optional standalone utility | Returns local device details; not called by the current seven macros. |
| AB-04 — Collect Network States | 02 | Collects Wi-Fi, mobile-data and internet-reachability state. |
| AB-05 — Collect Device Location | 03 | Returns fresh GPS coordinates, accuracy, timestamp and map link. |
| AB-06 — Deliver Alert | 01 | Speaks alerts or displays a notification according to call and speech-mute state. |

AB-06 reads `g_speech_muted`. The optional Speech Mute companion macro is not part of the seven-macro release; `g_speech_muted` defaults to `false`. Standalone Action Block import and embedded dependency linkage still require target-device verification. Do not import duplicate copies if the corresponding Action Blocks are already present.
## Current macro dependency map

| Macro | Category | Shared globals read | Shared globals written | Device status |
|---|---|---|---|---|
| 01 Battery Monitor | Battery | g_charging, g_master_enabled | g_charging | Tested |
| 02 Network Monitor | Connectivity | g_master_enabled | g_mobile_data_enabled, g_network_available, g_network_type, g_wifi_connected | Tested |
| 03 Security Monitor | Security | g_master_enabled, g_notifications_enabled, g_security_enabled | g_last_security_event; public_ip is populated through the shared lookup action block | Safe import/configuration check pending |
| 04 Security Escalation | Security | g_master_enabled, g_notifications_enabled, g_security_enabled | — | Video and attachment tested |
| 05 Master Automation Controller | Quick Setting Tiles | — | g_master_enabled | Tested |
| 06 Notification Manager | Notifications | — | g_notifications_enabled | Tested |
| 07 Backup Manager | Security | g_notifications_enabled | — | Device test pending |

## Global-variable preservation

- Back up MacroDroid before changing the global-variable set.
- Review existing variables by exact name and type.
- Create only missing active variables after review.
- Never assume importing a macro or same-name variable preserves or merges existing values.
- A target-device test on 2026-12-30 confirmed that `g_test_import_preserve` (Integer, value `731942`) remained present with the same value after importing the nine-macro ZIP using **Add**. This verifies only that variable and import path; test other types and import modes before distributing a globals package.
- Do not overwrite or change the type/value of an existing user variable as part of setup.

## Security email setup

The reusable failed-login HTML body is maintained separately at [the security-alert email template](../templates/failed-login-security-alert.html). Follow the [Gmail SMTP and security-alert email setup guide](EMAIL-SETUP.md) to configure the sender, recipient alias, SMTP authentication, public-IP lookup and photo attachment.

The tested Gmail example is `smtp.gmail.com:587` with STARTTLS enabled. Both security exports now use the literal placeholders `[SENDER_EMAIL]` and `[RECIPIENT_EMAIL]`. Replace them in each Send Email action with the intended addresses before enabling. Never publish SMTP passwords or App Passwords. The Security Monitor email includes a clickable map link and a captured photo. Security Escalation sends a separate email with its 30-second SD-quality MP4 attached. SD is intentional because the SMTP service has a 10 MB limit; the previously tested file was about 8.3 MB, so check the actual file size on the target device.

## Release blockers

- Review and configure personal sender/recipient addresses in both security exports before public distribution.
- Safely import and inspect Security Monitor on the target device; keep it disabled during review and do not induce failed unlock attempts.
- Import and verify Backup Manager permissions, destination and a non-empty backup on-device.
- Expand global-variable preservation checks to additional variable types and supported import paths. The completed Add test is recorded in [the target-device verification record](DEVICE-VERIFICATION.md).
- Resolve same-name global type conflicts manually; preserve existing macro customizations and do not silently replace same-name macros.

## Backup Manager

**07 - Backup Manager** exports every macro currently stored in MacroDroid, including macros outside Essentials. It runs every Sunday at 3:00 AM and can also be run manually by long-pressing its Quick Settings tile (Tile 3). The destination is `default_path/Backups`; set `default_path` to the MacroDroid root with a trailing slash to use `MacroDroid/Backups`. AB-01 creates the missing `Backups` folder before export. Grant MacroDroid All Files Access. Each export uses a timestamped `.mdr` filename so earlier backups are retained. The current export is unencrypted and may contain SMTP credentials or other sensitive macro settings. Keep it local and private; do not upload it to a public repository or share it. See [Backup and restore guide](BACKUP-RESTORE.md).
