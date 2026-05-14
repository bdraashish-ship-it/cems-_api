from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.response.response import BaseResponseDTO
from app.services.gender_service import GenderService


async def get_all_genders_controller(db: AsyncSession):
    return await GenderService.get_all_genders(db)

