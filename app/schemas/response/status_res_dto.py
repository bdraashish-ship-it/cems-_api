from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class StatusResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str]
    module: Optional[str]
    color_code: Optional[str]
    is_active: bool
    created_by: Optional[int]
    created_at: datetime
    last_updated_by: Optional[int]
    last_updated_at: datetime

    model_config = {"from_attributes": True}
