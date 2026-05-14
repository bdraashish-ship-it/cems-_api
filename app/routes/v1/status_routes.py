from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.status import Status
from app.schemas.request.status_req_dto import StatusCreateDTO, StatusUpdateDTO
from app.schemas.response.status_res_dto import StatusResponseDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService

router = APIRouter()
status_service = BaseCRUDService(Status, StatusResponseDTO)

@router.get("", response_model=BaseResponseDTO, summary="Get all statuses")
async def get_all_statuses(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await status_service.get_all(db, page, page_size, is_active)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get status by ID")
async def get_status_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await status_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create status")
async def create_status(
    data: StatusCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await status_service.create(db, data, created_by=current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update status")
async def update_status(
    id: int,
    data: StatusUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await status_service.update(db, id, data, updated_by=current_user.id)

@router.patch("/{id}", response_model=BaseSuccessResponseDTO, summary="Partial update status")
async def partial_update_status(
    id: int,
    data: StatusUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await status_service.update(db, id, data, updated_by=current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update status active state")
async def update_status_state(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = StatusUpdateDTO(is_active=is_active)
    return await status_service.update(db, id, update_data, updated_by=current_user.id)
