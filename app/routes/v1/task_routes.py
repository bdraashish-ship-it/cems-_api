from fastapi import APIRouter, Depends, Query, Form, File, UploadFile, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.request.task_req_dto import TaskCreateDTO, TaskUpdateDTO, TaskAssignmentDTO, TaskImageDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.task_service import TaskService
from app.core.file_utils import save_uploaded_file
from datetime import date
import json

router = APIRouter()
task_service = TaskService()

@router.get("", response_model=BaseResponseDTO, summary="Get all tasks")
async def get_all_tasks(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await task_service.get_all(db, page, page_size, is_active)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get task by ID")
async def get_task_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await task_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create task with images")
async def create_task(
    title: str = Form(...),
    description: Optional[str] = Form(None),
    start_date: Optional[date] = Form(None),
    end_date: Optional[date] = Form(None),
    task_type_id: Optional[int] = Form(None),
    project_id: Optional[int] = Form(None),
    site_id: Optional[int] = Form(None),
    client_id: Optional[int] = Form(None),
    status_id: Optional[int] = Form(1),
    priority: Optional[str] = Form("Medium"),
    is_active: bool = Form(True),
    assignments: Optional[str] = Form(None), # JSON list of assignments
    images: List[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        assign_dtos = []
        if assignments:
            assign_data = json.loads(assignments)
            assign_dtos = [TaskAssignmentDTO(**a) for a in assign_data]
            
        image_dtos = []
        if images:
            for img in images:
                filename = await save_uploaded_file(img, "task_image")
                image_dtos.append(TaskImageDTO(image_path=filename))
                
        task_in = TaskCreateDTO(
            title=title,
            description=description,
            start_date=start_date,
            end_date=end_date,
            task_type_id=task_type_id,
            project_id=project_id,
            site_id=site_id,
            client_id=client_id,
            status_id=status_id,
            priority=priority,
            is_active=is_active,
            assignments=assign_dtos,
            images=image_dtos
        )
        
        return await task_service.create(db, task_in, created_by=current_user.id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update task with images")
async def update_task(
    id: int,
    title: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    start_date: Optional[date] = Form(None),
    end_date: Optional[date] = Form(None),
    status_date: Optional[date] = Form(None),
    task_type_id: Optional[int] = Form(None),
    project_id: Optional[int] = Form(None),
    site_id: Optional[int] = Form(None),
    client_id: Optional[int] = Form(None),
    status_id: Optional[int] = Form(None),
    priority: Optional[str] = Form(None),
    is_active: Optional[bool] = Form(None),
    assignments: Optional[str] = Form(None),
    images: List[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        assign_dtos = None
        if assignments:
            assign_data = json.loads(assignments)
            assign_dtos = [TaskAssignmentDTO(**a) for a in assign_data]
            
        image_dtos = None
        if images:
            image_dtos = []
            for img in images:
                filename = await save_uploaded_file(img, "task_image")
                image_dtos.append(TaskImageDTO(image_path=filename))
                
        task_update = TaskUpdateDTO(
            title=title,
            description=description,
            start_date=start_date,
            end_date=end_date,
            status_date=status_date,
            task_type_id=task_type_id,
            project_id=project_id,
            site_id=site_id,
            client_id=client_id,
            status_id=status_id,
            priority=priority,
            is_active=is_active,
            assignments=assign_dtos,
            images=image_dtos
        )
        
        return await task_service.update(db, id, task_update, updated_by=current_user.id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update task status")
async def update_task_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = TaskUpdateDTO(is_active=is_active)
    return await task_service.update(db, id, update_data, updated_by=current_user.id)
