import os
from dotenv import load_dotenv

load_dotenv()

def get_api_key() -> str:
    api_key = os.getenv("VT_API_KEY")
    if not api_key:
        raise EnvironmentError("VirusTotal API key is not set in the .env file (VT_API_KEY).")
    return api_key
