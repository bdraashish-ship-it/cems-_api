from sqlalchemy.ext.asyncio import AsyncSession
from app.models.material_unit import MaterialUnit
from app.schemas.request.material_unit_req_dto import MaterialUnitCreateDTO, MaterialUnitUpdateDTO
from app.schemas.response.material_unit_res_dto import MaterialUnitResponseDTO
from app.services.base_service import BaseCRUDService

material_unit_service = BaseCRUDService(MaterialUnit, MaterialUnitResponseDTO)

async def create_material_unit_controller(db: AsyncSession, unit_in: MaterialUnitCreateDTO, created_by: int):
    return await material_unit_service.create(db, unit_in, created_by)

async def update_material_unit_controller(db: AsyncSession, unit_id: int, unit_in: MaterialUnitUpdateDTO, updated_by: int):
    return await material_unit_service.update(db, unit_id, unit_in, updated_by)

async def update_material_unit_status_controller(db: AsyncSession, unit_id: int, is_active: bool, updated_by: int):
    update_data = MaterialUnitUpdateDTO(is_active=is_active)
    return await material_unit_service.update(db, unit_id, update_data, updated_by)

async def list_material_units_controller(db: AsyncSession, page: int = None, page_size: int = None, is_active: bool = None):
    return await material_unit_service.get_all(db, page, page_size, is_active)

async def get_material_unit_controller(db: AsyncSession, unit_id: int):
    return await material_unit_service.get_by_id(db, unit_id)
