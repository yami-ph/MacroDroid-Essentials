# Backup and restore guide

## What Backup Manager exports

**07 - Backup Manager** uses MacroDroid's native Export Macros action. It exports **all macros currently stored on the device**, including macros outside MacroDroid-Essentials, into a timestamped `.mdr` file.

- Automatic schedule: every Sunday at 3:00 AM.
- Manual run: long-press the Backup Manager Quick Settings tile (Tile 3).
- Destination: `default_path/Backups`. Set `default_path` to the writable MacroDroid root directory, including a trailing slash, to use `MacroDroid/Backups`.
- Filename pattern: `MacroDroid_Backup_{year}{month_digit}{dayofmonth}-{hour_0}{minute}.mdr`.
- Earlier timestamped files are retained; the macro does not rotate or delete backups.
- Backup Manager is disabled by default in the public export. Enable it only after completing the setup checks below.

## One-time setup

1. Set the shared `default_path` global to the writable MacroDroid root directory, including a trailing slash (for example, `/storage/emulated/0/MacroDroid/`).
2. Grant MacroDroid **All Files Access** in Android special app access settings.
3. Import [07 - Backup Manager](../macros/exports/07_-_Backup_Manager.macro). Its embedded AB-01 Action Block creates the `Backups` subfolder under `default_path`.
4. Add its Backup Manager Quick Settings tile (Tile 3) to Android's Quick Settings panel.
5. Keep the macro disabled until the destination and permissions have been reviewed. Then enable it, long-press the tile and verify that a new, non-empty `.mdr` file appears in the destination folder.
6. Keep MacroDroid allowed to run in the background so the weekly trigger can execute.

## Security warning

The current export is **not encrypted**. A full MacroDroid export can include sensitive macro configuration, email settings, tokens or other credentials stored in actions. Keep the backup in private local storage, protect the device with a strong screen lock, and do not upload the file to a public GitHub repository or share it. If you move it elsewhere, use a trusted encrypted storage location.

## Restore

1. Keep a separate copy of the current backup before making changes.
2. Open MacroDroid's Import function and select the intended `.mdr` file.
3. Read the import options carefully. Importing can add or change macros and settings; do not choose an overwrite/clear option unless you intend to replace existing configuration.
4. Review imported macros, global variables, permissions and enabled states before allowing them to run.

A successful export action and notification are not a substitute for checking that the `.mdr` file exists and is non-empty. The export passes schema and regression checks, but Backup Manager still requires target-device verification.
