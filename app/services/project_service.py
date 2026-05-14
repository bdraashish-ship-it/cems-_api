from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
from app.models.project import Project
from app.models.project_member import ProjectMember
from app.models.site import Site
from app.schemas.request.project_req_dto import ProjectCreateDTO, ProjectUpdateDTO
from app.schemas.response.project_res_dto import ProjectResponseDTO
from app.schemas.response.response import BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService

class ProjectService(BaseCRUDService):
    def __init__(self):
        super().__init__(Project, ProjectResponseDTO)

    async def create(self, db: AsyncSession, data: ProjectCreateDTO, created_by: int = None) -> BaseSuccessResponseDTO:
        # 1. Create the project instance without M2M fields
        project_data = data.model_dump(exclude={"site_ids", "members"})
        project = Project(**project_data, created_by=created_by)
        
        # 2. Handle Sites M2M
        if data.site_ids:
            sites_result = await db.execute(select(Site).where(Site.id.in_(data.site_ids)))
            project.sites = list(sites_result.scalars().all())
            
        # 3. Handle Members (ProjectMember)
        if data.members:
            for m_dto in data.members:
                member = ProjectMember(
                    employee_id=m_dto.employee_id,
                    is_leader=m_dto.is_leader,
                    role_in_project=m_dto.role_in_project
                )
                project.members.append(member)
                
        db.add(project)
        await db.commit()
        await db.refresh(project)
        
        return BaseSuccessResponseDTO(
            success=True,
            status=201,
            message="Project created successfully",
            data={"id": project.id}
        )

    async def update(self, db: AsyncSession, id: int, data: ProjectUpdateDTO, updated_by: int = None) -> BaseSuccessResponseDTO:
        project_result = await db.execute(select(Project).where(Project.id == id))
        project = project_result.scalar_one_or_none()
        
        if not project:
             from fastapi import HTTPException
             raise HTTPException(status_code=404, detail="Project not found")
             
        # Update basic fields
        update_data = data.model_dump(exclude_unset=True, exclude={"site_ids", "members"})
        for key, value in update_data.items():
            setattr(project, key, value)
            
        # Update Sites M2M
        if data.site_ids is not None:
            sites_result = await db.execute(select(Site).where(Site.id.in_(data.site_ids)))
            project.sites = list(sites_result.scalars().all())
            
        # Update Members
        if data.members is not None:
            # Clear existing members
            project.members = []
            for m_dto in data.members:
                member = ProjectMember(
                    employee_id=m_dto.employee_id,
                    is_leader=m_dto.is_leader,
                    role_in_project=m_dto.role_in_project
                )
                project.members.append(member)
                
        project.last_updated_by = updated_by
        await db.commit()
        await db.refresh(project)
        
        return BaseSuccessResponseDTO(
            success=True,
            status=200,
            message="Project updated successfully",
            data={"id": project.id}
        )


# Singleton instance
project_service = ProjectService()
