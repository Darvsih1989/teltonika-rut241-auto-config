import requests
import os
import time

# Base URL for the API 
BASE_URL = "http://192.168.1.1/api"  
USERNAME = "admin"

def get_password():
    """Prompt the user for a password and validate it."""
    while True:
        password = input("Enter First log in PASSWORD: ")
        if not password:
            print("Error: Password cannot be empty. Please try again.")
        elif len(password) < 7:
            print("Error: Password must be at least 7 characters long. Please try again.")
        else:
            return password

def login(username, password):
    """Log in to the device and return the token."""
    credentials = {"username": username, "password": password}
    response = requests.post(url=f"{BASE_URL}/login", json=credentials)

    if response.status_code == 200:
        token = response.json().get("data", {}).get("token")
        print("Login successful. Token obtained:", token)
        return token
    else:
        print("Login failed:", response.json())
        return None

def upload_firmware(token, firmware_file_path, force_upgrade="1", keep_settings="1"):
    """Upload firmware to the device."""
    if not os.path.isfile(firmware_file_path):
        print("Firmware file does not exist at the specified path:", firmware_file_path)
        return

    with open(firmware_file_path, 'rb') as firmware_file:
        files = {'file': firmware_file}
        data = {
            "force_upgrade": force_upgrade,
            "keep_settings": keep_settings
        }
        headers = {"Authorization": f"Bearer {token}"}

        upload_response = requests.post(
            url=f"{BASE_URL}/firmware/actions/upload_device_firmware",
            data=data,
            files=files,
            headers=headers
        )

        if upload_response.status_code == 200:
            print("Firmware uploaded successfully.")
        else:
            print("Failed to upload firmware:", upload_response.json())

def change_password(username, old_password, new_password):
    """Change the password for the device."""
    # Obtain a new token before changing the password
    token = login(username, old_password)
    if not token:
        return  # Exit if login fails

    change_password_payload = {
        "data": {
            "password": new_password,
            "password_confirm": new_password  # Confirming with the same new password
        }
    }
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    change_password_response = requests.post(
        url=f"{BASE_URL}/system/actions/change_password_firstlogin",
        json=change_password_payload,
        headers=headers
    )

    if change_password_response.status_code == 200:
        print("Password changed successfully.")
    else:
        print("Failed to change password:", change_password_response.json())

def main():
    password = get_password()  # Get a valid password
    token = login(USERNAME, password)

    if token:
        firmware_file_path = r"RUT2M_R_00.07.09_WEBUI.bin"
        upload_firmware(token, firmware_file_path)

        # Sleep for 5 minutes (300 seconds) with periodic status updates
        print("Waiting for 5 minutes before changing the password...")
        for i in range(5):
            print(f"Sleeping... {5 - i} minute(s) remaining.")
            time.sleep(60)  # Sleep for 1 minute

        new_password = "Z@ft@Rr0621"  # Replace with the new password
        change_password(USERNAME, password, new_password)  # Re-authenticate to change the password

if __name__ == "__main__":
    main()

