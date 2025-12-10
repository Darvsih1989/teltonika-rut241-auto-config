Teltonika RUT241 Auto Configuration

This project automates the full configuration process of Teltonika RUT241 routers on any Windows system, without requiring Python to be installed.

All Python scripts are compiled into standalone .exe files using PyInstaller, and executed sequentially via a single .bat file.

🚀 Project Overview

The automation consists of three Python scripts, each handling a different stage of the configuration process. These scripts must run in order.

1️⃣ A.py — Firmware Upload & Initial Setup

Connects to the Teltonika router

Uploads firmware (if required)

Performs basic initialization

Sets or updates the default password

2️⃣ B.py — SNMP Installation & Configuration

Installs SNMP package on the router

Enables SNMP service

Creates a new SNMP community

Removes insecure/default SNMP communities

3️⃣ C.py — Full Router Configuration

Applies complete configuration to:

/etc/config/network

/etc/config/system

/etc/config/firewall

/etc/config/snmp

and other RUT241 config files

Uses SSH commands and file transfers

📁 Project Structure

teltonika-rut241-auto-config/ 
│
├── scripts/ # Original Python scripts
│
├── A.py
│
├── B.py
│
└── C.py
│
├── exe/ # PyInstaller output executables
│
├── A.exe
│
├── B.exe
│
└── C.exe
│
├── run_all.bat # Executes all EXEs sequentially
│
└── README.md # Project documentation 

🏗️ Building EXE Files (PyInstaller)

If needed, you can regenerate your .exe files:

pyinstaller --onefile A.py pyinstaller --onefile B.py pyinstaller --onefile C.py 

Compiled files appear in the dist/ folder.

▶️ Running the Automation

Simply execute:

run_all.bat 

The .bat file runs:

A.exe B.exe C.exe 

Each stage completes before the next starts.

📌 Example run_all.bat

@echo off cls echo ====================================== echo Teltonika RUT241 Auto Configuration echo ====================================== echo Running Step 1: Firmware & Initial Setup... start /wait exe\A.exe echo Running Step 2: SNMP Setup... start /wait exe\B.exe echo Running Step 3: Full Configuration... start /wait exe\C.exe echo. echo All steps completed successfully! pause 

🧩 Notes

Works on any Windows machine without Python installed

Router must be reachable via default IP or configured IP

Each .exe logs its own actions (if enabled)

📞 Support

If you want to add new modules, automate more Teltonika models, or build a GUI version, feel free to extend the project.
