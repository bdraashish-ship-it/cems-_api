from pydantic import BaseModel
from typing import Optional

class ProjectCategorySelectDTO(BaseModel):
    id: int
    name: str
    color: Optional[str] = None

    model_config = {"from_attributes": True}
