# Integrations setup guide

This guide covers optional email, cloud storage, plugins and webhook integrations for MacroDroid version 6 and newer. Pro is not a project-wide requirement; verify license requirements for individual actions or integrations.

The integration manifest is a guided reference. It does not sign in to accounts, store credentials or configure providers automatically.

## General setup rules

1. Back up the existing MacroDroid configuration.
2. Enable only integrations required by a macro or workflow.
3. Authenticate directly with the provider or supported companion application.
4. Grant the narrowest available permissions.
5. Test with harmless data before using real messages, files or device events.
6. Keep passwords, app passwords, OAuth tokens, refresh tokens, API keys, webhook URLs and signed links out of setup profiles and exported macro packages.
7. Review what data leaves the device and who controls the destination.

## Email

Use the provider's supported authentication flow whenever possible. Prefer OAuth or an official account sign-in flow when supported. An app-specific password is appropriate only when the provider supports it and the selected connection method requires it. Do not substitute a normal account password for a supported authentication method.

For manual mail configuration, obtain server names, ports and security requirements from the provider's current official documentation. Require encrypted transport and certificate validation for remote connections. Configure incoming mail only when a selected workflow actually needs it.

### Test workflow

- Configure the provider and authenticate on the device.
- Send a test message to an address you control.
- Confirm sender, recipient, delivery and message content.
- Test the expected failure behavior without sending repeated unwanted messages.
- Remove populated account settings and secrets before exporting macros.

See the [Gmail SMTP and security-alert email setup guide](EMAIL-SETUP.md) for a reusable HTML failed-login alert template, Gmail App Password guidance, plus-addressing, public-IP lookup and a device-tested SMTP example. The maintainer confirmed Gmail delivery with smtp.gmail.com on port 587 and STARTTLS enabled on one device. This is a scoped device result, not universal provider certification. Outlook / Microsoft 365 and custom IMAP/SMTP guides remain future work.

## Cloud storage

Choose a provider supported by the installed MacroDroid actions or a trusted integration. Authenticate using the provider's official flow where available. Grant only the folder and operation access required.

Test both upload and download with a harmless file. Verify destination, content integrity, retention and overwrite behavior before enabling automatic backups. Review deletion and restore behavior separately.

## Plugins and companion applications

Install only the plugin required for a clearly identified feature. Verify publisher identity, source, permissions, compatibility and any separate license requirement. Test a harmless trigger or action before relying on it. Remove unused plugins and revoke access that is no longer needed.

## Webhooks and HTTP integrations

Use HTTPS, verify endpoint ownership and configure narrowly scoped authentication on the device. Test with a harmless payload. Review response parsing, timeouts, retries and rate limits. Treat incoming endpoints as security-sensitive when they can trigger device actions.

Webhook URLs, bearer tokens, API keys and signed query strings are credentials. Do not put populated values in shared globals, setup profiles, screenshots or exported macro packages. Use placeholders in distributable examples and configure secrets on the target device after import.

## Current limitations

- No integration in this release performs automatic account sign-in.
- The wizard does not request, collect or export credentials.
- Provider-specific settings and supported actions vary over time, by provider, MacroDroid release, Android version and license.
- Each integration must have its own prerequisites, permission review, test procedure and revocation instructions.
