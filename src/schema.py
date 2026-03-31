from datetime import datetime
from pydantic import BaseModel, ConfigDict

class ProductCreate(BaseModel):
    name: str
    price: float

class ProductSchema(ProductCreate):
    id: int
    created_at: datetime | None = None
    model_config = ConfigDict(from_attributes=True)