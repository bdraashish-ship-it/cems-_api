from pydantic import BaseModel, Field
from typing import Optional

class StatusCreateDTO(BaseModel):
    name: str = Field(..., max_length=50)
    description: Optional[str] = Field(None, max_length=200)
    module: Optional[str] = Field(None, max_length=50)
    color_code: Optional[str] = Field(None, max_length=20)
    is_active: Optional[bool] = True

class StatusUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=50)
    description: Optional[str] = Field(None, max_length=200)
    module: Optional[str] = Field(None, max_length=50)
    color_code: Optional[str] = Field(None, max_length=20)
    is_active: Optional[bool] = None
