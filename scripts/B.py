

import requests
import os

# Base URL for the API 
base_url = "http://192.168.1.1/api"  
username = "admin"
password = "AbcAbc"

# Login to obtain a token
credentials = {"username": username, "password": password}
response = requests.post(url=f"{base_url}/login", json=credentials)

# Check if the login was successful and retrieve the token
if response.status_code == 200:
    token = response.json().get("data", {}).get("token")
    print("Login successful. Token obtained:", token)

    # Prepare to upload the ZIP package
    package_file_path = r"snmp.tar_3.gz"  # Replace with the actual ZIP file path

    # Check if the package file exists
    if not os.path.isfile(package_file_path):
        print("Package file does not exist at the specified path.")
    else:
        # Prepare the files for the request
        with open(package_file_path, 'rb') as package_file:
            files = {
                'file': package_file  # Open the file in binary mode
            }

            # Set the headers with the token for authentication
            headers = {
                "Authorization": f"Bearer {token}"
            }

            # Send the request to upload the package
            upload_response = requests.post(
                url=f"{base_url}/package_manager/actions/upload_package",
                files=files,
                headers=headers
            )

            # Check the response for success or failure
            if upload_response.status_code == 200:
                print("Package uploaded successfully.")
            else:
                print("Failed to upload package:", upload_response.json())
else:
    print("Login failed:", response.json())




# Check if the login was successful and retrieve the token
if response.status_code == 200:
    token = response.json().get("data", {}).get("token")
    print("Login successful. Token obtained:", token)

    # Prepare to install the package
    custom_value = "1"  
    language_value = "1"  
    package_name = "snmp.tar_3.gz"
    # Prepare the payload
    payload = {
        "data": {
            "custom": custom_value,
            "language": language_value,
            "package": package_name
        }
    }

    # Set the headers with the token for authentication
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Send the request to install the package
    install_response = requests.post(
        url=f"{base_url}/package_manager/actions/install_package",
        json=payload,
        headers=headers
    )

    # Check the response for success or failure
    if install_response.status_code == 200:
        print("Package installed successfully.")
    else:
        print("Failed to install package:", install_response.json())
else:
    print("Login failed:", response.json())


# Check if login was successful
if response.status_code == 200:
    token = response.json().get("data", {}).get("token")
    print("Login successful. Token obtained.")

    # Set the headers for subsequent requests
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Request to get the current SNMP agent configuration
    snmp_config_url = f"{base_url}/snmp/agent/config"
    snmp_response = requests.get(url=snmp_config_url, headers=headers)

    # Check if the SNMP configuration request was successful
    if snmp_response.status_code == 200:
        snmp_config = snmp_response.json()
        print("Current SNMP Configuration:", snmp_config)

        # Extract the current configuration data
        current_data = snmp_config.get("data", [{}])[0]  # Get the first item in the data list

        # Prepare the update data based on the current configuration
        update_data = {
            "id": current_data.get("id", "general"),  # Use existing id or default to "general"
            "enabled": "1",  # Enable SNMP
            "allow_ra": "1",  # Allow remote access
            "ip_type": current_data.get("ip_type", "ipv4"),  # Keep existing IP type
            "port": current_data.get("port", "161"),  # Keep existing port
            "v1mode": "0",  # Enable SNMP v1
            "v2cmode": current_data.get("v2cmode", "1"),  # Keep existing v2c mode
            "v3mode": "0"   # Keep SNMP v3 disabled
        }

        # Send the update request
        update_response = requests.put(url=snmp_config_url, headers=headers, json={"data": [update_data]})

        # Check if the update was successful
        if update_response.status_code == 200:
            print("SNMP configuration updated successfully.")
        else:
            print("Failed to update SNMP configuration:", update_response.status_code, update_response.text)
    else:
        print("Failed to retrieve SNMP configuration:", snmp_response.status_code, snmp_response.text)
else:
    print("Login failed:", response.status_code, response.text)





# Check if login was successful
if response.status_code == 200:
    token = response.json().get("data", {}).get("token")
    print("Login successful. Token obtained.")

    # Set the headers for subsequent requests
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Request to get the current SNMP communities configuration
    snmp_communities_config_url = f"{base_url}/snmp/communities/config"
    snmp_communities_response = requests.get(url=snmp_communities_config_url, headers=headers)

    # Check if the SNMP communities configuration request was successful
    if snmp_communities_response.status_code == 200:
        snmp_communities_config = snmp_communities_response.json()
        
        # Check if the response indicates success
        if snmp_communities_config.get("success"):
            print("Current SNMP Communities Configuration:")
            print(snmp_communities_config)
        else:
            print("Failed to retrieve SNMP communities configuration: Success flag is false.")
    else:
        print("Failed to retrieve SNMP communities configuration:", snmp_communities_response.status_code, snmp_communities_response.text)
else:
    print("Login failed:", response.status_code, response.text)




# Check if the login was successful and retrieve the token
if response.status_code == 200:
    token = response.json().get("data", {}).get("token")
    print("Login successful. Token obtained:", token)

    # Prepare to configure SNMP community
    snmp_community_config = {
        "id": "general",  # Replace with the actual ID
        "community": "tejaratSNMP",  # Replace with the actual community string
        "ipaddr": "0.0.0.0",  # Replace with the actual IP address
        "netmask": "0",  # Replace with the actual netmask
        "secname": "ro"  # Replace with the actual security name
    }

    # Prepare the payload
    payload = {
        "data": snmp_community_config  # Send the community config as an object
    }

    # Set the headers with the token for authentication
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Send the request to configure SNMP communities
    config_response = requests.post(
        url=f"{base_url}/snmp/communities/config",
        json=payload,
        headers=headers
    )

    # Check the response for success or failure
    if config_response.status_code == 200:
        print("SNMP community configured successfully.")
    else:
        print("Failed to configure SNMP community:", config_response.json())
else:
    print("Login failed:", response.json())
    
    
    
    # Check if login was successful
if response.status_code == 200:
    token = response.json().get("data", {}).get("token")
    print("Login successful. Token obtained.")

    # Set the headers for subsequent requests
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # Request to get the current SNMP communities configuration
    snmp_communities_config_url = f"{base_url}/snmp/communities/config"
    snmp_communities_response = requests.get(url=snmp_communities_config_url, headers=headers)

    # Check if the SNMP communities configuration request was successful
    if snmp_communities_response.status_code == 200:
        snmp_communities_config = snmp_communities_response.json()
        
        # Check if the response indicates success
        if snmp_communities_config.get("success"):
            print("Current SNMP Communities Configuration:")
            print(snmp_communities_config)

            # Find the community with ID "public" and delete it
            for community in snmp_communities_config.get("data", []):
                if community.get("id") == "public":
                    community_id = community.get("id")
                    delete_url = f"{base_url}/snmp/communities/config/{community_id}"
                    
                    # Send the DELETE request
                    delete_response = requests.delete(url=delete_url, headers=headers)

                    # Check if the delete was successful
                    if delete_response.status_code == 200:
                        print(f"SNMP community with ID '{community_id}' deleted successfully.")
                    else:
                        print(f"Failed to delete SNMP community with ID '{community_id}':", delete_response.status_code, delete_response.text)
                    break
            else:
                print("No SNMP community with ID 'public' found.")
        else:
            print("Failed to retrieve SNMP communities configuration: Success flag is false.")
    else:
        print("Failed to retrieve SNMP communities configuration:", snmp_communities_response.status_code, snmp_communities_response.text)
else:
    print("Login failed:", response.status_code, response.text)
