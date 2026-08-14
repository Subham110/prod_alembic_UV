from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    
    model_config = {
        "from_attributes": True  # This allows Pydantic to read data from ORM models
    }    