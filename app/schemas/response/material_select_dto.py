from pydantic import BaseModel

class MaterialSelectDTO(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
