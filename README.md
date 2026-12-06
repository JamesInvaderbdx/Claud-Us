# Claud'Us

**Claude Usage Widget** for Windows: your Claude.ai plan limits (5-hour window, 7-day window, extra credits) on the desktop, in real time.

[Version française](README.fr.md)

<p align="center">
  <img src="docs/screenshot.png" alt="Claud'Us, Claude usage widget on the Windows desktop" width="300"/>
</p>

---

## What it is

Claud'Us is a small always-on-top widget for the Windows desktop that shows where you stand on your Claude.ai subscription, without opening the browser.

Claude.ai (Pro / Max plans) limits usage over two rolling windows: **5 hours** and **7 days**. Checking them means digging through the settings. Claud'Us keeps them in a corner of the screen.

## Features

| Line | Shows |
|---|---|
| **PLAN** | Active plan: Pro, Max 5x, Max 20x |
| **5H** | Usage of the rolling 5-hour window |
| **7 JOURS** | Usage of the rolling 7-day window |
| **EXTRA** | Extra credits bought on top of the plan (only shown when enabled) |

Each line has a text progress bar, the exact percentage, the local reset time and a countdown (`dans 4h33m`) updated every 30 seconds without any network call.

- Borderless, always on top, 93% opacity, draggable
- System tray icon: show / hide / reconfigure / quit
- Auto refresh every 15 minutes, manual refresh button
- Local cache: the last known values show instantly at startup, even offline

The widget's interface is in French.

## Install

### Option 1: download the exe (no Python needed)

1. Open the [Releases](https://github.com/JamesInvaderbdx/Claud-Us/releases) page and download `ClaudUs.exe` from the latest release.
2. Run it. The exe is not code-signed, so Windows SmartScreen may show a warning the first time ("More info" then "Run anyway").

To build the exe yourself from source: `build.bat` (needs Python 3.10+), output in `dist\ClaudUs.exe`.

### Option 2: run from source

```bat
pip install -r requirements.txt
pythonw widget.py
```

`install.bat` and `claudus.bat` do the same two steps.

## Setup

On first launch Claud'Us asks for two claude.ai cookies:

1. Open [claude.ai](https://claude.ai) in Chrome and log in
2. `F12` > **Application** tab > **Cookies** > `https://claude.ai`
3. Copy the values of `sessionKey` and `cf_clearance`

To change them later: the gear button in the widget header, or **Reconfigurer** in the tray menu.

## What happens to your cookies

Your `sessionKey` cookie gives access to your claude.ai account, so here is exactly what the program does with it (all in [`widget.py`](widget.py)):

- **Stored locally, in plain text.** The setup dialog writes `sessionKey` and `cf_clearance` to `~/.claudus_cookie.json` (`%USERPROFILE%\.claudus_cookie.json`), see `save_cookies()`. The file is not encrypted; it is protected only by your Windows user account.
- **Read at startup** by `load_cookies()`, then kept in memory.
- **Sent only to claude.ai.** `fetch_usage()` attaches both cookies to the `claude.ai` domain and makes two GET requests, nothing else:
  - `https://claude.ai/api/account` (plan and organization id)
  - `https://claude.ai/api/organizations/{org_uuid}/usage` (usage figures)
- **No other server.** No telemetry, no third-party service. The usage figures (not the cookies) are cached in `~/.claudus_cache.json`.

To remove them: delete `~/.claudus_cookie.json`, and log out of claude.ai in your browser if you want that session itself to end.

These endpoints are claude.ai's internal API, not a public one: they can change without notice and break the widget.

## Changelog

See the [French README](README.fr.md#changelog).

## Tech stack

- Python 3.10+
- `tkinter` / `customtkinter`: UI
- `curl_cffi`: HTTP requests with Chrome impersonation (Cloudflare)
- `pystray` + `Pillow`: tray icon
- PyInstaller: Windows exe build (`build.bat`, `.github/workflows/release.yml`)

## License

Open source project, free to use.
Made by **eKLiD PiXL Production**, [ko-fi.com/eklid](https://ko-fi.com/eklid)

<details>
<summary>Banner</summary>

```
 ██████╗██╗      █████╗ ██╗   ██╗██████╗ ██╗   ██╗███████╗
██╔════╝██║     ██╔══██╗██║   ██║██╔══██╗██║   ██║██╔════╝
██║     ██║     ███████║██║   ██║██║  ██║██║   ██║███████╗
██║     ██║     ██╔══██║██║   ██║██║  ██║╚██╗ ██╔╝╚════██║
╚██████╗███████╗██║  ██║╚██████╔╝██████╔╝ ╚████╔╝ ███████║
 ╚═════╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═════╝   ╚═══╝  ╚══════╝
```

</details>
