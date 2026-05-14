from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date

class TaskAssignmentDTO(BaseModel):
    employee_id: int
    is_leader: bool = False

class TaskImageDTO(BaseModel):
    image_path: str
    caption: Optional[str] = None

class TaskCreateDTO(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    
    task_type_id: Optional[int] = None
    project_id: Optional[int] = None
    site_id: Optional[int] = None
    client_id: Optional[int] = None
    
    status_id: Optional[int] = 1
    priority: Optional[str] = "Medium"
    is_active: bool = True
    
    assignments: List[TaskAssignmentDTO] = []
    images: List[TaskImageDTO] = []

    model_config = {"from_attributes": True}

class TaskUpdateDTO(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status_date: Optional[date] = None # Added for updates
    
    task_type_id: Optional[int] = None
    project_id: Optional[int] = None
    site_id: Optional[int] = None
    client_id: Optional[int] = None
    
    status_id: Optional[int] = None
    priority: Optional[str] = None
    is_active: Optional[bool] = None
    
    assignments: Optional[List[TaskAssignmentDTO]] = None
    images: Optional[List[TaskImageDTO]] = None

    model_config = {"from_attributes": True}
