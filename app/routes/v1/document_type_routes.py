from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.models.document_type import DocumentType
from app.schemas.request.document_type_req_dto import DocumentTypeCreateDTO, DocumentTypeUpdateDTO
from app.schemas.response.document_type_res_dto import DocumentTypeResponseDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService

router = APIRouter()
document_type_service = BaseCRUDService(DocumentType, DocumentTypeResponseDTO)

@router.get("", response_model=BaseResponseDTO, summary="Get all document types")
async def get_all_document_types(
    page: int = Query(None, ge=1),
    page_size: int = Query(None, ge=1, le=100),
    is_active: bool = Query(None, description="Filter by active status"),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await document_type_service.get_all(db, page, page_size, is_active)

@router.get("/select", response_model=BaseResponseDTO, summary="Get document types for selection")
async def get_document_types_for_select(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    from sqlalchemy import select
    from app.schemas.response.document_type_select_dto import DocumentTypeSelectDTO
    
    try:
        result = await db.execute(select(DocumentType).where(DocumentType.is_active == True))
        rows = result.scalars().all()
        data_list = [DocumentTypeSelectDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Document types fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get document type by ID")
async def get_document_type_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await document_type_service.get_by_id(db, id)

@router.post("", response_model=BaseSuccessResponseDTO, summary="Create document type")
async def create_document_type(
    data: DocumentTypeCreateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await document_type_service.create(db, data, created_by=current_user.id)

@router.put("/{id}", response_model=BaseSuccessResponseDTO, summary="Update document type")
async def update_document_type(
    id: int,
    data: DocumentTypeUpdateDTO,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await document_type_service.update(db, id, data, updated_by=current_user.id)

@router.patch("/{id}/status", response_model=BaseSuccessResponseDTO, summary="Update document type status")
async def update_document_type_status(
    id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    update_data = DocumentTypeUpdateDTO(is_active=is_active)
    return await document_type_service.update(db, id, update_data, updated_by=current_user.id)
