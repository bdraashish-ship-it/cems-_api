from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MaterialCategoryResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    is_active: bool
    created_at: datetime
    last_updated_at: datetime

    model_config = {"from_attributes": True}
