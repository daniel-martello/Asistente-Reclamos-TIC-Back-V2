from fastapi import HTTPException, Request
from app.utils.auth0 import api_client


async def validate_token(access_token: str):
    decoded_token = await api_client.verify_access_token(access_token=access_token)
    return decoded_token


async def token_required(request: Request):
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authorization header is missing or invalid")

    token = auth_header.split(" ")[1]
    try:
        decoded_token = await validate_token(token)
        return decoded_token

    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

