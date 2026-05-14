from fastapi import APIRouter, Depends, Query, UploadFile, File, Form, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
import logging

from app.core.database import get_db
from app.core.file_utils import save_uploaded_file
from app.dependencies.auth import get_current_user
from app.schemas.request.employee_req_dto import EmployeeCreateDTO, EmployeeUpdateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.controllers.employee.employee_controller import (
    create_employee_controller,
    update_employee_controller,
    update_employee_status_controller,
    list_employees_controller,
    get_employee_controller
)

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all employees")
async def get_all_employees(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await list_employees_controller(db, page, page_size, is_active)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get employee by ID")
async def get_employee_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await get_employee_controller(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create employee with photo and document")
async def create_employee(
    full_name: str = Form(...),
    email: str = Form(...),
    salutation_id: Optional[int] = Form(None),
    gender_id: Optional[int] = Form(None),
    phone: Optional[str] = Form(None),
    join_date: Optional[str] = Form(None),
    designation_id: Optional[int] = Form(None),
    document_type_id: Optional[int] = Form(None),
    employee_code: Optional[str] = Form(None),
    blood_group: Optional[str] = Form(None),
    emergency_contact_name: Optional[str] = Form(None),
    emergency_contact_phone: Optional[str] = Form(None),
    information: Optional[str] = Form(None),
    is_active: bool = Form(True),
    profile_photo: Optional[UploadFile] = File(None),
    document_file: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        photo_filename = None
        if profile_photo:
            photo_filename = await save_uploaded_file(profile_photo, "profile_photo")
        
        doc_filename = None
        if document_file:
            doc_filename = await save_uploaded_file(document_file, "documents")
            
        employee_in = EmployeeCreateDTO(
            salutation_id=salutation_id,
            full_name=full_name,
            gender_id=gender_id,
            email=email,
            phone=phone,
            join_date=join_date,
            designation_id=designation_id,
            document_type_id=document_type_id,
            employee_code=employee_code,
            blood_group=blood_group,
            emergency_contact_name=emergency_contact_name,
            emergency_contact_phone=emergency_contact_phone,
            information=information,
            profile_photo=photo_filename,
            document_file=doc_filename,
            is_active=is_active
        )
        
        return await create_employee_controller(db, employee_in, current_user.id)
    except Exception as e:
        logger.exception("Employee creation failed")
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update employee with photo and document")
async def update_employee(
    id: int,
    full_name: Optional[str] = Form(None),
    email: Optional[str] = Form(None),
    salutation_id: Optional[int] = Form(None),
    gender_id: Optional[int] = Form(None),
    phone: Optional[str] = Form(None),
    join_date: Optional[str] = Form(None),
    designation_id: Optional[int] = Form(None),
    document_type_id: Optional[int] = Form(None),
    employee_code: Optional[str] = Form(None),
    blood_group: Optional[str] = Form(None),
    emergency_contact_name: Optional[str] = Form(None),
    emergency_contact_phone: Optional[str] = Form(None),
    information: Optional[str] = Form(None),
    is_active: Optional[bool] = Form(None),
    profile_photo: Optional[UploadFile] = File(None),
    document_file: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        photo_filename = None
        if profile_photo:
            photo_filename = await save_uploaded_file(profile_photo, "profile_photo")
            
        doc_filename = None
        if document_file:
            doc_filename = await save_uploaded_file(document_file, "documents")
            
        employee_update = EmployeeUpdateDTO(
            salutation_id=salutation_id,
            full_name=full_name,
            gender_id=gender_id,
            email=email,
            phone=phone,
            join_date=join_date,
            designation_id=designation_id,
            document_type_id=document_type_id,
            employee_code=employee_code,
            blood_group=blood_group,
            emergency_contact_name=emergency_contact_name,
            emergency_contact_phone=emergency_contact_phone,
            information=information,
            is_active=is_active,
            profile_photo=photo_filename,
            document_file=doc_filename
        )
        return await update_employee_controller(db, id, employee_update, current_user.id)
    except Exception as e:
        logger.exception("Employee update failed")
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update employee status (Soft Delete)")
async def update_employee_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await update_employee_status_controller(db, id, is_active, current_user.id)
