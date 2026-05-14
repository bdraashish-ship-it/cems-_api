# app/controllers/user/create_user_controller.py
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from app.schemas.request.create_user_req_dto import UserCreateDTO
from app.services.user_service import create_user
from app.core.database import get_db

async def create_user_controller(
    user: UserCreateDTO, 
    db: AsyncSession = Depends(get_db)
):
    return await create_user(db, user)
