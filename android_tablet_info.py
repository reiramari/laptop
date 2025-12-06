"""
Android Tablet Information Collector
Collects Serial Number, IMEI1, and IMEI2 from Android tablets
"""

import subprocess
import gspread
from google.oauth2.service_account import Credentials

class AndroidTabletInfoCollector:
    def __init__(self):
        pass
    
    def get_serial_number(self):
        """Get device serial number"""
        try:
            # For Android, use subprocess to run commands
            result = subprocess.run(['getprop', 'ro.serialno'], 
                                  capture_output=True, text=True)
            return result.stdout.strip() or "Unknown"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_imei1(self):
        """Get IMEI1"""
        try:
            # Try different methods to get IMEI
            result = subprocess.run(['service', 'call', 'iphonesubinfo', '1'], 
                                  capture_output=True, text=True)
            imei = self._parse_imei(result.stdout)
            return imei if imei else "Unknown"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_imei2(self):
        """Get IMEI2 (for dual SIM devices)"""
        try:
            result = subprocess.run(['service', 'call', 'iphonesubinfo', '2'], 
                                  capture_output=True, text=True)
            imei = self._parse_imei(result.stdout)
            return imei if imei else "N/A"
        except Exception as e:
            return "N/A"
    
    def _parse_imei(self, raw_output):
        """Parse IMEI from service call output"""
        try:
            # Extract IMEI from hex output
            lines = raw_output.strip().split('\n')
            imei = ""
            for line in lines:
                if "'" in line:
                    parts = line.split("'")
                    for part in parts[1::2]:
                        imei += part.replace('.', '').strip()
            return imei if len(imei) >= 15 else None
        except:
            return None
    
    def collect_all_info(self):
        """Collect all tablet information"""
        info = {
            "Serial Number": self.get_serial_number(),
            "IMEI1": self.get_imei1(),
            "IMEI2": self.get_imei2()
        }
        return info

class GoogleSheetsUploader:
    def __init__(self, credentials_file, spreadsheet_url):
        """Initialize Google Sheets connection"""
        scope = ['https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive']
        
        creds = Credentials.from_service_account_file(credentials_file, scopes=scope)
        self.client = gspread.authorize(creds)
        self.spreadsheet_url = spreadsheet_url
    
    def upload_data(self, data):
        """Upload data to Google Sheets"""
        try:
            # Open the spreadsheet by URL
            spreadsheet = self.client.open_by_url(self.spreadsheet_url)
            worksheet = spreadsheet.sheet1
            
            # Check if there's existing data
            existing_data = worksheet.get_all_values()
            
            # If no header row exists, add headers
            if not existing_data:
                headers = list(data.keys())
                worksheet.append_row(headers)
            
            # Append the data as a new row
            values = list(data.values())
            worksheet.append_row(values)
            
            print("✓ Data successfully uploaded to Google Sheets!")
            return True
        except Exception as e:
            print(f"✗ Error uploading to Google Sheets: {str(e)}")
            return False

def main():
    print("=" * 60)
    print("     ANDROID TABLET INFORMATION COLLECTOR")
    print("=" * 60)
    print()
    
    # Collect tablet information
    print("Collecting tablet information...")
    collector = AndroidTabletInfoCollector()
    info = collector.collect_all_info()
    
    # Display collected information
    print("\n" + "-" * 60)
    for key, value in info.items():
        print(f"{key:20s}: {value}")
    print("-" * 60)
    
    # Upload to Google Sheets
    print("\nUploading to Google Sheets...")
    try:
        spreadsheet_url = 'https://docs.google.com/spreadsheets/d/17C8Lo8LI8MUui1R7Gs22bsnXOPmiEv8-YHdjZAt4SSQ/edit?usp=sharing'
        uploader = GoogleSheetsUploader('credentials.json', spreadsheet_url)
        uploader.upload_data(info)
    except FileNotFoundError:
        print("✗ Error: credentials.json not found!")
    except Exception as e:
        print(f"✗ Error: {str(e)}")
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
