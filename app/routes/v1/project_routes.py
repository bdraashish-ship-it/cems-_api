from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.request.project_req_dto import ProjectCreateDTO, ProjectUpdateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.project_service import ProjectService

router = APIRouter()
project_service = ProjectService()

@router.get("", response_model=BaseResponseDTO, summary="Get all projects")
async def get_all_projects(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await project_service.get_all(db, page, page_size, is_active)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get project by ID")
async def get_project_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await project_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create project with sites and members")
async def create_project(
    data: ProjectCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await project_service.create(db, data, created_by=current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update project")
async def update_project(
    id: int,
    data: ProjectUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await project_service.update(db, id, data, updated_by=current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update project status (Soft Delete)")
async def update_project_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = ProjectUpdateDTO(is_active=is_active)
    return await project_service.update(db, id, update_data, updated_by=current_user.id)
