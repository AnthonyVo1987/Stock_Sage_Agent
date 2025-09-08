from fastapi import Depends, HTTPException
from src.config import OPENAI_API_KEY

async def get_api_key(api_key: str = Depends(api_key_header)):
    if api_key != OPENAI_API_KEY:
        raise HTTPException(status_code=403, detail="Could not validate credentials")
    return api_key
