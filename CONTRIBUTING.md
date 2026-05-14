# Contributing To AutoCorrect

Thanks for helping improve AutoCorrect.

This project is meant to stay lightweight, offline, practical, and trustworthy. Please keep that spirit in mind when suggesting changes.

## Core Principles

1. Offline first
Do not introduce features that require cloud APIs, paid services, or internet access for basic correction.

2. Fast by default
Typing should feel instant. Avoid changes that add visible lag to normal word correction.

3. Windows-focused reliability
This is a desktop utility. Stability across real Windows apps matters more than abstract cleverness.

4. User control
Settings should be easy to understand, easy to revert, and easy to keep local.

5. Safety over aggressiveness
Bad corrections are worse than missed corrections. Prefer conservative behavior.

## What To Contribute

- bug fixes
- typo-correction heuristic improvements
- packaging and installer improvements
- tray and settings UX improvements
- compatibility testing across Windows apps
- documentation improvements

## What To Avoid

- adding telemetry
- requiring internet access
- making the app dependent on paid APIs
- introducing heavy background CPU usage
- making correction logic too aggressive without clear opt-in

## Development Setup

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Before Opening A Pull Request

- keep the project runnable on Windows
- verify the changed Python files compile
- test the app manually if your change affects runtime behavior
- update README or settings help text when behavior changes
- keep code readable and small where possible

## Pull Request Notes

Please include:

- what changed
- why it changed
- how you tested it
- any Windows apps or scenarios you verified

## Release Files

Generated output like `build/`, `dist/`, and temporary caches should not be committed unless a maintainer explicitly wants release artifacts in the repo.
