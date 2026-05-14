from pydantic import BaseModel, Field
from typing import Optional

class SalutationCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    is_active: bool = True

class SalutationUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=50)
    is_active: Optional[bool] = None
