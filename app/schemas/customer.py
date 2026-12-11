from pydantic import BaseModel, EmailStr, ConfigDict, Field

class CustomerCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str = Field(min_length=8)

class CustomerOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)
