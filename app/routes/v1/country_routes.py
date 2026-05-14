from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models.country import Country
from app.schemas.response.response import BaseResponseDTO

router = APIRouter()

@router.get("/select", response_model=BaseResponseDTO, summary="Get lightweight list of countries for select dropdowns")
async def get_country_select(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Country).where(Country.is_active == True).order_by(Country.name))
    countries = result.scalars().all()
    
    data = [{"id": c.id, "name": c.name} for c in countries]
    
    return {
        "success": True,
        "status": 200,
        "message": "Countries fetched successfully",
        "totalcount": len(data),
        "data": data
    }
