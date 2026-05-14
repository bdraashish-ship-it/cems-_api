from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class SiteImageResponseDTO(BaseModel):
    id: int
    image_path: str
    caption: Optional[str]
    is_primary: bool

    model_config = {"from_attributes": True}

class SiteResponseDTO(BaseModel):
    id: int
    name: str
    site_code: Optional[str]
    description: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    status_date: Optional[str]
    site_type_id: Optional[int]
    client_id: Optional[int]
    status_id: Optional[int]
    status_name: Optional[str]
    is_active: bool
    
    images: List[SiteImageResponseDTO] = []
    
    created_at: Optional[datetime]
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
