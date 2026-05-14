from pydantic import BaseModel, Field
from typing import Optional

class MaterialCategoryCreateDTO(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=255)
    is_active: bool = True

class MaterialCategoryUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=255)
    is_active: Optional[bool] = None
