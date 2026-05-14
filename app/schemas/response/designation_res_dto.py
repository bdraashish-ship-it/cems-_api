from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DesignationResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str]
    is_active: bool
    created_at: Optional[datetime]
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
