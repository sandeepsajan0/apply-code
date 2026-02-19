import json
import hmac
import hashlib
import os
import requests
from datetime import datetime, timezone

def apply():
    name = os.getenv("USER_NAME", "Sandeep Chauhan")
    email = os.getenv("USER_EMAIL")
    resume_link = os.getenv("RESUME_LINK")
    secret = os.getenv("SECRET")
    url = os.getenv("URL")

    repo_name = os.getenv("GITHUB_REPOSITORY")
    run_id = os.getenv("GITHUB_RUN_ID")
    
    data = {
        "name": name,
        "email": email,
        "resume_link": resume_link,
        "repository_link": f"https://github.com/repo_name",
        "action_run_link": f"https://github.com/repo_name/actions/runs/run_id",
        "timestamp": datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')
    }

    # Canonicalize: Sort keys, no extra whitespace
    payload = json.dumps(data, sort_keys=True, separators=(',', ':')).encode('utf-8')
    
    # Generate HMAC-SHA256 signature
    signature = hmac.new(secret.encode('utf-8'), payload, hashlib.sha256).hexdigest()
    
    # Headers
    headers = {
        "Content-Type": "application/json",
        "X-Signature-256": f"sha256={signature}"
    }

    response = requests.post(url, data=payload, headers=headers)
    
    if response.status_code == 200:
        result = response.json()
        print(f"Success! Receipt: {result.get('receipt')}")
    else:
        print(f"Failed: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    apply()
