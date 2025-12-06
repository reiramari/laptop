# Laptop System Info Collector

A Windows application that collects system hardware information and uploads it to Google Sheets.

## Features

- Detects device type (Desktop, Laptop, or Tablet)
- Collects hardware information:
  - Model and manufacturer
  - RAM capacity
  - CPU details
  - Storage type (SSD/HDD) and capacity
  - IP address
  - MAC address
  - Serial number
- Automatically uploads data to Google Sheets
- Built with Python and can be compiled to .exe

## Requirements

- Windows OS
- Python 3.x
- Required packages (see `requirements.txt`)

## Setup

1. Clone this repository
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Create a `credentials.json` file with your Google Service Account credentials
4. Update the spreadsheet URL in `system_info_collector.py` if needed

## Usage

Run the script:
```
python system_info_collector.py
```

Or build an executable:
```
build_exe.bat
```

## Files

- `system_info_collector.py` - Main application
- `android_tablet_info.py` - Android tablet information collector
- `requirements.txt` - Python dependencies
- `build_exe.bat` - Build script for creating executable
- Documentation files for setup and building

## Security Note

**IMPORTANT**: Never commit your `credentials.json` file to the repository. It contains sensitive API credentials.
