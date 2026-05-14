from pydantic import BaseModel

class SiteTypeSelectDTO(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
