import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
api_url = os.getenv("GROQ_API_URL")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "model": "llama-3.3-70b-versatile",
    "messages": [
        {"role": "user", "content": "Hello from test script!"}
    ]
}

print("DEBUG Payload:", json.dumps(payload, indent=2))
resp = requests.post(api_url, headers=headers, json=payload)

print("Status:", resp.status_code)
print("Response:", resp.text)
