from fastapi import APIRouter, Depends, Query, UploadFile, File, Form, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
import logging

from app.core.database import get_db
from app.core.file_utils import save_uploaded_file
from app.dependencies.auth import get_current_user
from app.schemas.request.client_req_dto import ClientCreateDTO, ClientUpdateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.controllers.project.client_controller import (
    create_client_controller,
    update_client_controller,
    update_client_status_controller,
    list_clients_controller,
    get_client_controller
)

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all clients")
async def get_all_clients(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await list_clients_controller(db, page, page_size, is_active)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get client by ID")
async def get_client_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await get_client_controller(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create client with photo and multiple documents")
async def create_client(
    name: str = Form(...),
    contact_person: Optional[str] = Form(None),
    salutation_id: Optional[int] = Form(None),
    email: Optional[str] = Form(None),
    phone: Optional[str] = Form(None),
    address: Optional[str] = Form(None),
    country_id: Optional[int] = Form(None),
    information: Optional[str] = Form(None),
    gender_id: Optional[int] = Form(None),
    occupation: Optional[str] = Form(None),
    is_active: bool = Form(True),
    photo: Optional[UploadFile] = File(None),
    
    # Multiple Documents
    document_files: List[UploadFile] = File(None),
    document_type_ids: List[int] = Form(None),
    document_numbers: List[str] = Form(None),
    
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        photo_filename = None
        if photo:
            photo_filename = await save_uploaded_file(photo, "profile_photo")
            
        client_in = ClientCreateDTO(
            salutation_id=salutation_id,
            name=name,
            contact_person=contact_person,
            email=email,
            phone=phone,
            address=address,
            country_id=country_id,
            information=information,
            gender_id=gender_id,
            occupation=occupation,
            photo=photo_filename,
            is_active=is_active
        )
        
        return await create_client_controller(
            db, 
            client_in, 
            current_user.id,
            document_files=document_files,
            document_type_ids=document_type_ids,
            document_numbers=document_numbers
        )
    except Exception as e:
        logger.exception("Client creation failed")
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update client and append documents")
async def update_client(
    id: int,
    name: Optional[str] = Form(None),
    contact_person: Optional[str] = Form(None),
    salutation_id: Optional[int] = Form(None),
    email: Optional[str] = Form(None),
    phone: Optional[str] = Form(None),
    address: Optional[str] = Form(None),
    country_id: Optional[int] = Form(None),
    information: Optional[str] = Form(None),
    gender_id: Optional[int] = Form(None),
    occupation: Optional[str] = Form(None),
    is_active: Optional[bool] = Form(None),
    photo: Optional[UploadFile] = File(None),
    
    # Multiple Documents (Append)
    document_files: List[UploadFile] = File(None),
    document_type_ids: List[int] = Form(None),
    document_numbers: List[str] = Form(None),
    
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        photo_filename = None
        if photo:
            photo_filename = await save_uploaded_file(photo, "profile_photo")
            
        client_update = ClientUpdateDTO(
            salutation_id=salutation_id,
            name=name,
            contact_person=contact_person,
            email=email,
            phone=phone,
            address=address,
            country_id=country_id,
            information=information,
            gender_id=gender_id,
            occupation=occupation,
            photo=photo_filename,
            is_active=is_active
        )
        return await update_client_controller(
            db, 
            id, 
            client_update, 
            current_user.id,
            document_files=document_files,
            document_type_ids=document_type_ids,
            document_numbers=document_numbers
        )
    except Exception as e:
        logger.exception("Client update failed")
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update client status (Soft Delete)")
async def update_client_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await update_client_status_controller(db, id, is_active, current_user.id)
