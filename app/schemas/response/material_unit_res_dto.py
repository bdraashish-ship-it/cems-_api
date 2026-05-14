from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MaterialUnitResponseDTO(BaseModel):
    id: int
    name: str
    symbol: Optional[str]
    is_active: bool
    created_at: Optional[datetime]
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
