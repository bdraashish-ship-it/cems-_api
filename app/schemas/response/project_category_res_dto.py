from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ProjectCategoryResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str]
    color: Optional[str]
    is_active: bool
    created_at: Optional[datetime]

    model_config = {"from_attributes": True}
