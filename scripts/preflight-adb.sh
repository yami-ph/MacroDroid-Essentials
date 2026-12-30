#!/system/bin/sh
# Read-only ADB preflight. No settings are changed.
set -eu
printf '%s\n' '[INFO] MacroDroid Essentials — ADB preflight'
if ! command -v adb >/dev/null 2>&1; then
  printf '%s\n' '[WARNING] adb was not found in PATH.'
  printf '%s\n' 'Install Android platform-tools and retry.'
  exit 2
fi
adb version
printf '%s\n' '[INFO] Connected device state:'
adb devices -l
printf '%s\n' '[INFO] Read-only preflight complete. No device settings were modified.'
