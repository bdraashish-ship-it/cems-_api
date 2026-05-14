from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentTypeResponseDTO(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    is_active: bool
    created_by: Optional[int] = None
    created_at: Optional[datetime] = None
    last_updated_by: Optional[int] = None
    last_updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
