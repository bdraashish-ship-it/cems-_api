from pydantic import BaseModel, Field
from typing import Optional

class DesignationCreateDTO(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = None
    is_active: bool = True

class DesignationUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    is_active: Optional[bool] = None
