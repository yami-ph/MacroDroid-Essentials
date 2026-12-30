# Macro collection dependency and import order

The current foundation contains five macros with a dependency map checked against the exported macro JSON. Four macros have confirmed device behavior. The corrected Security Monitor still needs a safe import/configuration check.

All five complete `.macro` exports have passed the current MacroDroid macro validator, including export structure, feature class types, control-flow balance and variable references. Device import verification is still separate; do not treat this repository as a finished import package.

## Recommended installation order

1. Back up MacroDroid.
2. Review the shared global-variable contract and create only missing variables after conflict review.
3. Import the Master Automation Controller and Notification Manager.
4. Import Battery Monitor and Network Monitor.
5. Review the corrected Security Monitor configuration before enabling it. Do not test it by intentionally failing device unlocks.
6. Verify every macro's enabled state, category, trigger/action configuration and global references before enabling the collection.

The controllers are installed before their dependent automations so the user can control the master and notification switches before enabling the monitors.

## Security Monitor email setup

The reusable failed-login HTML body is maintained separately at [the security-alert email template](templates/failed-login-security-alert.html). Follow the [Gmail SMTP and security-alert email setup guide](EMAIL-SETUP.md) to configure the sender, recipient alias, SMTP authentication, public-IP lookup and photo attachment.

The documented Gmail example (`smtp.gmail.com:587`, STARTTLS enabled) was confirmed working by the maintainer on one device. Do not copy personal account addresses or credentials into distributable exports. The HTML body includes a clickable map link; verify the link and attached photo independently with a harmless test email.

## Current macro dependency map

| Macro | Category | Reads | Writes | Device status |
|---|---|---|---|---|
| 01 Battery Monitor | Battery | g_master_enabled | g_charging | Tested |
| 02 Network Monitor | Connectivity | g_master_enabled, g_network_type | g_network_type, g_wifi_connected | Tested |
| 03 Security Monitor | Security | g_master_enabled, g_security_enabled | g_last_security_event | Corrected import check pending |
| 04 Master Automation Controller | System | — | g_master_enabled | Tested |
| 05 Notification Manager | System | — | g_notifications_enabled | Tested |

## Global-variable preservation

- Back up MacroDroid before changing the global-variable set.
- Review existing variables by exact name and type.
- Create only missing variables after review.
- Never assume importing a macro or same-name variable preserves or merges existing values.
- A target-device test on 2026-12-30 confirmed that `g_test_import_preserve` (Integer, value `731942`) remained present with the same value after importing the nine-macro ZIP using **Add**. This verifies only that variable and import path; test other types and import modes before distributing a globals package.
- Do not overwrite or change the type/value of an existing user variable as part of setup.

## Release blockers

- Expand global-variable preservation checks to additional variable types and supported import paths. The completed Add test is recorded in [the target-device verification record](DEVICE-VERIFICATION.md); never assume untested import modes preserve values.
- Security Monitor requires both g_master_enabled and g_security_enabled. Its critical security alerts intentionally remain independent of g_notifications_enabled.
- Determine which future modules will use currently reserved globals such as g_battery_saver_active, g_last_alert_time, g_last_backup_time and g_automation_status.
- Preserve existing macro customizations and do not silently replace same-name macros.

Each macro must include its MacroDroid category, declare its global dependencies and be tested on the target device before a collection release.
