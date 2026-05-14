from sqlalchemy.ext.asyncio import AsyncSession
from app.models.site_type import SiteType
from app.schemas.request.site_type_req_dto import SiteTypeCreateDTO, SiteTypeUpdateDTO
from app.schemas.response.site_type_res_dto import SiteTypeResponseDTO
from app.services.base_service import BaseCRUDService

site_type_service = BaseCRUDService(SiteType, SiteTypeResponseDTO)

async def create_site_type_controller(db: AsyncSession, type_in: SiteTypeCreateDTO, created_by: int):
    return await site_type_service.create(db, type_in, created_by)

async def update_site_type_controller(db: AsyncSession, type_id: int, type_in: SiteTypeUpdateDTO, updated_by: int):
    return await site_type_service.update(db, type_id, type_in, updated_by)

async def update_site_type_status_controller(db: AsyncSession, type_id: int, is_active: bool, updated_by: int):
    update_data = SiteTypeUpdateDTO(is_active=is_active)
    return await site_type_service.update(db, type_id, update_data, updated_by)

async def list_site_types_controller(db: AsyncSession, page: int = None, page_size: int = None, is_active: bool = None):
    return await site_type_service.get_all(db, page, page_size, is_active)

async def get_site_type_controller(db: AsyncSession, type_id: int):
    return await site_type_service.get_by_id(db, type_id)
