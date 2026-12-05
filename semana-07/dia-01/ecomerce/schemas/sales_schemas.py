from pydantic import BaseModel, Field, EmailStr

# {
#   "total": 2360.00,
#   "customer": {
#     "name": "Juan",
#     "last_name": "Perez",
#     "email": "juan.perez@example.com",
#     "document_number": "45678912",
#     "address": "Av. Los Alamos 123, Lima"
#   },
#   "sale_details": [
#     { "product_id": 1, "quantity": 2, "price": 590.00, "subtotal": 1180.00 },
#     { "product_id": 2, "quantity": 1, "price": 800.00, "subtotal": 800.00 }
#   ]
# }

class CustomerSaleSchema(BaseModel):
   name:str
   last_name:str
   email:EmailStr
   document_number:str
   address:str

class SaleDetailSchema(BaseModel):
   product_id:int
   quantity:int = Field(gt=0) # Cantidad
   price:float = Field(gt=0) # Precio unitario
   subtotal:float = Field(gt=0) # Precio unitario * cantidad

class SaleSchema(BaseModel):
   total: float = Field(gt=0) # Total => Suma de todos los subtotales
   customer: CustomerSaleSchema
   sale_details: list[SaleDetailSchema]