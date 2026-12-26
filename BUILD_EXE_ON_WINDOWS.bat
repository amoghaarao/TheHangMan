@echo off
setlocal
cd /d "%~dp0"
echo Installing required packages...
py -m pip install --upgrade pip
py -m pip install kivy==2.3.1 pyinstaller
if errorlevel 1 goto failed
echo Building TheHangman.exe...
py -m PyInstaller --noconfirm --clean TheHangman.spec
if errorlevel 1 goto failed
echo.
echo SUCCESS! Your EXE is here:
echo %CD%\dist\TheHangman.exe
pause
exit /b 0
:failed
echo.
echo BUILD FAILED. Check the error messages above.
pause
exit /b 1
