from pydantic import BaseModel, Field

class ProductSchema(BaseModel):
   name: str = Field(min_length=5)
   description:str
   brand: str
   size: str
   price: float = Field(gt=0) # gt => Mayor que
   stock: int = Field(gt=0)
   category_id: int
