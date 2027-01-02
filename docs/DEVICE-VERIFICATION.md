# Target-device verification record

## Shizuku and MacroDroid — 2026-12-30

**Device context:** Xiaomi/Redmi device, Android 16. Verification was performed by the device owner. This record intentionally excludes pairing codes, identifiers and other secrets.

### Results

| Check | Observed result |
|---|---|
| Shizuku initial service state | Running |
| Startup method | Wireless debugging |
| Wireless debugging | Enabled |
| Shizuku pairing | Present in Android's paired-device list |
| MacroDroid in Shizuku application management | Listed and enabled |
| MacroDroid Shizuku Shell Script test | uid=2000(shell); context=u:r:shell:s0 |
| Ordinary non-rooted execution comparison | MacroDroid app UID; context=u:r:untrusted_app:s0:... |
| Root-mode comparison | Failed to create a root shell; expected on this non-rooted device |
| Shizuku immediately after reboot | Stopped |
| Recovery procedure | Toggle Wireless debugging off, then on; return to Shizuku |
| Shizuku after recovery | Running |
| MacroDroid Shizuku test after recovery | Again returned uid=2000(shell) and context=u:r:shell:s0 |

### Interpretation

- Wireless-debugging Shizuku startup and manual post-reboot recovery were successful on this target device.
- MacroDroid successfully executed its test Shell Script through Shizuku both before and after reboot recovery.
- The ordinary non-rooted comparison ran under the app's untrusted-app identity, distinguishing it from Shizuku shell execution.
- Root execution was unavailable. This is expected for this non-rooted setup and is not a Shizuku failure.
- The id test verifies execution identity only. It does not establish that every privileged command, Android API or MacroDroid action is supported.
- After reboot, Shizuku did not start automatically. Recovery required toggling Wireless debugging off and on, then starting Shizuku.

### Scope and limitations

This is a single-device verification, not broad compatibility certification. Results may differ across Android versions, OEM software, MacroDroid versions and Shell Script action implementations. The temporary test macro should be disabled or removed after use. No failed unlock attempts, destructive shell commands, root changes or pairing-code disclosures were part of this test.

### Follow-up

- Keep Shizuku's startup and reboot-recovery instructions explicit in the setup wizard and Xiaomi/HyperOS guide.
- Continue testing the specific Shizuku-dependent operations individually before marking them supported.
- Do not mark root capability as available on this device.

## Global-variable import preservation — 2026-12-30

**Device context:** Same Xiaomi/Redmi Android 16 target device. A MacroDroid backup was completed before testing.

| Check | Observed result |
|---|---|
| Disposable global | `g_test_import_preserve` |
| Type | Integer |
| Value before import | `731942` |
| Import source | ZIP containing 9 macros |
| Import option | **Add** |
| Global after import | Still present |
| Value after import | `731942` |

**Result:** Passed for this existing Integer variable and this Add-import flow. The test confirms that this import did not remove or change the tested global's value.

**Limitations:** This does not establish behavior for **Clear Existing and Import All**, other variable types, new-variable creation, name/type conflicts, other MacroDroid versions or every import scenario. The test is not a reason to skip a backup or conflict review. Keep automatic overwrite disabled and preserve the existing manual global-review step.

## Gmail SMTP delivery — 2026-12-30

**Device context:** Project maintainer's Xiaomi/Redmi Android 16 device. The account address and App Password are intentionally not recorded.

| Check | Observed result |
|---|---|
| SMTP host | `smtp.gmail.com` |
| Port | `587` |
| Connection security | STARTTLS enabled |
| SMTP authentication | Enabled |
| Password method | Google App Password |
| Test email delivery | Confirmed successful by the device owner |
| Recipient alias pattern | Gmail plus-addressing (for example, `username+macrodroid@gmail.com`) |

**Result:** Passed for this Gmail account and device configuration.

**Limitations:** This verifies SMTP delivery only. It does not certify other Gmail accounts, providers, networks or MacroDroid versions. HTML rendering, Magic Text substitution, map-link navigation and photo attachment must be checked separately. Do not record or publish the sender's actual address, recipient address or App Password in repository files.


## Macro and Action Block release checks — pending

The public branch now contains seven sanitized macro exports and six standalone Action Block exports. Five Action Blocks are referenced by the core macros; the macro exports also carry embedded definitions. The following checks must be completed on the target device before release.

### Safe import and linkage

- [ ] Back up the current MacroDroid configuration to a private location.
- [ ] Set `default_path` to the writable MacroDroid root directory with a trailing slash (for example, `/storage/emulated/0/MacroDroid/`).
- [ ] Import the seven macros in numeric order (01 through 07) and confirm each embedded ActionBlockAction reference resolves.
- [ ] Optionally import standalone AB-01 through AB-06 only when testing/reusing the separate exports; AB-03 is a standalone utility. Avoid duplicate Action Blocks already supplied by embedded macro definitions.
- [ ] Confirm Security Monitor, Security Escalation and Backup Manager remain disabled during configuration review.

### Non-destructive feature checks

- [ ] Check AB-01 creates a harmless test subfolder under `default_path`.
- [ ] Check AB-02 returns public-network information over HTTPS. Do not copy the actual public IP into logs or support messages.
- [ ] Check AB-03 returns device information without recording personal device identifiers in the verification report.
- [ ] Check AB-04 while changing Wi-Fi/mobile-data state; verify the shared network globals update as expected.
- [ ] Check AB-05 obtains a fresh location only with location permission enabled. Do not record or publish coordinates.
- [ ] Check AB-06 speech/notification behavior with a harmless test invocation; do not use failed-unlock triggers to test security macros.
- [ ] Configure the sender and recipient placeholders locally, verify SMTP delivery, and keep addresses/App Passwords out of repository files.

### Security and backup checks

- [ ] Inspect Security Monitor permissions, location, camera, All Files Access, evidence path and email action while it remains disabled. Do not intentionally fail device unlocks.
- [ ] Inspect Security Escalation permissions, video path and attachment action while it remains disabled. Do not intentionally fail device unlocks.
- [ ] Grant Backup Manager All Files Access, verify `default_path/Backups`, enable it only after review, run its manual tile and confirm a non-empty timestamped `.mdr` file exists. Keep the backup private.

### Expanded global-variable preservation

The existing device result covers one disposable Integer global through ZIP **Add** only. Before release, repeat the non-destructive Add test with disposable Boolean, String and Integer variables (and Decimal if supported by the installed MacroDroid version), each holding a distinctive value. Confirm that each value and type remain unchanged after import.

Do not test **Clear Existing and Import All** on the primary configuration. Test destructive import modes only in a disposable MacroDroid profile/device with a verified backup and restore path. Keep same-name type-conflict checks isolated to disposable variables.
