from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from datetime import datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class CategoryBase(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class User(UserBase):
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime

    class Config:
        orm_mode = True

class ContractorBase(BaseModel):
    company_name: str
    phone_number: Optional[str] = None
    website: Optional[str] = None
    description: Optional[str] = None
    categories: List[int] = []

class ContractorCreate(ContractorBase):
    pass

class Contractor(ContractorBase):
    id: int
    user_id: int
    is_verified: bool
    created_at: datetime
    categories: List[CategoryBase] = []

    class Config:
        orm_mode = True

class ContractorWithUser(Contractor):
    user: User

class UserWithContractor(User):
    contractor: Optional[Contractor] = None
