# System Information Collector - Setup Guide

## 📋 Overview
This application collects system information (device type, model, RAM, CPU, IP, MAC address, serial number) and sends it to a Google Spreadsheet.

---

## 🚀 Setup Instructions

### Step 1: Install Python Dependencies

1. Open **PowerShell** or **Command Prompt** in this folder
2. Run the following command:
   ```
   pip install -r requirements.txt
   ```

---

### Step 2: Set Up Google Sheets API

#### A. Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click **"Create Project"**
3. Enter project name (e.g., "System Info Collector")
4. Click **"Create"**

#### B. Enable Google Sheets API

1. In your project, go to **"APIs & Services"** > **"Library"**
2. Search for **"Google Sheets API"**
3. Click on it and press **"Enable"**
4. Also search for **"Google Drive API"** and **"Enable"** it

#### C. Create Service Account Credentials

1. Go to **"APIs & Services"** > **"Credentials"**
2. Click **"Create Credentials"** > **"Service Account"**
3. Enter a name (e.g., "sheet-uploader") and click **"Create and Continue"**
4. Skip optional steps and click **"Done"**
5. Click on the created service account email
6. Go to the **"Keys"** tab
7. Click **"Add Key"** > **"Create new key"**
8. Choose **JSON** format
9. Click **"Create"** - a JSON file will download

#### D. Save Credentials

1. Rename the downloaded JSON file to `credentials.json`
2. **Place it in the same folder** as `system_info_collector.py`

#### E. Create and Share Google Spreadsheet

1. Go to [Google Sheets](https://sheets.google.com)
2. Create a new spreadsheet
3. Name it **"System Info Collection"** (or edit the name in the script)
4. **IMPORTANT**: Click the **"Share"** button
5. Copy the **service account email** from the `credentials.json` file
   - It looks like: `sheet-uploader@project-name.iam.gserviceaccount.com`
6. Paste this email in the share dialog
7. Give it **"Editor"** access
8. Click **"Share"**

---

### Step 3: Build the EXE File

#### Option A: Using the Batch File (Easy)
1. Double-click `build_exe.bat`
2. Wait for the build to complete
3. Find your `.exe` in the `dist` folder

#### Option B: Using Command Line
1. Open PowerShell or Command Prompt in this folder
2. Run:
   ```
   pyinstaller --onefile --noconsole --name="SystemInfoCollector" system_info_collector.py
   ```
3. Find your `.exe` in the `dist` folder

---

### Step 4: Deploy the EXE

1. Create a deployment folder (e.g., "SystemInfoApp")
2. Copy these files to the folder:
   - `dist\SystemInfoCollector.exe`
   - `credentials.json`
3. **Both files must be in the same folder!**
4. Distribute this folder to the devices you want to collect info from

---

## 🎯 Usage

1. Double-click `SystemInfoCollector.exe`
2. The program will:
   - Detect device type (Desktop/Laptop/Tablet)
   - Collect all system information
   - Display the information on screen
   - Upload to your Google Spreadsheet
3. Check your Google Sheet to see the collected data!

---

## 📊 Collected Information

The application collects:
- **Timestamp**: When the data was collected
- **Device Type**: Desktop, Laptop, or Tablet
- **Model**: Manufacturer and model (e.g., "HP Laptop 14s-dq2xx")
- **RAM**: Total RAM in GB
- **CPU**: Processor name
- **IP Address**: Local IP address
- **MAC Address**: Network adapter MAC address
- **Serial Number**: Device serial number

---

## 🛠️ Troubleshooting

### Error: "credentials.json not found"
- Make sure `credentials.json` is in the same folder as the `.exe`

### Error: "Unable to access spreadsheet"
- Verify you shared the spreadsheet with the service account email
- Check that the spreadsheet name matches exactly

### Error: "Module not found" when building
- Run: `pip install -r requirements.txt`

### Device Type shows "Unknown"
- Some devices may not report chassis type correctly
- The other information will still be collected

---

## 🔧 Customization

### Change Spreadsheet Name
Edit line 112 in `system_info_collector.py`:
```python
uploader = GoogleSheetsUploader('credentials.json', 'YOUR_SHEET_NAME_HERE')
```

### Add More Information
Add new methods to the `SystemInfoCollector` class and include them in `collect_all_info()`

---

## 📝 Notes

- The `.exe` file works on Windows only
- Requires internet connection to upload to Google Sheets
- First run may take a few seconds to initialize
- Keep your `credentials.json` secure!

---

## 🔒 Security Considerations

- **Never share your `credentials.json` file publicly**
- The service account only has access to spreadsheets you explicitly share with it
- Consider using environment variables for production deployments
- Review the collected data to ensure compliance with privacy policies

---

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section
2. Verify all setup steps were completed
3. Check the Google Sheet permissions
4. Ensure Python and all dependencies are properly installed

---

**Created with ❤️ for easy system information collection**
