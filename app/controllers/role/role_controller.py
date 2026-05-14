from sqlalchemy.ext.asyncio import AsyncSession

from app.services.role_service import RoleService

async def get_all_roles_controller(db: AsyncSession):
    return await RoleService.get_all_roles(db)