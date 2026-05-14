from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CompanyResponseDTO(BaseModel):
    id: int
    name: str
    code: Optional[str]
    email: Optional[str]
    contact_address: Optional[str]
    phone: Optional[str]
    website: Optional[str]
    logo: Optional[str]
    currency_name: Optional[str]
    currency_symbol: Optional[str]
    currency_code: Optional[str]
    
    created_at: Optional[datetime]
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
