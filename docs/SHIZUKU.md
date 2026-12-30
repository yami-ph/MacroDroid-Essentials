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

Pairing normally needs to be completed once, but the wireless-debugging service must be started again after each device reboot. On some Xiaomi/Redmi devices running HyperOS, toggling Wireless debugging off and back on after reboot may be necessary before Shizuku can start. Then return to Shizuku and start the service. Do not assume that enabling Wireless debugging alone has started Shizuku.

### Non-rooted Android 10 and older: Computer-assisted ADB

Use the official Shizuku instructions for the supported computer-assisted startup flow. The service must be started again after reboot. This route requires a computer and ADB.

### Rooted devices

Shizuku can be started through its root method. Grant root only to the authentic Shizuku application and review the root manager's authorization record. Root startup is a separate method; it is not required for the wireless-debugging setup.

## MacroDroid integration verification

A Shizuku service showing as running, or MacroDroid appearing in Shizuku's application-management list, does not by itself prove that a MacroDroid action can use Shizuku.

Where the installed MacroDroid version exposes Shizuku execution for its Shell Script action, use a temporary manual-test macro and the read-only command:

    id

Expected Shizuku execution includes uid=2000(shell) and context=u:r:shell:s0. Ordinary app execution instead reports the MacroDroid app UID and an untrusted_app context. Do not enable root for this test. A root-mode failure on a non-rooted device is expected and is not a Shizuku failure.

Remove or disable the temporary test macro after verification. The id command only identifies the execution context; it does not prove that every privileged Android operation or API is available. Test each intended operation separately and follow its own permission requirements.

## Safety and limitations

- Shizuku does not grant every Android permission and cannot bypass user-consent screens universally.
- Only applications built to use Shizuku can access its supported APIs.
- Authorization should be limited to trusted apps and revoked when no longer needed.
- Never share pairing codes, ADB private keys or authorization material.
- Do not treat a running Shizuku service as proof that a particular MacroDroid action is supported.
- Do not run destructive shell commands as a connectivity test.

## Reboot verification

After every reboot, check Shizuku's service status before relying on dependent workflows. With wireless-debugging startup, expect the service to be stopped until it is started again. On affected Xiaomi/HyperOS devices, toggle Wireless debugging off and on if necessary, then start Shizuku. Finally, rerun a harmless operation-level test such as id and confirm the expected execution identity.

Official guide: [Shizuku user manual](https://shizuku.rikka.app/guide/setup/).
