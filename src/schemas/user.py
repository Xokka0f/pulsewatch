from pydantic import BaseModel, Field
from datetime import datetime

class UserCreate(BaseModel):
    email: str = Field(min_length=5)
    username: str = Field(min_length=5)
    password: str = Field(min_length=8)

class UserResponse(BaseModel):
    id: int 
    email: str
    username: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class RefreshRequest(BaseModel):
    refresh_token: str