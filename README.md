# AutoCorrect

Lightweight, offline autocorrect for Windows.

AutoCorrect fixes common typing mistakes as you type and stays out of the way in the system tray. It is built to feel fast, local, and simple to use.

## Quick Install

For normal users, this is the only path that matters:

1. Open the repository on GitHub
2. Click `Releases`
3. Download the latest installer, such as `AutoCorrect-Setup.exe`
4. Run the installer
5. Launch AutoCorrect from the installer finish screen, Start Menu, or desktop shortcut

After that, AutoCorrect runs from the Windows system tray and you can turn it on or off from there.

## How To Use

Once AutoCorrect is running:

1. Type normally in Windows apps
2. Press `Space` or `Enter`
3. AutoCorrect fixes the last word when it recognizes a common typo

Use the tray icon to:

- turn autocorrect on or off
- open settings
- enable launch at startup
- quit the app

## If The Tray Icon Is Missing

Windows often hides tray icons by default. If you do not see AutoCorrect right away:

1. Look at the bottom-right corner of the taskbar near the clock
2. Click the small `^` arrow to open hidden tray icons
3. Find the AutoCorrect icon there
4. Right-click it to open the menu

If you want it visible all the time, pin it from the Windows tray settings.

## If The User Quit The App

If someone clicks `Quit`, AutoCorrect fully closes and stops correcting until it is launched again.

To run it again:

1. Open the Windows Start Menu
2. Search for `AutoCorrect`
3. Click the app to start it again

If a desktop shortcut was created during install, the user can also start it from there.

If `Launch at startup` is enabled, it will also come back automatically the next time the user signs into Windows.

## Why It Feels Good To Use

1. Lightweight
Runs as a small local background utility instead of a heavy assistant.

2. Fast
Uses a local correction engine tuned for instant word-by-word fixes.

3. Offline
No cloud calls, no API bills, no internet required.

4. System-wide
Designed for everyday Windows typing, not just one editor or browser tab.

5. User-controlled
You can tune ignored words, custom replacements, startup behavior, and live settings from the tray app.

## Features

- real-time correction on `Space` and `Enter`
- system-wide Windows listener
- offline local correction
- tray icon controls
- branded settings window
- ignored words list
- custom replacements
- startup control
- settings import and export
- live preview tab

## Trust And Privacy

- no telemetry
- no paid API dependency
- no internet requirement
- local settings only
- local correction only

## Current Limitations

- It fixes typos, not full sentence meaning
- Wrong-but-valid words can still slip through
- Protected or elevated apps may block simulated typing
- Very short words are corrected conservatively to avoid false positives

## For Developers

If you want to run from source:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Build the standalone app:

```powershell
.\build.ps1
```

Build the installer:

1. Build the standalone exe with `.\build.ps1`
2. Open `installer.iss` in Inno Setup
3. Compile the installer

## Project Layout

- `main.py`: app startup, tray integration, runtime wiring
- `injector.py`: keyboard buffering and word replacement
- `corrector.py`: local correction logic
- `settings.py`: persistent settings and startup integration
- `ui.py`: settings window
- `app_info.py`: release metadata
- `tools/generate_icon.py`: build-time icon generation
- `AutoCorrect.spec`: PyInstaller spec
- `installer.iss`: Inno Setup installer script

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
