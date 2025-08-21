import time
from app.core.config import get_api_key
from app.services.virustotal import query_ip
from app.utils.file_ops import (
    load_ips_from_file,
    save_ip_to_file,
    save_json_response,
    ensure_directories
)

def main():
    api_key = get_api_key()
    ensure_directories()

    ips = load_ips_from_file()
    for index, ip in enumerate(ips, start=1):
        response = query_ip(ip, api_key)

        if response is None:
            save_ip_to_file(ip, "app/data/not_found_ips.txt")
        else:
            save_json_response(ip, response, directory="app/data/responses")

            stats = response.get("data", {}).get("attributes", {}).get("last_analysis_stats", {})
            if stats.get("malicious", 0) > 0 or stats.get("suspicious", 0) > 0:
                save_ip_to_file(ip, "app/data/malicious_ips.txt")

        print(f"[{index}/{len(ips)}] Processed IP: {ip} – sleeping for 15 seconds to respect API rate limit.")
        time.sleep(15)
