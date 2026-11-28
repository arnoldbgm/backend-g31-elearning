from pydantic import BaseModel, Field

class RolesSchemas(BaseModel):
   name:str = Field(min_length=3)