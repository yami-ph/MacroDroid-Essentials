# Termux local checkpoint

This is the portable local test workflow for Android/Termux. It does not need root or Shizuku and does not change Android settings.

## 1. Install the tools

```sh
pkg update
pkg install python git unzip
```

Node.js is optional; install it with `pkg install nodejs` to enable the wizard JavaScript syntax check.

## 2. Download the project

Download or clone this public repository:

```sh
mkdir -p ~/projects
cd ~/projects
git clone https://github.com/yami-ph/MacroDroid-Essentials.git
cd MacroDroid-Essentials
```

Alternatively, download a ZIP from GitHub and extract it into your projects directory.

## 3. Run the checkpoint

```sh
sh scripts/checkpoint.sh
```

Expected result: all Python unit tests pass, capability JSON parses, shell scripts pass syntax checks, and the wizard JavaScript is checked when Node.js is installed.

## 4. Open the offline wizard

Open `START-HERE.html` from a file manager/browser, or navigate to `wizard/index.html`. No local web server is required.

Never add credentials, exports containing device identifiers, Shizuku pairing data, or personal backups to Git.
