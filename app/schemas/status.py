from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class StatusBase(BaseModel):
    name: str
    description: Optional[str] = None
    module: Optional[str] = None
    is_active: Optional[bool] = True

class StatusCreate(StatusBase):
    pass

class StatusUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    module: Optional[str] = None
    is_active: Optional[bool] = None

class Status(StatusBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    last_updated_at: datetime
