from typing import Generic, TypeVar, Type, List, Optional, Any, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.exc import SQLAlchemyError
from app.core.database import Base
from pydantic import BaseModel
from app.schemas.response.response import BaseResponseDTO, BaseErrorResponseDTO, BaseSuccessResponseDTO
from app.services.logger_service import logger

ModelType = TypeVar("ModelType", bound=Base)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)
ResponseSchemaType = TypeVar("ResponseSchemaType", bound=BaseModel)

class BaseCRUDService(Generic[ModelType, CreateSchemaType, UpdateSchemaType, ResponseSchemaType]):
    def __init__(self, model: Type[ModelType], response_schema: Type[ResponseSchemaType]):
        self.model = model
        self.response_schema = response_schema
        self.model_name = model.__name__

    async def get_all(self, db: AsyncSession, page: Optional[int] = None, page_size: Optional[int] = None, is_active: Optional[bool] = None) -> BaseResponseDTO:
        try:
            query = select(self.model)
            count_query = select(func.count()).select_from(self.model)

            # ✅ Apply is_active filter if provided and model has the field
            if is_active is not None and hasattr(self.model, 'is_active'):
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
                success=True, status=200, message=f"{self.model_name}s fetched successfully",
                totalcount=total_count, data=data_list
            )
        except Exception as e:
            logger.error(f"[{self.model_name}Service.get_all] Error: {e}")
            return BaseResponseDTO(
                success=False, status=500, message=f"Error fetching {self.model_name}s",
                totalcount=0, data=None
            )

    async def get_by_id(self, db: AsyncSession, id: int) -> Any:
        try:
            result = await db.execute(select(self.model).where(self.model.id == id))
            obj = result.scalar_one_or_none()
            if not obj:
                return BaseErrorResponseDTO(success=False, status=404, message=f"{self.model_name} not found")
            return BaseResponseDTO(
                success=True, status=200, message=f"{self.model_name} fetched successfully",
                totalcount=1, data=self.response_schema.model_validate(obj)
            )
        except Exception as e:
            logger.error(f"[{self.model_name}Service.get_by_id] Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message=f"Error fetching {self.model_name}")

    async def create(self, db: AsyncSession, obj_in: CreateSchemaType, created_by: Optional[int] = None) -> Any:
        try:
            obj_data = obj_in.model_dump(exclude_unset=True)
            if created_by:
                obj_data['created_by'] = created_by
                obj_data['last_updated_by'] = created_by
            
            db_obj = self.model(**obj_data)
            db.add(db_obj)
            await db.commit()
            await db.refresh(db_obj)
            
            return BaseSuccessResponseDTO(success=True, status=201, message=f"{self.model_name} created successfully")
        except SQLAlchemyError as e:
            await db.rollback()
            logger.error(f"[{self.model_name}Service.create] Database Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message="Database error occurred")
        except Exception as e:
            await db.rollback()
            logger.error(f"[{self.model_name}Service.create] Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message="Unexpected error occurred")

    async def update(self, db: AsyncSession, id: int, obj_in: UpdateSchemaType, updated_by: Optional[int] = None) -> Any:
        try:
            result = await db.execute(select(self.model).where(self.model.id == id))
            db_obj = result.scalar_one_or_none()
            if not db_obj:
                return BaseErrorResponseDTO(success=False, status=404, message=f"{self.model_name} not found")
                
            update_data = obj_in.model_dump(exclude_unset=True)
            if updated_by:
                update_data['last_updated_by'] = updated_by
                
            for field, value in update_data.items():
                setattr(db_obj, field, value)
                
            await db.commit()
            await db.refresh(db_obj)
            return BaseSuccessResponseDTO(success=True, status=200, message=f"{self.model_name} updated successfully")
        except SQLAlchemyError as e:
            await db.rollback()
            logger.error(f"[{self.model_name}Service.update] Database Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message="Database error occurred")
        except Exception as e:
            await db.rollback()
            logger.error(f"[{self.model_name}Service.update] Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message="Unexpected error occurred")

    async def delete(self, db: AsyncSession, id: int) -> Any:
        try:
            result = await db.execute(select(self.model).where(self.model.id == id))
            db_obj = result.scalar_one_or_none()
            if not db_obj:
                return BaseErrorResponseDTO(success=False, status=404, message=f"{self.model_name} not found")
                
            await db.delete(db_obj)
            await db.commit()
            return BaseSuccessResponseDTO(success=True, status=200, message=f"{self.model_name} deleted successfully")
        except Exception as e:
            await db.rollback()
            logger.error(f"[{self.model_name}Service.delete] Error: {e}")
            return BaseErrorResponseDTO(success=False, status=500, message="Unexpected error occurred")
