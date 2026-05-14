from pydantic import BaseModel, Field
from typing import Optional

class MaterialCreateDTO(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    category_id: Optional[int] = None
    unit_id: Optional[int] = None
    quantity: Optional[float] = 0
    unit_price: Optional[float] = 0
    supplier: Optional[str] = Field(None, max_length=200)
    supplier_location: Optional[str] = Field(None, max_length=300)
    description: Optional[str] = None
    is_active: bool = True

    model_config = {"from_attributes": True}

class MaterialUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    category_id: Optional[int] = None
    unit_id: Optional[int] = None
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    supplier: Optional[str] = Field(None, max_length=200)
    supplier_location: Optional[str] = Field(None, max_length=300)
    description: Optional[str] = None
    is_active: Optional[bool] = None

    model_config = {"from_attributes": True}
