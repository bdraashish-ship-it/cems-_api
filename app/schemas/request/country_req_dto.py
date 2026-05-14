from pydantic import BaseModel, Field
from typing import Optional

class CountryCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    code: Optional[str] = Field(None, max_length=10)
    is_active: bool = True

class CountryUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    code: Optional[str] = Field(None, max_length=10)
    is_active: Optional[bool] = None
