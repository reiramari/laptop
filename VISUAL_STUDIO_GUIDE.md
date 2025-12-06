# Quick Start Guide - Visual Studio Setup

## Using Visual Studio Code (Recommended)

### 1. Install Python Extension
1. Open Visual Studio Code
2. Press `Ctrl+Shift+X` to open Extensions
3. Search for "Python" by Microsoft
4. Click Install

### 2. Open the Project
1. Open VS Code
2. File > Open Folder
3. Select the `adroid` folder

### 3. Select Python Interpreter
1. Press `Ctrl+Shift+P`
2. Type "Python: Select Interpreter"
3. Choose your Python installation

### 4. Install Dependencies
1. Open Terminal in VS Code (`Ctrl+~`)
2. Run: `pip install -r requirements.txt`

### 5. Set Up Google Sheets (Follow SETUP_INSTRUCTIONS.md)

### 6. Test the Script
1. Open `system_info_collector.py`
2. Press `F5` to run
3. Or right-click > "Run Python File in Terminal"

### 7. Build the EXE
1. Open Terminal (`Ctrl+~`)
2. Run: `.\build_exe.bat`
3. Or run: `pyinstaller --onefile --noconsole --name="SystemInfoCollector" system_info_collector.py`

---

## Using Visual Studio (Full IDE)

### 1. Create Python Project
1. Open Visual Studio
2. File > New > Project
3. Search for "Python Application"
4. Name it and choose location

### 2. Add Files
1. Right-click project > Add > Existing Item
2. Add `system_info_collector.py`
3. Add `requirements.txt`

### 3. Set Up Python Environment
1. Right-click "Python Environments" in Solution Explorer
2. Add Environment > Create virtual environment
3. Open terminal in Visual Studio
4. Run: `pip install -r requirements.txt`

### 4. Run and Debug
1. Set `system_info_collector.py` as startup file
2. Press `F5` to debug
3. Or `Ctrl+F5` to run without debugging

### 5. Build EXE
1. Open Developer PowerShell in Visual Studio
2. Navigate to project folder
3. Run: `pyinstaller --onefile --noconsole --name="SystemInfoCollector" system_info_collector.py`

---

## Which Visual Studio Should I Use?

- **Visual Studio Code**: Lightweight, free, perfect for Python scripts ✅ RECOMMENDED
- **Visual Studio**: Full IDE, heavier, also supports Python

For this project, **Visual Studio Code** is easier and faster to set up!
