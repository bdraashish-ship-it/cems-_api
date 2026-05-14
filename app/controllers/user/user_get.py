# app/controllers/user/user_get.py
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from app.services.user_service import get_user_by_id_service  # ✅ correct import

async def get_user_controller(user_id: int, db: AsyncSession):
    user = await get_user_by_id_service(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
