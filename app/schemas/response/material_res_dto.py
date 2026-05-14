from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MaterialResponseDTO(BaseModel):
    id: int
    name: str
    category_id: Optional[int]
    category_name: Optional[str] = None
    unit_id: Optional[int]
    unit_name: Optional[str] = None
    unit_symbol: Optional[str] = None
    quantity: Optional[float]
    unit_price: Optional[float]
    supplier: Optional[str]
    supplier_location: Optional[str]
    description: Optional[str]
    is_active: bool
    created_at: Optional[datetime]
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
