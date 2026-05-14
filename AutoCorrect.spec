# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files

project_root = Path(SPECPATH)
icon_path = project_root / "assets" / "app-icon.ico"
symspell_datas = collect_data_files(
    "symspellpy",
    includes=[
        "frequency_dictionary_en_82_765.txt",
        "frequency_bigramdictionary_en_243_342.txt",
    ],
)

analysis = Analysis(
    ["main.py"],
    pathex=[str(project_root)],
    binaries=[],
    datas=symspell_datas,
    hiddenimports=["PIL", "PIL._tkinter_finder", "pystray._win32"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(analysis.pure)

exe = EXE(
    pyz,
    analysis.scripts,
    analysis.binaries,
    analysis.datas,
    [],
    name="AutoCorrect",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(icon_path) if icon_path.exists() else None,
)
