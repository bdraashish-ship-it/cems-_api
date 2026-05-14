from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, UploadFile
from typing import List, Optional
from app.models.client import Client, ClientDocument
from app.schemas.request.client_req_dto import ClientCreateDTO, ClientUpdateDTO
from app.schemas.response.client_res_dto import ClientResponseDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService
from app.core.file_utils import save_uploaded_file

client_service = BaseCRUDService(Client, ClientResponseDTO)

async def create_client_controller(
    db: AsyncSession, 
    client_in: ClientCreateDTO, 
    created_by: int,
    document_files: List[UploadFile] = None,
    document_type_ids: List[int] = None,
    document_numbers: List[str] = None
):
    # 1. Create the client first
    response = await client_service.create(db, client_in, created_by)
    if not response.success:
        return response
    
    client_id = response.data["id"]
    
    # 2. Add documents if provided
    if document_files and document_type_ids:
        for i, file in enumerate(document_files):
            if i < len(document_type_ids):
                file_path = await save_uploaded_file(file, "documents")
                doc_number = document_numbers[i] if document_numbers and i < len(document_numbers) else None
                
                new_doc = ClientDocument(
                    client_id=client_id,
                    document_type_id=document_type_ids[i],
                    document_file=file_path,
                    document_number=doc_number,
                    created_by=created_by
                )
                db.add(new_doc)
        
        await db.commit()
    
    return response

async def update_client_controller(
    db: AsyncSession, 
    client_id: int, 
    client_in: ClientUpdateDTO, 
    updated_by: int,
    document_files: List[UploadFile] = None,
    document_type_ids: List[int] = None,
    document_numbers: List[str] = None
):
    # 1. Update core client info
    response = await client_service.update(db, client_id, client_in, updated_by)
    if not response.success:
        return response
    
    # 2. Add new documents if provided (Append mode)
    if document_files and document_type_ids:
        for i, file in enumerate(document_files):
            if i < len(document_type_ids):
                file_path = await save_uploaded_file(file, "documents")
                doc_number = document_numbers[i] if document_numbers and i < len(document_numbers) else None
                
                new_doc = ClientDocument(
                    client_id=client_id,
                    document_type_id=document_type_ids[i],
                    document_file=file_path,
                    document_number=doc_number,
                    created_by=updated_by
                )
                db.add(new_doc)
        
        await db.commit()
        
    return response

async def update_client_status_controller(db: AsyncSession, client_id: int, is_active: bool, updated_by: int):
    update_data = ClientUpdateDTO(is_active=is_active)
    return await client_service.update(db, client_id, update_data, updated_by)

async def list_clients_controller(db: AsyncSession, page: int = None, page_size: int = None, is_active: bool = None):
    return await client_service.get_all(db, page, page_size, is_active)

async def get_client_controller(db: AsyncSession, client_id: int):
    return await client_service.get_by_id(db, client_id)
