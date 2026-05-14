from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.request.site_type_req_dto import SiteTypeCreateDTO, SiteTypeUpdateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.controllers.master.site_type_controller import (
    create_site_type_controller,
    update_site_type_controller,
    update_site_type_status_controller,
    list_site_types_controller,
    get_site_type_controller
)

router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all site types")
async def get_all_site_types(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await list_site_types_controller(db, page, page_size, is_active)

@router.get("/select", response_model=BaseResponseDTO, summary="Get site types for selection")
async def get_site_types_for_select(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    from sqlalchemy import select
    from app.models.site_type import SiteType
    from app.schemas.response.site_type_select_dto import SiteTypeSelectDTO
    
    try:
        result = await db.execute(select(SiteType).where(SiteType.is_active == True))
        rows = result.scalars().all()
        data_list = [SiteTypeSelectDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Site types fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get site type by ID")
async def get_site_type_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await get_site_type_controller(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create site type")
async def create_site_type(
    type_in: SiteTypeCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await create_site_type_controller(db, type_in, current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update site type")
async def update_site_type(
    id: int,
    type_in: SiteTypeUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await update_site_type_controller(db, id, type_in, current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update site type status (Soft Delete)")
async def update_site_type_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await update_site_type_status_controller(db, id, is_active, current_user.id)
