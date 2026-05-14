from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class NotificationResponseDTO(BaseModel):
    id: int
    title: str
    message: Optional[str]
    is_read: bool
    user_id: Optional[int]
    created_at: datetime

    model_config = {"from_attributes": True}
