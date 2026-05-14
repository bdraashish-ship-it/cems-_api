from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.controllers.role import get_all_roles_controller
from app.dependencies.auth import get_current_user

router = APIRouter(prefix="/roles", tags=["Roles"])


@router.get("/")
async def list_roles(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user),  # ✅ only authenticated users
):
    return await get_all_roles_controller(db)
