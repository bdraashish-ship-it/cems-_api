# app/dependencies/auth.py
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from app.controllers.user.user_get import get_user_controller
from app.core.database import get_db
from app.services.user_service import auth_service

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db),
):
    """
    Fetch full user object from DB (for routes needing user details).
    """
    token = credentials.credentials
    payload = auth_service.decode_access_token(token)
    user_id = payload.get("user_id")

    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token: missing user_id")

    user = await get_user_controller(user_id, db)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


async def get_token_data(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    """
    Lightweight helper to get user_id and role_id without DB call.
    Returns: {"user_id": int, "role_id": int, ...}
    """
    token = credentials.credentials
    payload = auth_service.decode_access_token(token)
    return payload
