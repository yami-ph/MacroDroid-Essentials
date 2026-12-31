# Backup and restore guide

## What Backup Manager exports

**07 - Backup Manager** uses MacroDroid's native Export Macros action. It exports **all macros currently stored on the device**, including macros outside MacroDroid-Essentials, into a timestamped `.mdr` file.

- Automatic schedule: every Sunday at 3:00 AM.
- Manual run: long-press the Backup Manager Quick Settings tile (Tile 3).
- Destination: `Download/MacroDroid/Backups` (created automatically if missing).
- Filename: `MacroDroid_Backup_YYYY-MM-DD_HH-MM.mdr` (MacroDroid date/time magic text).
- Earlier timestamped files are retained; the macro does not rotate or delete backups.

## One-time setup

1. Grant MacroDroid **All Files Access**. Backup Manager now creates `Download/MacroDroid/Backups` automatically before exporting; you no longer need to create the folder manually.
2. Grant MacroDroid **All Files Access** in Android special app access settings.
3. Import [07 - Backup Manager](../macros/exports/07_-_Backup_Manager.macro).
4. Add its Backup Manager Quick Settings tile (Tile 3) to Android's Quick Settings panel.
5. Long-press the tile and verify that a new `.mdr` file appears in the destination folder.
6. Keep MacroDroid allowed to run in the background so the weekly trigger can execute.

## Security warning

The current export is **not encrypted**. A full MacroDroid export can include sensitive macro configuration, email settings, tokens or other credentials stored in actions. Keep the backup in private local storage, protect the device with a strong screen lock, and do not upload the file to a public GitHub repository or share it. If you move it elsewhere, use a trusted encrypted storage location.

## Restore

1. Keep a separate copy of the current backup before making changes.
2. Open MacroDroid's Import function and select the intended `.mdr` file.
3. Read the import options carefully. Importing can add or change macros and settings; do not choose an overwrite/clear option unless you intend to replace existing configuration.
4. Review imported macros, global variables, permissions and enabled states before allowing them to run.

A successful export action and notification are not a substitute for checking that the `.mdr` file exists and is non-empty. The backup feature has passed schema validation but still requires device testing on the target phone.
