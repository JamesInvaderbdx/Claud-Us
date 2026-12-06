@echo off
rem Builds dist\ClaudUs.exe (single file, no console) with PyInstaller.
rem Same command as .github\workflows\release.yml
pip install -r "%~dp0requirements.txt" pyinstaller==6.22.3 || exit /b 1
cd /d "%~dp0"
pyinstaller --noconfirm --onefile --windowed --name ClaudUs ^
  --collect-data customtkinter ^
  --collect-all curl_cffi ^
  widget.py || exit /b 1
echo.
echo Done: dist\ClaudUs.exe
