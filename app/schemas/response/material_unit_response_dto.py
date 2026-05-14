from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MaterialUnitResponseDTO(BaseModel):
    id: int
    name: str
    symbol: Optional[str] = None
    is_active: bool
    created_at: datetime
    last_updated_at: datetime

    model_config = {"from_attributes": True}
