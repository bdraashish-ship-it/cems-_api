from pydantic import BaseModel, Field
from typing import Optional


class ProjectCategoryCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    color: Optional[str] = None
    is_active: bool = True

    model_config = {"from_attributes": True}


class ProjectCategoryUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    color: Optional[str] = None
    is_active: Optional[bool] = None

    model_config = {"from_attributes": True}
