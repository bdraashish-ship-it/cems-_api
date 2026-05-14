from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from app.schemas.user import UserUpdate
from app.schemas.response.response import BaseSuccessResponseDTO
from app.services.role_service import RoleService
from app.services.user_service import update_user


async def update_user_controller(
    user_id: int,
    update_data: UserUpdate,
    db: AsyncSession,
    updated_by: int = None,
):
    """Update user information"""

    # Validate role
    if update_data.role_id is not None:

        role = await RoleService.get_role_by_id(
            db,
            update_data.role_id
        )

        if role is None:
            raise HTTPException(
                status_code=400,
                detail="Invalid role_id"
            )

    # Update user
    await update_user(
        db=db,
        user_id=user_id,
        update_data=update_data,
        updated_by=updated_by,
    )

    return BaseSuccessResponseDTO(
        success=True,
        status=200,
        message="User updated successfully"
    )