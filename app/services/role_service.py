"""
Role Service - Handles role data operations
"""
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.models.role import Role
from app.schemas.response.roleResponseDto import RoleResponseDTO
from app.schemas.response.response import BaseResponseDTO
from app.services.logger_service import logger


class RoleService:

    @staticmethod
    async def get_role_by_id(db: AsyncSession, role_id: int):
        """Get a role by ID."""
        return await db.get(Role, role_id)

    @staticmethod
    async def get_all_roles(db: AsyncSession) -> BaseResponseDTO:
        """
        Fetch all roles from DB and return BaseResponseDTO
        """
        try:
            result = await db.execute(
                select(
                    Role.id,
                    Role.name,
                    Role.description,
                    Role.is_active
                )
            )

            rows = result.mappings().all()

            role_list: List[RoleResponseDTO] = [
                RoleResponseDTO(
                    id=row["id"],
                    name=row["name"],
                    description=row["description"],
                    status=row["is_active"]
                )
                for row in rows
            ]

            return BaseResponseDTO(
                success=True,
                status=200,
                message="Roles fetched successfully",
                data=role_list,
                totalcount=len(role_list)
            )

        except SQLAlchemyError as e:
            logger.error(f"[RoleService] Database error: {e}")
            return BaseResponseDTO(
                success=False,
                status=500,
                message="Database error occurred while fetching roles",
                data=None,
                totalcount=0
            )

        except Exception as e:
            logger.error(f"[RoleService] Unexpected error: {e}")
            return BaseResponseDTO(
                success=False,
                status=500,
                message="Unexpected error occurred while fetching roles",
                data=None,
                totalcount=0
            )


role_service = RoleService()
