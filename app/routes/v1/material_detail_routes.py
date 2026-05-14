from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.request.material_detail_req_dto import MaterialDetailCreateDTO, MaterialDetailUpdateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.material_detail_service import MaterialDetailService

router = APIRouter()
material_detail_service = MaterialDetailService()

@router.get("", response_model=BaseResponseDTO, summary="Get all material details")
async def get_all_material_details(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_detail_service.get_all(db, page, page_size, is_active)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get material detail by ID")
async def get_material_detail_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_detail_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create material detail (Assignment)")
async def create_material_detail(
    data: MaterialDetailCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_detail_service.create(db, data, created_by=current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update material detail")
async def update_material_detail(
    id: int,
    data: MaterialDetailUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await material_detail_service.update(db, id, data, updated_by=current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update material detail status")
async def update_material_detail_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = MaterialDetailUpdateDTO(is_active=is_active)
    return await material_detail_service.update(db, id, update_data, updated_by=current_user.id)
