from typing import Optional, List, Any, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import selectinload
from app.models.site import Site, SiteImage
from app.models.employee import Employee
from app.models.project import Project
from app.schemas.request.site_req_dto import SiteCreateDTO, SiteUpdateDTO
from app.schemas.response.site_res_dto import SiteResponseDTO
from app.services.base_service import BaseCRUDService
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO, BaseErrorResponseDTO
from app.services.logger_service import logger

class SiteService(BaseCRUDService[Site, SiteCreateDTO, SiteUpdateDTO, SiteResponseDTO]):
    def __init__(self):
        super().__init__(Site, SiteResponseDTO)

    async def get_all(self, db: AsyncSession, page: Optional[int] = None, page_size: Optional[int] = None, is_active: Optional[bool] = None) -> BaseResponseDTO:
        try:
            query = select(self.model).options(
                selectinload(Site.images),
                selectinload(Site.employees),
                selectinload(Site.projects),
                selectinload(Site.site_type),
                selectinload(Site.client),
                selectinload(Site.status_rel)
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
            
            data_list = [self.response_schema.model_validate(row) for row in rows]
            
            return BaseResponseDTO(
                success=True, status=200, message="Sites fetched successfully",
                totalcount=total_count, data=data_list
            )
        except Exception as e:
            logger.error(f"[SiteService.get_all] Error: {e}")
            return BaseResponseDTO(success=False, status=500, message=f"Error: {str(e)}", totalcount=0, data=None)

    async def get_by_id(self, db: AsyncSession, id: int) -> Any:
        try:
            query = select(self.model).where(self.model.id == id).options(
                selectinload(Site.images),
                selectinload(Site.employees),
                selectinload(Site.projects),
                selectinload(Site.site_type),
                selectinload(Site.client),
                selectinload(Site.status_rel)
            )
            result = await db.execute(query)
            obj = result.scalar_one_or_none()
            if not obj:
                return BaseErrorResponseDTO(success=False, status=404, message="Site not found")
            return BaseResponseDTO(
                success=True, status=200, message="Site fetched successfully",
                totalcount=1, data=self.response_schema.model_validate(obj)
            )
        except Exception as e:
            logger.error(f"[SiteService.get_by_id] Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message=f"Error: {str(e)}")

    async def create(self, db: AsyncSession, obj_in: SiteCreateDTO, created_by: Optional[int] = None) -> Any:
        try:
            # Extract lists
            employee_ids = obj_in.employee_ids
            project_ids = obj_in.project_ids
            images_data = obj_in.images
            
            # Prepare site data
            obj_data = obj_in.model_dump(exclude={"employee_ids", "images", "project_ids"}, exclude_unset=True)
            if created_by:
                obj_data['created_by'] = created_by
                obj_data['last_updated_by'] = created_by
            
            db_obj = Site(**obj_data)
            
            # Assign Employees
            if employee_ids:
                employees_result = await db.execute(select(Employee).where(Employee.id.in_(employee_ids)))
                db_obj.employees = employees_result.scalars().all()
            
            # Assign Projects
            if project_ids:
                projects_result = await db.execute(select(Project).where(Project.id.in_(project_ids)))
                db_obj.projects = projects_result.scalars().all()
            
            # Add Images
            if images_data:
                for img in images_data:
                    db_obj.images.append(SiteImage(**img.model_dump()))
            
            db.add(db_obj)
            await db.commit()
            await db.refresh(db_obj)
            
            return BaseSuccessResponseDTO(success=True, status=201, message="Site created successfully")
        except Exception as e:
            await db.rollback()
            logger.error(f"[SiteService.create] Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message=f"Error creating site: {str(e)}")

    async def update(self, db: AsyncSession, id: int, obj_in: SiteUpdateDTO, updated_by: Optional[int] = None) -> Any:
        try:
            result = await db.execute(select(Site).where(Site.id == id))
            db_obj = result.scalar_one_or_none()
            if not db_obj:
                return BaseErrorResponseDTO(success=False, status=404, message="Site not found")
            
            # Extract lists
            employee_ids = obj_in.employee_ids
            project_ids = obj_in.project_ids
            images_data = obj_in.images
            
            # Update site data
            update_data = obj_in.model_dump(exclude={"employee_ids", "images", "project_ids"}, exclude_unset=True)
            if updated_by:
                update_data['last_updated_by'] = updated_by
            
            for field, value in update_data.items():
                setattr(db_obj, field, value)
            
            # Update Employees (Replace existing assignments)
            if employee_ids is not None:
                employees_result = await db.execute(select(Employee).where(Employee.id.in_(employee_ids)))
                db_obj.employees = employees_result.scalars().all()

            # Update Projects
            if project_ids is not None:
                projects_result = await db.execute(select(Project).where(Project.id.in_(project_ids)))
                db_obj.projects = projects_result.scalars().all()
            
            # Update Images
            if images_data is not None:
                db_obj.images = [SiteImage(**img.model_dump()) for img in images_data]
            
            await db.commit()
            await db.refresh(db_obj)
            return BaseSuccessResponseDTO(success=True, status=200, message="Site updated successfully")
        except Exception as e:
            await db.rollback()
            logger.error(f"[SiteService.update] Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message=f"Error updating site: {str(e)}")
