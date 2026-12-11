from pydantic import BaseModel, EmailStr, Field

class UserRegisterSchema(BaseModel):
   name:str
   last_name:str
   email:EmailStr
   password:str = Field(min_length=6)

class UserLoginSchema(BaseModel):
   email:EmailStr
   password:str = Field(min_length=6)