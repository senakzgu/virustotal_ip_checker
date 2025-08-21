import requests
from typing import Optional

def query_ip(ip: str, api_key: str) -> Optional[dict]:
    """
    Query VirusTotal API for the given IP address.
    Returns the response JSON as dict if found, otherwise None.
    """
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
    headers = {
        "accept": "application/json",
        "x-apikey": api_key
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            return None  # Not found
        else:
            print(f"[!] Unexpected status code {response.status_code} for IP: {ip}")
            return None
    except requests.RequestException as e:
        print(f"[!] Error querying IP {ip}: {e}")
        return None
