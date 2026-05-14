param(
    [switch]$Clean
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$VenvPython = Join-Path $ProjectRoot "venv\Scripts\python.exe"

if (-not (Test-Path $VenvPython)) {
    throw "Could not find venv python at $VenvPython"
}

Push-Location $ProjectRoot
try {
    if ($Clean) {
        Remove-Item -Recurse -Force dist -ErrorAction SilentlyContinue
        Remove-Item -Recurse -Force build -ErrorAction SilentlyContinue
    }

    & $VenvPython tools\generate_icon.py
    & $VenvPython -m pip install -r requirements.txt
    & $VenvPython -m pip install pyinstaller
    & $VenvPython -m PyInstaller --clean --noconfirm AutoCorrect.spec
}
finally {
    Pop-Location
}
