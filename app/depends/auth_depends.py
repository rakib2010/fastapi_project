from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.core.secuirity import decode_access_token


security = HTTPBearer()


async def require_user_id(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = decode_access_token(credentials.credentials)
        return int(payload["user_id"])

    except Exception:
        raise HTTPException(status_code=401, detail="Unauthorized access")