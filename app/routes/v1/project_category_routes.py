from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.project_category import ProjectCategory
from app.schemas.request.project_category_req_dto import ProjectCategoryCreateDTO, ProjectCategoryUpdateDTO
from app.schemas.response.project_category_res_dto import ProjectCategoryResponseDTO
from app.schemas.response.project_category_select_dto import ProjectCategorySelectDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService

router = APIRouter()
category_service = BaseCRUDService(ProjectCategory, ProjectCategoryResponseDTO)

@router.get("", response_model=BaseResponseDTO, summary="Get all project categories")
async def get_all_categories(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await category_service.get_all(db, page, page_size, is_active)

@router.get("/select", response_model=BaseResponseDTO, summary="Get project categories for selection")
async def get_categories_for_select(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        result = await db.execute(select(ProjectCategory).where(ProjectCategory.is_active == True))
        rows = result.scalars().all()
        data_list = [ProjectCategorySelectDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Categories fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(
            success=False, 
            status=500, 
            message=f"Error: {str(e)}",
            totalcount=0, 
            data=None
        )

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get category by ID")
async def get_category_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await category_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create project category")
async def create_category(
    data: ProjectCategoryCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await category_service.create(db, data, created_by=current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update project category")
async def update_category(
    id: int,
    data: ProjectCategoryUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await category_service.update(db, id, data, updated_by=current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update category status (Soft Delete)")
async def update_category_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = ProjectCategoryUpdateDTO(is_active=is_active)
    return await category_service.update(db, id, update_data, updated_by=current_user.id)
