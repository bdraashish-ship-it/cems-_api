from sqlalchemy.ext.asyncio import AsyncSession
from app.models.designation import Designation
from app.schemas.request.designation_req_dto import DesignationCreateDTO, DesignationUpdateDTO
from app.schemas.response.designation_res_dto import DesignationResponseDTO
from app.services.base_service import BaseCRUDService

designation_service = BaseCRUDService(Designation, DesignationResponseDTO)

async def create_designation_controller(db: AsyncSession, designation_in: DesignationCreateDTO, created_by: int):
    return await designation_service.create(db, designation_in, created_by)

async def update_designation_controller(db: AsyncSession, designation_id: int, designation_in: DesignationUpdateDTO, updated_by: int):
    return await designation_service.update(db, designation_id, designation_in, updated_by)

async def update_designation_status_controller(db: AsyncSession, designation_id: int, is_active: bool, updated_by: int):
    update_data = DesignationUpdateDTO(is_active=is_active)
    return await designation_service.update(db, designation_id, update_data, updated_by)

async def list_designations_controller(db: AsyncSession, page: int = None, page_size: int = None, is_active: bool = None):
    return await designation_service.get_all(db, page, page_size, is_active)

async def get_designation_controller(db: AsyncSession, designation_id: int):
    return await designation_service.get_by_id(db, designation_id)
