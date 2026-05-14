from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import joinedload
from app.models.material import Material
from app.models.material_category import MaterialCategory
from app.models.material_unit import MaterialUnit
from app.schemas.response.material_res_dto import MaterialResponseDTO
from app.schemas.response.response import BaseResponseDTO
from app.services.base_service import BaseCRUDService
from typing import Optional

class MaterialService(BaseCRUDService):
    def __init__(self):
        super().__init__(Material, MaterialResponseDTO)

    async def get_all(self, db: AsyncSession, page: Optional[int] = None, page_size: Optional[int] = None, is_active: Optional[bool] = None) -> BaseResponseDTO:
        try:
            # Query with joins
            query = select(self.model).options(
                joinedload(Material.category_rel),
                joinedload(Material.unit_rel)
            )
            
            count_query = select(func.count()).select_from(self.model)

            if is_active is not None:
                query = query.where(self.model.is_active == is_active)
                count_query = count_query.where(self.model.is_active == is_active)

            query = query.order_by(self.model.last_updated_at.desc())
            
            total_result = await db.execute(count_query)
            total_count = total_result.scalar_one()
            
            if page and page_size:
                offset = (page - 1) * page_size
                query = query.offset(offset).limit(page_size)
                
            result = await db.execute(query)
            rows = result.scalars().all()
            
            data_list = []
            for row in rows:
                dto = MaterialResponseDTO.model_validate(row)
                if row.category_rel:
                    dto.category_name = row.category_rel.name
                if row.unit_rel:
                    dto.unit_name = row.unit_rel.name
                    dto.unit_symbol = row.unit_rel.symbol
                data_list.append(dto)
            
            return BaseResponseDTO(
                success=True, status=200, message="Materials fetched successfully",
                totalcount=total_count, data=data_list
            )
        except Exception as e:
            return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

    async def get_by_id(self, db: AsyncSession, id: int) -> BaseResponseDTO:
        try:
            result = await db.execute(
                select(self.model)
                .options(joinedload(Material.category_rel), joinedload(Material.unit_rel))
                .where(self.model.id == id)
            )
            row = result.scalar_one_or_none()
            if not row:
                return BaseResponseDTO(success=False, status=404, message="Material not found", totalcount=0, data=None)
            
            dto = MaterialResponseDTO.model_validate(row)
            if row.category_rel:
                dto.category_name = row.category_rel.name
            if row.unit_rel:
                dto.unit_name = row.unit_rel.name
                dto.unit_symbol = row.unit_rel.symbol
                
            return BaseResponseDTO(
                success=True, status=200, message="Material fetched successfully",
                totalcount=1, data=dto
            )
        except Exception as e:
            return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)
