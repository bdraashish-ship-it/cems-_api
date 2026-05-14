from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.request.designation_req_dto import DesignationCreateDTO, DesignationUpdateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.controllers.master.designation_controller import (
    create_designation_controller,
    update_designation_controller,
    update_designation_status_controller,
    list_designations_controller,
    get_designation_controller
)

router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all designations")
async def get_all_designations(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await list_designations_controller(db, page, page_size, is_active)

@router.get("/select", response_model=BaseResponseDTO, summary="Get designations for selection")
async def get_designations_for_select(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    from sqlalchemy import select
    from app.models.designation import Designation
    from app.schemas.response.designation_select_dto import DesignationSelectDTO
    
    try:
        result = await db.execute(select(Designation).where(Designation.is_active == True))
        rows = result.scalars().all()
        data_list = [DesignationSelectDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Designations fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get designation by ID")
async def get_designation_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await get_designation_controller(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create designation")
async def create_designation(
    designation_in: DesignationCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await create_designation_controller(db, designation_in, current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update designation")
async def update_designation(
    id: int,
    designation_in: DesignationUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await update_designation_controller(db, id, designation_in, current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update designation status (Soft Delete)")
async def update_designation_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await update_designation_status_controller(db, id, is_active, current_user.id)
