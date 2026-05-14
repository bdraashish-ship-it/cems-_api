from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.schemas.response.status_res_dto import StatusResponseDTO

class ProjectCategorySnapshotDTO(BaseModel):
    id: int
    name: str
    color: Optional[str]

    model_config = {"from_attributes": True}

class ProjectResponseDTO(BaseModel):
    id: int
    name: str
    code: str
    location: Optional[str]
    description: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    status_date: Optional[str]
    budget: Optional[float]
    status_id: Optional[int]
    status_rel: Optional[StatusResponseDTO] = None
    client_id: Optional[int]
    category_id: Optional[int]
    category_rel: Optional[ProjectCategorySnapshotDTO] = None
    is_active: bool
    created_at: Optional[datetime]

    model_config = {"from_attributes": True}
