from pydantic import BaseModel, EmailStr
from typing import Optional


# ---------- Register ----------

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role_id: int


# ---------- Login ----------

class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ---------- User Response ----------

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role_id: int

    class Config:
        from_attributes = True


# ---------- Token ----------

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str


class RefreshTokenRequest(BaseModel):
    refresh_token: str
# ---------- Product ----------

class ProductCreate(BaseModel):
    name: str
    description: str | None = None
    price: float
    image: str | None = None
    category_id: int


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str | None = None
    price: float
    image: str | None = None
    category_id: int

    class Config:
        from_attributes = True
class OrderCreate(BaseModel):
    user_id: int
    total: float
    status: str


class OrderResponse(BaseModel):
    id: int
    user_id: int
    total: float
    status: str

    class Config:
        from_attributes = True
# ---------- Category ----------

class CategoryCreate(BaseModel):
    category_name: str


class CategoryResponse(BaseModel):
    id: int
    category_name: str

    class Config:
        from_attributes = True
# ---------- User CRUD ----------

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role_id: int


class UserUpdate(BaseModel):
    name: str
    email: EmailStr
    role_id: int


class UserListResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role_id: int
    is_deleted: bool

    class Config:
        from_attributes = True