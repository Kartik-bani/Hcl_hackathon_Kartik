from pydantic import BaseModel, Field
from typing import Annotated
from datetime import datetime

# User schemas
class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str

    class Config:
        orm_mode = True

class KycUpload(BaseModel):
    name: str = Field(..., description="Name on KYC document")
    age: Annotated[int, Field(gt=0, lt=120, description="Age on document")]
    phone_number: Annotated[str, Field(min_length=10, max_length=15, description="Phone number")]
    unique_id: str = Field(..., description="Unique KYC identifier")
    document_type: str = Field(..., description="Document type")

class KycResponse(BaseModel):
    id: int
    user_id: int
    name: str
    age: int
    phone_number: str
    unique_id: str
    document_type: str
    file_path: str
    uploaded_at: datetime

    class Config:
        orm_mode = True
