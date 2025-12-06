# Android Tablet App Setup Guide

## 📱 Creating Android APK for Tablet Info Collector

There are **3 ways** to create an Android app:

---

## 🎯 Option 1: Using Kivy + Buildozer (Python to APK)

### Step 1: Install Dependencies on PC
```bash
pip install kivy buildozer
```

### Step 2: Create Kivy App
Use the `android_tablet_kivy.py` file (I'll create it next)

### Step 3: Create buildozer.spec file
```bash
buildozer init
```

### Step 4: Build APK
```bash
buildozer -v android debug
```

**Note:** This requires Linux or WSL on Windows. Building takes 30-60 minutes first time.

---

## 🎯 Option 2: Using Termux on Android (Easiest!)

### Install Termux on Tablet
1. Install **Termux** from F-Droid or GitHub (not Play Store)
2. Open Termux on the tablet

### Install Python & Dependencies
```bash
pkg update
pkg install python
pip install gspread google-auth
```

### Copy Files to Tablet
1. Copy `android_tablet_info.py` to tablet
2. Copy `credentials.json` to tablet
3. Put both in Termux home directory

### Run the Script
```bash
python android_tablet_info.py
```

**This is the QUICKEST method!** No APK needed.

---

## 🎯 Option 3: Android Studio (Native App)

### Requirements:
- Android Studio
- Java/Kotlin knowledge
- More complex but professional

### Steps:
1. Install Android Studio
2. Create new project
3. Add permissions in `AndroidManifest.xml`:
```xml
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
```

4. Use TelephonyManager to get IMEI:
```java
TelephonyManager tm = (TelephonyManager) getSystemService(TELEPHONY_SERVICE);
String imei1 = tm.getDeviceId(0);
String imei2 = tm.getDeviceId(1);
String serial = Build.getSerial();
```

---

## 🚀 RECOMMENDED: Option 2 (Termux)

**Easiest and fastest for your use case!**

### Quick Setup on Each Tablet:

1. **Install Termux** (from F-Droid)
2. **Run these commands:**
   ```bash
   pkg update
   pkg install python git
   pip install gspread google-auth google-auth-oauthlib google-auth-httplib2
   ```

3. **Transfer files:**
   - Email `android_tablet_info.py` to yourself
   - Email `credentials.json` to yourself
   - Download on tablet and move to `/storage/emulated/0/Download/`

4. **Run:**
   ```bash
   cd /storage/emulated/0/Download/
   python android_tablet_info.py
   ```

---

## 📝 Important Notes:

### Permissions Required:
- **READ_PHONE_STATE**: For IMEI access
- **Internet**: For uploading to Google Sheets

### Android 10+ Restrictions:
- IMEI access requires special permissions
- Some manufacturers restrict IMEI access
- Root access might be needed for full IMEI access

### Alternative: Use ADB
If you have access to tablets via USB:
```bash
adb devices
adb shell getprop ro.serialno
adb shell service call iphonesubinfo 1
```

---

## 🔧 Which Should You Choose?

| Method | Difficulty | Time | Best For |
|--------|-----------|------|----------|
| **Termux** | Easy | 10 min | Quick setup, few tablets |
| **Kivy APK** | Medium | 2 hours | Distributable APK |
| **Android Studio** | Hard | 1 day | Professional solution |

**I recommend starting with Termux!** It's the fastest way to test.

---

Would you like me to create:
1. A Kivy version (for building APK)?
2. An Android Studio project template?
3. Or stick with Termux approach?
