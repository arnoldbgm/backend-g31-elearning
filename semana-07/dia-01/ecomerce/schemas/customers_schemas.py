from pydantic import BaseModel, Field, EmailStr

class CustomerSchema(BaseModel):
   name:str = Field(min_length=2)
   last_name:str = Field(min_length=3)
   email:EmailStr
   document_number:str = Field(min_length=8, max_length=8)
   address:str = Field(min_length=5)