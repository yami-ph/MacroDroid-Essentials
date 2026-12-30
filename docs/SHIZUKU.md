# Shizuku setup guide

Shizuku is the recommended advanced path for non-rooted devices when a selected operation is supported. It is an authorization bridge for compatible apps and APIs, not root and not a universal permission bypass.

## Startup methods

### Non-rooted Android 11 and newer: Wireless debugging

1. Install Shizuku from its official distribution source.
2. Enable Android Developer options and Wireless debugging.
3. Start pairing from Shizuku and choose the system's pairing-code flow.
4. Enter the pairing code into Shizuku's pairing notification or screen.
5. Start the Shizuku service from the app.
6. Authorize only the trusted helper or application that needs Shizuku.
7. Verify the service is running and test the specific supported operation.

Pairing normally needs to be completed once, but the wireless-debugging service must be started again after each device reboot. If startup fails, toggle Wireless debugging off and on and retry.

### Non-rooted Android 10 and older: Computer-assisted ADB

Use the official Shizuku instructions for the supported computer-assisted startup flow. The service must be started again after reboot. This route requires a computer and ADB.

### Rooted devices

Shizuku can be started through its root method. Grant root only to the authentic Shizuku application and review the root manager's authorization record.

## Safety and limitations

- Shizuku does not grant every Android permission and cannot bypass user-consent screens universally.
- Only applications built to use Shizuku can access its supported APIs.
- Authorization should be limited to trusted apps and revoked when no longer needed.
- Never share pairing codes, ADB private keys or authorization material.
- Do not treat a running Shizuku service as proof that a particular MacroDroid action is supported.

## Reboot verification

After every reboot, check Shizuku's service status before relying on dependent workflows. Test the actual operation that needs Shizuku; do not infer capability from service status alone.

Official guide: [Shizuku user manual](https://shizuku.rikka.app/guide/setup/).
