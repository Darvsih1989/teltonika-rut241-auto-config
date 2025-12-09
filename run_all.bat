@echo off
cls

echo ======================================
echo   Teltonika RUT241 Auto Configuration
echo ======================================

echo Running Step 1: Firmware & Initial Setup...
start /wait exe\A.exe

echo Running Step 2: SNMP Setup...
start /wait exe\B.exe

echo Running Step 3: Full Configuration...
start /wait exe\C.exe

echo.
echo All steps completed successfully!
pause
