from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.material import Material
from app.schemas.request.material_req_dto import MaterialCreateDTO, MaterialUpdateDTO
from app.schemas.response.material_res_dto import MaterialResponseDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.material_service import MaterialService

router = APIRouter()
material_service = MaterialService()

@router.get("", response_model=BaseResponseDTO, summary="Get all materials")
async def get_all_materials(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_service.get_all(db, page, page_size, is_active)

@router.get("/select", response_model=BaseResponseDTO, summary="Get materials for selection")
async def get_materials_for_select(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    from sqlalchemy import select
    from app.schemas.response.material_select_dto import MaterialSelectDTO
    
    try:
        result = await db.execute(select(Material).where(Material.is_active == True))
        rows = result.scalars().all()
        data_list = [MaterialSelectDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Materials fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get material by ID")
async def get_material_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create material")
async def create_material(
    data: MaterialCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_service.create(db, data, created_by=current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update material")
async def update_material(
    id: int,
    data: MaterialUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_service.update(db, id, data, updated_by=current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update material status")
async def update_material_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = MaterialUpdateDTO(is_active=is_active)
    return await material_service.update(db, id, update_data, updated_by=current_user.id)
