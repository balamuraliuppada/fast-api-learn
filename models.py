from pydantic import BaseModel

class Products(BaseModel):
    id: int
    name: str
    price: int
    description: str
