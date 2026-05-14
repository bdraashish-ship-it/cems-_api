from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.salutation import Salutation
from app.schemas.response.salutation_select_dto import SalutationSelectDTO
from app.schemas.response.response import BaseResponseDTO

router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all salutations for selection")
async def get_all_salutations(
    db: AsyncSession = Depends(get_db)
):
    try:
        result = await db.execute(select(Salutation).where(Salutation.is_active == True))
        rows = result.scalars().all()
        data_list = [SalutationSelectDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Salutations fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(
            success=False, 
            status=500, 
            message=f"Error fetching salutations: {str(e)}",
            totalcount=0, 
            data=None
        )
