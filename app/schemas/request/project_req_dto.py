from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class ProjectMemberDTO(BaseModel):
    employee_id: int
    is_leader: bool = False
    role_in_project: Optional[str] = None

class ProjectCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    code: str = Field(..., min_length=1, max_length=50)
    location: Optional[str] = Field(None, max_length=300)
    description: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    budget: Optional[float] = None
    status_id: Optional[int] = None
    client_id: Optional[int] = None
    category_id: Optional[int] = None
    is_active: bool = True
    
    # Relationships
    site_ids: List[int] = []
    members: List[ProjectMemberDTO] = []

    model_config = {"from_attributes": True}

class ProjectUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    code: Optional[str] = Field(None, max_length=50)
    location: Optional[str] = Field(None, max_length=300)
    description: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    status_date: Optional[str] = None # Added for updates
    budget: Optional[float] = None
    status_id: Optional[int] = None
    client_id: Optional[int] = None
    category_id: Optional[int] = None
    is_active: Optional[bool] = None
    
    # Relationships
    site_ids: Optional[List[int]] = None
    members: Optional[List[ProjectMemberDTO]] = None

    model_config = {"from_attributes": True}
