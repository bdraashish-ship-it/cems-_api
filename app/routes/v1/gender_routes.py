from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.gender import Gender
from app.schemas.response.gender_select_dto import GenderSelectDTO
from app.schemas.response.response import BaseResponseDTO

router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all genders for selection")
async def get_all_genders(
    db: AsyncSession = Depends(get_db)
):
    try:
        result = await db.execute(select(Gender).where(Gender.is_active == True))
        rows = result.scalars().all()
        data_list = [GenderSelectDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Genders fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(
            success=False, 
            status=500, 
            message=f"Error fetching genders: {str(e)}",
            totalcount=0, 
            data=None
        )
