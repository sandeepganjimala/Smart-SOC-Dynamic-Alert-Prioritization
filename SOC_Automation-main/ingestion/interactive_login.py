import json
import os
from datetime import datetime

def simulate_logins(pipeline_callback=None, dataset_path="users.json"):
    print("\n" + "#" * 50)
    print("      REAL-TIME SOC SIMULATOR [v2.0]      ".center(50))
    print("#" * 50)
    print("Tip: Use 'exit' to terminate the simulation.\n")
    
    if not os.path.exists(dataset_path):
        print(f"Error: Dataset {dataset_path} not found.")
        return []

    with open(dataset_path, "r") as f:
        valid_users = json.load(f)

    events = []

    while True:
        username = input("[LOGIN] Username: ")
        if username.lower() == "exit":
            break

        password = input("[LOGIN] Password: ")
        
        # Simulate advanced forensics
        # In a real app, this would be captured from headers/env
        ip_addr = "192.168.1.105" if username != "admin" else "45.12.88.22" # Attacker IP for admin
        geo = "San Francisco, USA" if ip_addr == "192.168.1.105" else "Unknown (via Proxy)"
        ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"
        device = "DEV-77XC-90" if username != "admin" else "HACK-BOX-v4"

        timestamp = datetime.now()
        
        is_success = False
        if username in valid_users and valid_users[username] == password:
            is_success = True
            print("  >> SUCCESS: Access Granted.\n")
        else:
            print("  >> FAILED: Invalid Credentials.\n")

        event = {
            "timestamp": timestamp,
            "source": "auth",
            "event_id": 4624 if is_success else 4625,
            "event_name": "Logon Success" if is_success else "Logon Failure",
            "event_type": "SUCCESS_LOGIN" if is_success else "FAILED_LOGIN",
            "username": username,
            "ip": ip_addr,
            "geo_location": geo,
            "user_agent": ua,
            "device_id": device
        }
        
        events.append(event)

        # TRIGGER REAL-TIME DETECTION
        if pipeline_callback:
            pipeline_callback(events)

    print(f"\nSimulation terminated. Final Event Count: {len(events)}")
    return events
