from pydantic import BaseModel
from typing import Optional
from .models import StatusChoices, StarsChoices
from datetime import datetime
from typing import List


class UserProfileSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    hashed_password: str
    profile_image: Optional[str]
    phone_number: Optional[str]
    age: Optional[int]
    status: StatusChoices
    date_register: datetime


class CategorySchema(BaseModel):
    id: int
    category_name: str


class ProductSchema(BaseModel):
    id: int
    product_name: str
    description: str
    product_image: str
    price: float
    date_post: datetime
    owner_id: int
    category_id: int


class ProductPhotosSchema(BaseModel):
    id: int
    product_id: int
    image: str


class RatingSchema(BaseModel):
    id: int
    product_id: int
    user_id: int
    stars: StarsChoices


class ReviewSchema(BaseModel):
    id: int
    author_id: int
    text: str
    product_id: int
    date_review: datetime


class CartItemSchema(BaseModel):
    id: int
    product_id:int


class CartSchema(BaseModel):
    id: int
    user_id: int
    items: List[CartItemSchema] = []
    total_price: float


class CartItemCreateSchema(BaseModel):
    product_id: int


class FavoriteItemSchema(BaseModel):
    id: int
    favorite_id: int
    product_id: int


class FavoriteSchema(BaseModel):
    id: int
    user_id: int
    items: List[FavoriteItemSchema] = []


class FavoriteItemCreateSchema(BaseModel):
    product_id: int

