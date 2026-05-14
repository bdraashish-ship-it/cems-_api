from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class GenderResponseDTO(BaseModel):
    id: int
    name: str
    is_active: bool
    created_at: datetime
    last_updated_at: datetime

    model_config = {"from_attributes": True}
