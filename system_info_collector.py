import platform
import socket
import subprocess
import uuid
import psutil
import wmi
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import json
import os
import tempfile

# Load credentials from external file (not included in git)
def load_credentials():
    """Load credentials from credentials.json file"""
    try:
        with open('credentials.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error: credentials.json file not found!")
        print("Please ensure credentials.json is in the same directory as this script.")
        return None

class SystemInfoCollector:
    def __init__(self):
        self.computer = wmi.WMI()
        
    def get_device_type(self):
        """Identify if device is Desktop, Laptop, or Tablet"""
        try:
            chassis_types = {
                1: "Other", 2: "Unknown", 3: "Desktop", 4: "Low Profile Desktop",
                5: "Pizza Box", 6: "Mini Tower", 7: "Tower", 8: "Portable",
                9: "Laptop", 10: "Notebook", 11: "Hand Held", 12: "Docking Station",
                13: "All in One", 14: "Sub Notebook", 15: "Space-Saving",
                16: "Lunch Box", 17: "Main System Chassis", 18: "Expansion Chassis",
                19: "SubChassis", 20: "Bus Expansion Chassis", 21: "Peripheral Chassis",
                22: "Storage Chassis", 23: "Rack Mount Chassis", 24: "Sealed-Case PC",
                30: "Tablet", 31: "Convertible", 32: "Detachable"
            }
            
            for chassis in self.computer.Win32_SystemEnclosure():
                for chassis_type in chassis.ChassisTypes:
                    device_type = chassis_types.get(chassis_type, "Unknown")
                    if chassis_type in [8, 9, 10, 14, 31, 32]:
                        return "Laptop"
                    elif chassis_type in [30]:
                        return "Tablet"
                    elif chassis_type in [3, 4, 5, 6, 7, 13, 15, 16]:
                        return "Desktop"
            return "Unknown"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_model(self):
        """Get the device model"""
        try:
            device_type = self.get_device_type()
            for system in self.computer.Win32_ComputerSystem():
                manufacturer = system.Manufacturer
                model = system.Model
                
                # Format for laptop: "HP Laptop 15s-fd0xxx"
                if device_type == "Laptop":
                    return f"{manufacturer} Laptop {model}"
                else:
                    return f"{manufacturer} {model}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_ram(self):
        """Get RAM information"""
        try:
            ram_bytes = psutil.virtual_memory().total
            ram_gb = round(ram_bytes / (1024**3), 2)
            return f"{ram_gb} GB"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_cpu(self):
        """Get CPU information"""
        try:
            for processor in self.computer.Win32_Processor():
                return processor.Name
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_ip_address(self):
        """Get local IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception as e:
            return "Unable to get IP"
    
    def get_mac_address(self):
        """Get MAC address"""
        try:
            mac = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff)
                           for elements in range(0, 2*6, 2)][::-1])
            return mac.upper()
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_serial_number(self):
        """Get device serial number"""
        try:
            for bios in self.computer.Win32_BIOS():
                return bios.SerialNumber
        except Exception as e:
            return f"Error: {str(e)}"
    
    def get_storage_info(self):
        """Get storage information including type (SSD/HDD) and capacity"""
        try:
            storage_list = []
            for disk in self.computer.Win32_DiskDrive():
                # Get disk size
                size_bytes = int(disk.Size)
                size_gb = round(size_bytes / (1024**3), 2)
                
                # Determine if SSD or HDD
                # Method 1: Check media type
                disk_type = "HDD"  # Default
                try:
                    # Get physical disk info
                    for physical_disk in self.computer.Win32_PhysicalMedia():
                        if physical_disk.Tag == disk.DeviceID:
                            media_type = str(physical_disk.MediaType).lower()
                            if 'ssd' in media_type or 'solid state' in media_type:
                                disk_type = "SSD"
                except:
                    pass
                
                # Method 2: Check for NVMe (usually SSD)
                model = disk.Model if disk.Model else ""
                interface = disk.InterfaceType if disk.InterfaceType else ""
                
                if 'nvme' in model.lower() or 'nvme' in interface.lower():
                    disk_type = "SSD"
                elif 'ssd' in model.lower():
                    disk_type = "SSD"
                
                storage_list.append(f"{size_gb} GB {disk_type}")
            
            return " + ".join(storage_list) if storage_list else "Unknown"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def collect_all_info(self):
        """Collect all system information"""
        info = {
            "Device Type": self.get_device_type(),
            "Model": self.get_model(),
            "RAM": self.get_ram(),
            "CPU": self.get_cpu(),
            "Storage": self.get_storage_info(),
            "IP Address": self.get_ip_address(),
            "MAC Address": self.get_mac_address(),
            "Serial Number": self.get_serial_number()
        }
        return info

class GoogleSheetsUploader:
    def __init__(self, spreadsheet_url):
        """Initialize Google Sheets connection using credentials from file"""
        scope = ['https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive']
        
        # Load credentials from file
        credentials_data = load_credentials()
        if not credentials_data:
            raise Exception("Failed to load credentials")
        
        creds = Credentials.from_service_account_info(credentials_data, scopes=scope)
        self.client = gspread.authorize(creds)
        self.spreadsheet_url = spreadsheet_url
    
    def upload_data(self, data):
        """Upload data to Google Sheets - each device in a new row"""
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
    print("        SYSTEM INFORMATION COLLECTOR")
    print("=" * 60)
    print()
    
    # Collect system information
    print("Collecting system information...")
    collector = SystemInfoCollector()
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
        uploader = GoogleSheetsUploader(spreadsheet_url)
        uploader.upload_data(info)
    except Exception as e:
        print(f"✗ Error: {str(e)}")
    
    print("\nPress Enter to exit...")
    input()

if __name__ == "__main__":
    main()
