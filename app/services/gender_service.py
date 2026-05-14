"""
Gender Service - Handles gender data operations
"""
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.models.gender import Gender
from app.schemas.response.genderResponseDto import GenderResponseDTO
from app.schemas.response.response import BaseResponseDTO
from app.services.logger_service import logger


class GenderService:

    @staticmethod
    async def get_gender_by_id(db: AsyncSession, gender_id: int):
        """Get a gender by ID."""
        return await db.get(Gender, gender_id)

    @staticmethod
    async def get_all_genders(db: AsyncSession) -> BaseResponseDTO:
        """
        Fetch all genders from DB and return BaseResponseDTO
        """
        try:
            result = await db.execute(
                select(
                    Gender.id,
                    Gender.name,
                    Gender.is_active
                )
            )

            rows = result.mappings().all()

            gender_list: List[GenderResponseDTO] = [
                GenderResponseDTO(
                    id=row["id"],
                    name=row["name"],
                    status=row["is_active"]
                )
                for row in rows
            ]

            return BaseResponseDTO(
                success=True,
                status=200,
                message="Genders fetched successfully",
                data=gender_list,
                totalcount=len(gender_list)
            )

        except SQLAlchemyError as e:
            logger.error(f"[GenderService] Database error: {e}")
            return BaseResponseDTO(
                success=False,
                status=500,
                message="Database error occurred while fetching genders",
                data=None,
                totalcount=0
            )

        except Exception as e:
            logger.error(f"[GenderService] Unexpected error: {e}")
            return BaseResponseDTO(
                success=False,
                status=500,
                message="Unexpected error occurred while fetching genders",
                data=None,
                totalcount=0
            )


gender_service = GenderService()
