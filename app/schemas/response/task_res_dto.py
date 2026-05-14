from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date

class TaskAssignmentResponseDTO(BaseModel):
    id: int
    employee_id: int
    is_leader: bool

    model_config = {"from_attributes": True}

class TaskImageResponseDTO(BaseModel):
    id: int
    image_path: str
    caption: Optional[str]

    model_config = {"from_attributes": True}

class TaskResponseDTO(BaseModel):
    id: int
    title: str
    description: Optional[str]
    start_date: Optional[date]
    end_date: Optional[date]
    status_date: Optional[date]
    
    task_type_id: Optional[int]
    project_id: Optional[int]
    site_id: Optional[int]
    client_id: Optional[int]
    
    status_id: Optional[int]
    priority: str
    is_active: bool
    
    assignments: List[TaskAssignmentResponseDTO] = []
    images: List[TaskImageResponseDTO] = []
    
    created_at: Optional[datetime]
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
