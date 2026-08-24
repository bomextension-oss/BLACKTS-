@echo off
setlocal
echo ==========================================
echo        BLACK-TS Windows EXE Builder
echo ==========================================
python --version
if errorlevel 1 (
    echo Python is not installed or not in PATH.
    pause
    exit /b 1
)

python -m pip install --upgrade pyinstaller
if errorlevel 1 (
    echo PyInstaller installation failed.
    pause
    exit /b 1
)

pyinstaller --noconsole --onefile --clean --name BLACK-TS BLACK_TS.py

if errorlevel 1 (
    echo.
    echo BUILD FAILED.
    pause
    exit /b 1
)

echo.
echo BUILD SUCCESSFUL
echo EXE: dist\BLACK-TS.exe
pause
