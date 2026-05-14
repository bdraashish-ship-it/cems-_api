from sqlalchemy.ext.asyncio import AsyncSession
from app.services.user_service import software_user_service

async def list_users_controller(
    db: AsyncSession,
    page: int | None = None,
    page_size: int | None = None,
    is_active: bool | None = None
):
    return await software_user_service.get_all_users(db, page=page, page_size=page_size, is_active=is_active)
