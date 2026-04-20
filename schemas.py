from pydantic import BaseModel, Field
class HouseInput(BaseModel):
    area: float = Field(gt=0)
    bedrooms: int = Field(gt=0)
    age: int = Field(ge=0)