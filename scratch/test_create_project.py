import asyncio
from app.core.database import AsyncSessionLocal
from app.services.project_service import ProjectService
from app.schemas.request.project_req_dto import ProjectCreateDTO, ProjectMemberDTO
from sqlalchemy import select
from app.models.project import Project

async def test_create_project():
    async with AsyncSessionLocal() as session:
        service = ProjectService()
        
        # Mock data
        data = ProjectCreateDTO(
            name="Test Project with Members",
            code="TPM-001",
            location="Test Location",
            members=[
                ProjectMemberDTO(employee_id=1, is_leader=True, role_in_project="Lead Engineer"),
                ProjectMemberDTO(employee_id=2, is_leader=False, role_in_project="Assistant")
            ]
        )
        
        print("Creating project...")
        response = await service.create(session, data, created_by=1)
        print(f"Response: {response}")
        
        project_id = response.data["id"]
        
        # Verify
        result = await session.execute(
            select(Project).where(Project.id == project_id)
        )
        project = result.unique().scalar_one()
        print(f"Project Name: {project.name}")
        print(f"Members count: {len(project.members)}")
        for m in project.members:
            print(f"  - Employee ID: {m.employee_id}, Role: {m.role_in_project}, Leader: {m.is_leader}")

if __name__ == "__main__":
    asyncio.run(test_create_project())
