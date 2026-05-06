from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field, conint, constr


class ErrorResponse(BaseModel):
    error_code: str
    message: str
    details: Optional[Any] = None


class ProductBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=120, examples=["Keyboard"])
    price: float = Field(..., gt=0, examples=[1999.99])
    count: int = Field(..., ge=0, examples=[10])
    description: str = Field(..., min_length=1, max_length=500, examples=["Mechanical keyboard"])


class ProductCreate(ProductBase):
    pass


class ProductOut(ProductBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ValidationUser(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


class ValidationUserResponse(BaseModel):
    message: str
    user: ValidationUser


class UserIn(BaseModel):
    username: str = Field(..., min_length=1, max_length=50)
    age: int = Field(..., ge=0, le=120)


class UserOut(BaseModel):
    id: int
    username: str
    age: int
