from fastapi import APIRouter, Depends, Query, Form, File, UploadFile, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.request.site_req_dto import SiteCreateDTO, SiteUpdateDTO, SiteImageDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.site_service import SiteService
from app.core.file_utils import save_uploaded_file
import json

router = APIRouter()
site_service = SiteService()

@router.get("", response_model=BaseResponseDTO, summary="Get all sites")
async def get_all_sites(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await site_service.get_all(db, page, page_size, is_active)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get site by ID")
async def get_site_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await site_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create site with images")
async def create_site(
    name: str = Form(...),
    site_code: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    start_date: Optional[str] = Form(None),
    end_date: Optional[str] = Form(None),
    site_type_id: Optional[int] = Form(None),
    client_id: Optional[int] = Form(None),
    status_id: Optional[int] = Form(None),
    employee_ids: Optional[str] = Form(None), # Expecting JSON string of list
    project_ids: Optional[str] = Form(None),  # Expecting JSON string of list
    is_active: bool = Form(True),
    images: List[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        # Parse employee_ids if provided
        emp_ids = []
        if employee_ids:
            emp_ids = json.loads(employee_ids)
            
        # Parse project_ids if provided
        proj_ids = []
        if project_ids:
            proj_ids = json.loads(project_ids)
            
        # Handle image uploads
        image_dtos = []
        if images:
            for img in images:
                filename = await save_uploaded_file(img, "site_gallery")
                image_dtos.append(SiteImageDTO(image_path=filename, is_primary=False))
        
        site_in = SiteCreateDTO(
            name=name,
            site_code=site_code,
            description=description,
            start_date=start_date,
            end_date=end_date,
            site_type_id=site_type_id,
            client_id=client_id,
            status_id=status_id,
            employee_ids=emp_ids,
            project_ids=proj_ids,
            is_active=is_active,
            images=image_dtos
        )
        
        return await site_service.create(db, site_in, created_by=current_user.id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update site with images")
async def update_site(
    id: int,
    name: Optional[str] = Form(None),
    site_code: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    start_date: Optional[str] = Form(None),
    end_date: Optional[str] = Form(None),
    status_date: Optional[str] = Form(None),
    site_type_id: Optional[int] = Form(None),
    client_id: Optional[int] = Form(None),
    status_id: Optional[int] = Form(None),
    employee_ids: Optional[str] = Form(None),
    project_ids: Optional[str] = Form(None),
    is_active: Optional[bool] = Form(None),
    images: List[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        emp_ids = None
        if employee_ids:
            emp_ids = json.loads(employee_ids)

        proj_ids = None
        if project_ids:
            proj_ids = json.loads(project_ids)
            
        image_dtos = None
        if images:
            image_dtos = []
            for img in images:
                filename = await save_uploaded_file(img, "site_gallery")
                image_dtos.append(SiteImageDTO(image_path=filename, is_primary=False))
        
        site_update = SiteUpdateDTO(
            name=name,
            site_code=site_code,
            description=description,
            start_date=start_date,
            end_date=end_date,
            status_date=status_date,
            site_type_id=site_type_id,
            client_id=client_id,
            status_id=status_id,
            employee_ids=emp_ids,
            project_ids=proj_ids,
            is_active=is_active,
            images=image_dtos
        )
        
        return await site_service.update(db, id, site_update, updated_by=current_user.id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update site status (Soft Delete)")
async def update_site_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = SiteUpdateDTO(is_active=is_active)
    return await site_service.update(db, id, update_data, updated_by=current_user.id)
