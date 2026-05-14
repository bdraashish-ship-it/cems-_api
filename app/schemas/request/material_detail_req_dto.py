from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date

class MaterialDetailCreateDTO(BaseModel):
    material_id: int
    project_id: int
    site_id: Optional[int] = None
    order_quantity: float = Field(..., gt=0)
    received_quantity: Optional[float] = 0
    is_received: bool = False
    delivery_start_date: Optional[date] = None
    delivery_end_date: Optional[date] = None
    notes: Optional[str] = None
    is_active: bool = True

class MaterialDetailUpdateDTO(BaseModel):
    material_id: Optional[int] = None
    project_id: Optional[int] = None
    site_id: Optional[int] = None
    order_quantity: Optional[float] = None
    received_quantity: Optional[float] = None
    is_received: Optional[bool] = None
    delivery_start_date: Optional[date] = None
    delivery_end_date: Optional[date] = None
    notes: Optional[str] = None
    is_active: Optional[bool] = None

class MaterialDetailResponseDTO(BaseModel):
    id: int
    material_id: int
    material_name: Optional[str] = None
    project_id: int
    project_name: Optional[str] = None
    site_id: Optional[int]
    site_name: Optional[str] = None
    order_quantity: float
    received_quantity: float
    is_received: bool
    delivery_start_date: Optional[date]
    delivery_end_date: Optional[date]
    notes: Optional[str]
    is_active: bool
    created_at: datetime
    last_updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
