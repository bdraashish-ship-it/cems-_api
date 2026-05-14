from sqlalchemy.ext.asyncio import AsyncSession

from app.services.user_service import update_user_status


async def update_user_status_controller(user_id: int, is_active: bool, db: AsyncSession, updated_by: str = None):
    """Activate or deactivate a user"""
    user = await update_user_status(db, user_id, is_active, updated_by)
    # Return the user object directly as expected by the route response_model
    return user
