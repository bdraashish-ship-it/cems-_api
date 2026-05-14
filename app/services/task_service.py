from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from app.models.task import Task, TaskAssignment, TaskImage
from app.schemas.request.task_req_dto import TaskCreateDTO, TaskUpdateDTO
from app.schemas.response.task_res_dto import TaskResponseDTO
from app.schemas.response.response import BaseSuccessResponseDTO
from app.services.base_service import BaseCRUDService

class TaskService(BaseCRUDService):
    def __init__(self):
        super().__init__(Task, TaskResponseDTO)

    def _validate_leader(self, assignments):
        leaders = [a for a in assignments if a.is_leader]
        if len(leaders) > 1:
            raise HTTPException(status_code=400, detail="A task can only have one leader.")

    async def create(self, db: AsyncSession, data: TaskCreateDTO, created_by: int = None) -> BaseSuccessResponseDTO:
        self._validate_leader(data.assignments)
        
        task_data = data.model_dump(exclude={"assignments", "images"})
        task = Task(**task_data, created_by=created_by)
        
        # Handle assignments
        if data.assignments:
            for a_dto in data.assignments:
                assignment = TaskAssignment(
                    employee_id=a_dto.employee_id,
                    is_leader=a_dto.is_leader
                )
                task.assignments.append(assignment)
                
        # Handle images
        if data.images:
            for img_dto in data.images:
                task_img = TaskImage(
                    image_path=img_dto.image_path,
                    caption=img_dto.caption
                )
                task.images.append(task_img)
        
        db.add(task)
        await db.commit()
        await db.refresh(task)
        
        return BaseSuccessResponseDTO(
            success=True,
            status=201,
            message="Task created successfully",
            data={"id": task.id}
        )

    async def update(self, db: AsyncSession, id: int, data: TaskUpdateDTO, updated_by: int = None) -> BaseSuccessResponseDTO:
        task_result = await db.execute(select(Task).where(Task.id == id))
        task = task_result.scalar_one_or_none()
        
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
            
        update_data = data.model_dump(exclude_unset=True, exclude={"assignments", "images"})
        for key, value in update_data.items():
            setattr(task, key, value)
            
        if data.assignments is not None:
            self._validate_leader(data.assignments)
            task.assignments = []
            for a_dto in data.assignments:
                assignment = TaskAssignment(
                    employee_id=a_dto.employee_id,
                    is_leader=a_dto.is_leader
                )
                task.assignments.append(assignment)
                
        if data.images is not None:
            task.images = []
            for img_dto in data.images:
                task_img = TaskImage(
                    image_path=img_dto.image_path,
                    caption=img_dto.caption
                )
                task.images.append(task_img)
                
        task.last_updated_by = updated_by
        await db.commit()
        await db.refresh(task)
        
        return BaseSuccessResponseDTO(
            success=True,
            status=200,
            message="Task updated successfully",
            data={"id": task.id}
        )
