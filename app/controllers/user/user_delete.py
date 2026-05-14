# app/controllers/user/user_delete.py
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from app.services.user_service import delete_user
from app.core.database import get_db

async def delete_user_controller(
    user_id: int, 
    db: AsyncSession = Depends(get_db)
):
    return await delete_user(db, user_id)
