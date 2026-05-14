# AutoCorrect

Lightweight, offline autocorrect for Windows that works where you already type.

AutoCorrect watches the last word you typed and fixes common mistakes the moment you press `Space` or `Enter`. It is designed to feel fast, local, and dependable instead of cloud-heavy or distracting.

## Why This Exists

Desktop typing still feels behind phone typing. Fast typists make small mistakes all day:

- transposed letters like `teh`
- missing letters like `somthing`
- rushed words like `wnat`

AutoCorrect is built to smooth those out across Windows apps without sending anything to the internet and without depending on paid APIs.

## What Makes It Useful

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

## What It Does

- Corrects the last typed word in real time
- Works with a global keyboard listener
- Runs fully offline
- Stores user settings locally in `%LOCALAPPDATA%\AutoCorrect\settings.json`
- Includes a tray icon and branded settings window
- Supports ignored words and custom typo rules
- Supports settings import and export
- Includes a live preview tab so users can test corrections safely

## Screens And Feel

The app includes:

- a sky-blue tray icon
- a polished settings window
- live status cards
- startup controls
- a word-rules editor
- a preview panel
- an About tab for release info and support paths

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

## Local Development

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Settings

Settings are stored here:

```text
%LOCALAPPDATA%\AutoCorrect\settings.json
```

Example:

```json
{
  "enabled": true,
  "launch_at_startup": false,
  "ignored_words": [
    "codex",
    "thinkpad"
  ],
  "custom_replacements": {
    "teh": "the",
    "nad": "and"
  }
}
```

## Build The Standalone App

From the project folder:

```powershell
.\build.ps1
```

This will:

- generate the app icon into `assets/`
- install the required Python dependencies into the local venv
- install `pyinstaller`
- build `dist\AutoCorrect.exe`

For a clean rebuild:

```powershell
.\build.ps1 -Clean
```

## Build The Windows Installer

1. Build the standalone exe with `.\build.ps1`
2. Open `installer.iss` in Inno Setup
3. Compile the installer
4. Find the output under `dist\installer`

## Trust And Privacy

- No telemetry
- No paid API dependency
- No internet requirement
- Local settings only
- Local correction only

## Current Limitations

- It fixes typos, not full sentence meaning
- Wrong-but-valid words can still slip through
- Protected or elevated apps may block simulated typing
- Very short words are corrected conservatively to avoid false positives

## Contributing

Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

Good contributions for this project:

- better Windows compatibility
- packaging and installer polish
- safer correction heuristics
- UI and settings improvements
- testing across more real-world apps

## Open Source Release Checklist

Before cutting a public release:

- verify `dist\AutoCorrect.exe` on a clean Windows machine
- compile and test the installer
- update the version in `app_info.py`
- tag the release in GitHub

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
