import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Key ko clean karne ke liye encode-decode hack use karein
raw_key = os.getenv("RAPIDAPI_KEY", "")
API_KEY = raw_key.encode('ascii', 'ignore').decode('ascii').strip()
API_HOST = os.getenv("RAPIDAPI_HOST", "").strip()

def get_live_matches():
    """Live matches fetch karne ka logic [cite: 144, 145]"""
    url = f"https://{API_HOST}/matches/v1/live"
    
    # Headers mein key ko saaf rakhein [cite: 171]
    headers = {
        "X-RapidAPI-Key": API_KEY,
        "X-RapidAPI-Host": API_HOST
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"Status {response.status_code}", "detail": response.text}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    if not API_KEY:
        print("Error: API Key nahi mili! .env file check karein.")
    else:
        print("Fetching Live Matches...")
        print(get_live_matches())
    
