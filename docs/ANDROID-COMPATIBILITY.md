# Android compatibility and permission review

MacroDroid version compatibility and Android OS compatibility are separate checks. This guide summarizes platform changes that can affect permissions, scheduling, notifications and background work. It does not mean every listed permission is required by MacroDroid.

Use `config/android-capabilities.json` as the machine-readable review matrix.

## Review by Android release

| Android | API | Changes to consider |
|---|---:|---|
| 10 | 29 | Background location is a separate permission decision; scoped-storage transition affects file workflows. |
| 11 | 30 | Scoped storage is enforced for apps targeting API 30, with limited exceptions; one-time permissions and permission auto-reset affect access. |
| 12 / 12L | 31–32 | Nearby devices permissions apply to supported Bluetooth operations; background foreground-service starts are restricted; exact alarms may require special access. |
| 13 | 33 | Runtime notification permission; nearby Wi-Fi permission for applicable APIs. |
| 14 | 34 | Exact-alarm access is not pre-granted to most newly installed apps targeting API 33+; foreground-service types and related permissions apply to apps targeting API 34+. |
| 15 | 35 | Additional foreground-service time limits and boot-start restrictions apply to apps targeting API 35+. |
| 16 | 36 | Jobs started from foreground services remain subject to job runtime quotas. |

These are conditional platform behaviors. Some depend on the target SDK of MacroDroid or a companion app, and manufacturer software may add restrictions. Check the installed app's behavior rather than assuming every rule applies identically.

## Permission review principles

- Grant only the access required by the macros and integrations you actually enable.
- Treat notification permission and notification-channel settings as separate checks.
- Treat exact-alarm access as feature-specific, not a general performance switch.
- Review file/media access according to the selected file actions and Android release.
- Re-test scheduled, boot-triggered and long-running workflows after OS updates and device reboots.
- Do not disable Android security controls globally to make a macro work.

## Official references

- [Android 12 behavior changes](https://developer.android.com/about/versions/12/behavior-changes-12)
- [Android 13 notification permission](https://developer.android.com/develop/ui/compose/notifications/notification-permission)
- [Android 14 behavior changes](https://developer.android.com/about/versions/14/behavior-changes-all)
- [Foreground-service types](https://developer.android.com/develop/background-work/services/fgs/service-types)
- [Foreground-service changes](https://developer.android.com/develop/background-work/services/fgs/changes)
- [Foreground-service timeouts](https://developer.android.com/develop/background-work/services/fgs/timeout)
