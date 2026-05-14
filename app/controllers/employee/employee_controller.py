from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.models.employee import Employee
from app.schemas.request.employee_req_dto import EmployeeCreateDTO, EmployeeUpdateDTO
from app.schemas.response.employee_res_dto import EmployeeResponseDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService

employee_service = BaseCRUDService(Employee, EmployeeResponseDTO)

async def create_employee_controller(db: AsyncSession, employee_in: EmployeeCreateDTO, created_by: int):
    return await employee_service.create(db, employee_in, created_by)

async def update_employee_controller(db: AsyncSession, employee_id: int, employee_in: EmployeeUpdateDTO, updated_by: int):
    return await employee_service.update(db, employee_id, employee_in, updated_by)

async def update_employee_status_controller(db: AsyncSession, employee_id: int, is_active: bool, updated_by: int):
    # Since we use BaseCRUDService, we can just use its update method
    update_data = EmployeeUpdateDTO(is_active=is_active)
    return await employee_service.update(db, employee_id, update_data, updated_by)

async def list_employees_controller(db: AsyncSession, page: int = None, page_size: int = None, is_active: bool = None):
    return await employee_service.get_all(db, page, page_size, is_active)

async def get_employee_controller(db: AsyncSession, employee_id: int):
    return await employee_service.get_by_id(db, employee_id)
