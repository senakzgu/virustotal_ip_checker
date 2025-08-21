import os
import json
from typing import List

def ensure_directories():
    os.makedirs("app/data/responses", exist_ok=True)

def load_ips_from_file(filepath: str = "app/data/ips.txt") -> List[str]:
    with open(filepath, "r") as f:
        return [line.strip() for line in f if line.strip()]

def save_ip_to_file(ip: str, filepath: str):
    with open(filepath, "a") as f:
        f.write(ip + "\n")

def save_json_response(ip: str, data: dict, directory: str):
    filename = os.path.join(directory, f"{ip}.json")
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
