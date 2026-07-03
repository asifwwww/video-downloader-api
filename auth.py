import os
from fastapi import Header, HTTPException

VALID_KEYS = os.getenv("API_KEYS", "").split(",")

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key not in VALID_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key
