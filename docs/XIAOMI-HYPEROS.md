# Xiaomi HyperOS / MIUI setup notes

Xiaomi's HyperOS and MIUI releases can add manufacturer-specific battery, startup and background restrictions. Menu names and available controls vary by device, region and OS release; use Settings search when a path differs.

## Review only what your enabled workflows need

- **Autostart:** Check whether MacroDroid or a trusted companion needs the manufacturer's autostart permission.
- **Battery management:** Review the app-specific battery mode and background restrictions. Choose the least restrictive setting that is necessary for the workflows you actually use.
- **Background operation:** Check whether the system pauses or restricts MacroDroid after screen-off, app switching or extended idle time.
- **Recent apps:** If your release provides an app-lock option in Recents, decide whether it is needed for reliability; it is not a substitute for Android permissions.
- **Notifications:** Allow the notification categories needed for MacroDroid's service and your selected automations.
- **Special access:** Review Accessibility, Notification access, Usage access, exact alarms, overlay, location and nearby-device access individually.

## Shizuku on Xiaomi devices

For the wireless-debugging route, complete Android's normal pairing process and start the Shizuku service. After reboot, verify service state and start it again if required. Xiaomi background-management settings may affect how reliably the Shizuku app remains available, so verify the service after screen-off and after reboot.

## Verification checklist

1. Confirm MacroDroid's required Android permissions.
2. Confirm any required Xiaomi autostart/background settings.
3. Test a harmless macro while the screen is on.
4. Test again after the screen has been off for a while.
5. Reboot and verify MacroDroid and Shizuku separately.
6. Check MacroDroid's System Log and Android battery/permission settings if a trigger is missed.

Do not disable security features globally, grant unrelated permissions or change every app's battery policy as a blanket workaround. Record which individual setting solved a verified problem so it can be reproduced on another device.
