from pydantic import BaseModel

class GenderSelectDTO(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
