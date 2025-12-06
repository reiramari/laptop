@echo off
echo ================================================
echo Building System Info Collector EXE
echo ================================================
echo.

REM Check if PyInstaller is installed
py -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo Installing PyInstaller...
    py -m pip install PyInstaller
)

echo.
echo Building executable...
echo.

py -m PyInstaller --onefile --console --name="SystemInfoCollector" system_info_collector.py

echo.
echo ================================================
echo Build Complete!
echo ================================================
echo.
echo Your executable is located at:
echo dist\SystemInfoCollector.exe
echo.
echo IMPORTANT: Don't forget to place credentials.json
echo in the same folder as the .exe file!
echo.
pause
