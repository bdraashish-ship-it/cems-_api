from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import joinedload
from fastapi import HTTPException
from app.models.material import Material
from app.models.material_detail import MaterialDetail
from app.schemas.request.material_detail_req_dto import MaterialDetailCreateDTO, MaterialDetailUpdateDTO, MaterialDetailResponseDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService
from typing import Optional

class MaterialDetailService(BaseCRUDService):
    def __init__(self):
        super().__init__(MaterialDetail, MaterialDetailResponseDTO)

    async def get_all(self, db: AsyncSession, page: Optional[int] = None, page_size: Optional[int] = None, is_active: Optional[bool] = None) -> BaseResponseDTO:
        try:
            query = select(self.model).options(
                joinedload(MaterialDetail.material),
                joinedload(MaterialDetail.project),
                joinedload(MaterialDetail.site)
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
                dto = MaterialDetailResponseDTO.model_validate(row)
                if row.material:
                    dto.material_name = row.material.name
                if row.project:
                    dto.project_name = row.project.name
                if row.site:
                    dto.site_name = row.site.name
                data_list.append(dto)
            
            return BaseResponseDTO(
                success=True, status=200, message="Material assignments fetched successfully",
                totalcount=total_count, data=data_list
            )
        except Exception as e:
            return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

    async def create(self, db: AsyncSession, data: MaterialDetailCreateDTO, created_by: int = None) -> BaseSuccessResponseDTO:
        # Check material availability
        material_result = await db.execute(select(Material).where(Material.id == data.material_id))
        material = material_result.scalar_one_or_none()
        
        if not material:
            raise HTTPException(status_code=404, detail="Material not found")
            
        if data.order_quantity > material.quantity:
            raise HTTPException(
                status_code=400, 
                detail=f"Order quantity ({data.order_quantity}) exceeds available inventory ({material.quantity})"
            )
        
        return await super().create(db, data, created_by)

    async def update(self, db: AsyncSession, id: int, data: MaterialDetailUpdateDTO, updated_by: int = None) -> BaseSuccessResponseDTO:
        if data.order_quantity is not None:
             obj_result = await db.execute(select(MaterialDetail).where(MaterialDetail.id == id))
             obj = obj_result.scalar_one_or_none()
             if not obj:
                 raise HTTPException(status_code=404, detail="Assignment not found")
                 
             material_result = await db.execute(select(Material).where(Material.id == (data.material_id or obj.material_id)))
             material = material_result.scalar_one_or_none()
             
             if data.order_quantity > material.quantity:
                 raise HTTPException(
                    status_code=400, 
                    detail=f"Requested quantity exceeds available inventory"
                )
        
        return await super().update(db, id, data, updated_by)
