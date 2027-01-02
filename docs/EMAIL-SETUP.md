# Gmail SMTP and security-alert email setup

This guide shows how to configure an outgoing Gmail SMTP connection for a MacroDroid email action and reuse the matching [Failed Login Security Alert HTML template](templates/failed-login-security-alert.html) and [Security Escalation HTML template](templates/security-escalation-alert.html). Both templates use the same white-card visual theme and a white outer email background; neither forces a gray page background.

The values below include a configuration successfully tested by the project maintainer on one Android device. They are a working example, not a guarantee for every account, MacroDroid release or network.

## Gmail SMTP settings

For the tested Gmail SMTP configuration:

| Field | Value |
|---|---|
| SMTP server | `smtp.gmail.com` |
| Port | `587` |
| Connection security | STARTTLS enabled |
| Authentication | Enabled |
| Username | Full Gmail address, for example `username@gmail.com` |
| Password | Google App Password |

The project maintainer confirmed successful email delivery using port 587 with STARTTLS enabled. Port 465 is the alternative implicit-SSL/TLS connection and should not be combined with STARTTLS mode.

### Gmail App Password

Use Google's official pages:

- [Create and use App Passwords — Google Account Help](https://support.google.com/accounts/answer/185833)
- [Open the App Passwords page](https://myaccount.google.com/apppasswords)

Steps:

1. Enable [2-Step Verification](https://myaccount.google.com/signinoptions/two-step-verification) on the Google Account, if it is not already enabled.
2. Open the [App Passwords page](https://myaccount.google.com/apppasswords) and sign in again if prompted.
3. Enter a recognizable name such as **MacroDroid Security**, then generate the App Password.
4. Copy the generated 16-character password and enter it in MacroDroid's SMTP password field. If Google displays spaces for readability, enter it as instructed by the app.
5. Do not use the normal Google Account password as the SMTP password.
6. Never include the App Password in a macro export, screenshot, setup profile, repository, issue or support message.

**If the App Password option is missing:** Google may not offer it for accounts that use security-key-only 2-Step Verification, accounts managed by a work or school organization, or accounts enrolled in Advanced Protection. Review Google's [official troubleshooting guide](https://support.google.com/accounts/answer/185833) and the account's security policy; do not weaken account security just to expose this option.

## Sender and recipient alias

Gmail supports plus-addressing for mail delivery to the same mailbox. For example:

| Purpose | Example |
|---|---|
| SMTP sender | `username@gmail.com` |
| SMTP username | `username@gmail.com` |
| Recipient | `username+macrodroid@gmail.com` |

Replace `username` with the account's actual local part. The plus-address is a recipient alias, not a separate mailbox or SMTP login. Messages addressed to it normally arrive in the same Gmail inbox.

A Gmail filter can match the alias (for example, `to:username+macrodroid@gmail.com`) and apply a dedicated label such as **MacroDroid Security**. Verify delivery to the alias before relying on it for alerts.

## Configure the MacroDroid email action

1. Back up MacroDroid before changing the macro.
2. Open the Security Monitor macro and edit its email/photo-upload action.
3. Select the Email delivery option and enable HTML formatting.
4. Enter the sender, recipient alias and SMTP settings above.
5. For **03 - Security Monitor**, paste the [Failed Login Security Alert template](templates/failed-login-security-alert.html). For **04 - Security Escalation**, paste the [Security Escalation template](templates/security-escalation-alert.html). The matching templates share the same typography, card layout, red security accent and footer; the outer email background is white, not gray.
6. Set a clear subject, for example **Security alert: failed device unlock**.
7. Confirm the action attaches the photo captured by the preceding camera action. The HTML template does not itself attach a file.
8. Save the macro and send a harmless test message to an inbox you control. Verify the sender, recipient, HTML rendering, map link and photo attachment.

The template includes these MacroDroid Magic Text values:

| Field | Magic Text / value |
|---|---|
| Device | `{device_name}` |
| Timestamp | `{datetime}` |
| Battery | `{battery}` |
| Battery temperature | `{battery_temp}` |
| Charging state | `{power}` |
| Wi-Fi SSID | `{ssid}` |
| Public IP | `{v=public_ip}` |
| GPS coordinates | `{last_loc_latlong}` |
| Map destination | `{last_loc_link}` |

Check each Magic Text item in the installed MacroDroid version's picker if it is unavailable or behaves differently on a target device.

## Security Escalation template

The escalation template is intentionally separate because it describes three failed unlock attempts and the attached 30-second SD-quality MP4. It uses the same visual system as the first-stage photo alert. The HTML only describes the attachment; MacroDroid's Send Email action must still attach the recorded MP4 using its configured attachment path.

## Public IP lookup used by the template

The public IP field expects a **local String variable** named `public_ip` in the Security Monitor macro. Create it with an initial value such as `Unavailable`, then populate it before the email action:

- HTTP method: GET
- URL: `https://api.ipify.org`
- Response: plain-text public IP address
- Response variable: `public_ip`
- Email Magic Text: `{v=public_ip}`

The lookup requires internet access. A public IP identifies the internet-facing connection; it does not identify a person or provide precise physical location. Mobile carriers may share public addresses through carrier-grade NAT.

## Privacy and distribution

This alert may transmit a device photo, timestamp, location coordinates, Wi-Fi name, IP address and device state. Send it only to a mailbox you control and protect that mailbox with strong account security.

Before sharing a macro export:

- Remove or replace personal sender and recipient addresses.
- Remove SMTP passwords, App Passwords, tokens and other credentials.
- Review the HTML body and all action settings for personal information.
- Keep the HTML template generic; configure account-specific values on the target device.
- Do not publish captured photos, precise location data or real IP addresses in examples or test artifacts.

## Verification scope

- Gmail SMTP delivery using `smtp.gmail.com:587` with STARTTLS enabled was confirmed by the maintainer on one device.
- This does not certify other providers, account policies, networks or MacroDroid versions.
- Successful SMTP delivery does not by itself prove that the photo attachment, map link or all Magic Text substitutions work. Test those separately.
