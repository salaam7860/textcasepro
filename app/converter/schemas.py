from pydantic import BaseModel, Field
from datetime import datetime

class ConvertRequest(BaseModel):
    text: str = Field(...)
    operation: str = Field(..., description="upper or lower")

class CovertResponse(BaseModel):
    result: str

class APIKeyOut(BaseModel):
    key: str

class CreditResquestCreate(BaseModel):
    credits_requested: int

class CreditResquestOut(BaseModel):
    id: int
    user_id: int
    credits_requested:int
    status: str
    create_at: datetime
    model_config = {
        'from_attributes': True
    }

class CreditBalance(BaseModel):
    credits: int

class UserProfile(BaseModel):
    id: int
    email: str
    name: str
    is_active: bool
    is_admin: bool
    is_verfyied: bool

    model_config = {
        'from_attributes': True
    }