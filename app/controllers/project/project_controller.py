# app/controllers/project/project_controller.py
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.project_service import project_service
from app.schemas.request.project_req_dto import ProjectCreateDTO, ProjectUpdateDTO

async def create_project_controller(db: AsyncSession, project_in: ProjectCreateDTO, created_by: int):
    return await project_service.create(db, project_in, created_by)

async def list_projects_controller(db: AsyncSession, page: int = None, page_size: int = None, is_active: bool = None):
    return await project_service.get_all(db, page, page_size, is_active)

async def get_project_controller(db: AsyncSession, project_id: int):
    return await project_service.get_by_id(db, project_id)

async def update_project_controller(db: AsyncSession, project_id: int, project_in: ProjectUpdateDTO, updated_by: int):
    return await project_service.update(db, project_id, project_in, updated_by)

async def update_project_status_controller(db: AsyncSession, project_id: int, is_active: bool, updated_by: int):
    updated_project = await project_service.update_status(db, project_id, is_active, updated_by)
    return updated_project
