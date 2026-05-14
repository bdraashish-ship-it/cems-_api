from pydantic import BaseModel, Field
from typing import Optional

class MaterialUnitCreateDTO(BaseModel):
    name: str = Field(..., max_length=50)
    symbol: Optional[str] = Field(None, max_length=10)
    is_active: bool = True

class MaterialUnitUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=50)
    symbol: Optional[str] = Field(None, max_length=10)
    is_active: Optional[bool] = None
