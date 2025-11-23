from shop.db.database import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer, String, Enum, DateTime, ForeignKey, DECIMAL
from typing import Optional,List
from enum import Enum as PyEnum
from datetime import datetime
from passlib.hash import bcrypt


class StatusChoices(str,PyEnum):
    Gold ='gold'
    Silver ='silver'
    Bronze = 'bronze'
    Simple = 'simple'


class StarsChoices(str, PyEnum):
    one = '1'
    two = '2'
    three = '3'
    four = '4'
    five = '5'


class UserProfile(Base):

    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(32))
    last_name: Mapped[str] = mapped_column(String(32))
    username: Mapped[str] = mapped_column(String,unique=True)
    profile_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    hashed_password: Mapped[Optional[str]] = mapped_column(String, nullable=False)
    phone_number: Mapped[Optional[str]]= mapped_column(String,nullable=True)
    age: Mapped[Optional[int]] = mapped_column(Integer,nullable=True)
    status: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices),default=StatusChoices.Simple)
    date_register: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow())
    product_owner: Mapped[List['Product']] = relationship('Product',back_populates='owner',
                                                     cascade='all, delete-orphan')
    users: Mapped[List['Rating']] = relationship('Rating', back_populates='user_rating',
                                                 cascade='all, delete-orphan')
    author: Mapped[List['Review']] =relationship('Review', back_populates='author',
                                                 cascade='all, delete-orphan')
    tokens: Mapped[List['RefreshToken']] = relationship('RefreshToken', back_populates='user')

    cart_user: Mapped['Cart'] = relationship('Cart', back_populates='users', cascade='all, delete-orphan',
                                             uselist=False)
    favorite: Mapped['Favorite'] = relationship('Favorite', back_populates='user', cascade='all, delete-orphan',
                                                uselist=False)

    def set_passwords(self, password: str):
        self. hashed_password = bcrypt.hash(password)

    def cheak_password(self, password: str):
        return bcrypt.verify(password, self.hashed_password)


    def __str__(self):
        return f'{self.id},{self.first_name}, {self.last_name}'


class RefreshToken(Base):

    __tablename__= 'refresh_token'

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    token: Mapped[str] = mapped_column(String, unique=True, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='tokens')


class Category(Base):

    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    category_name: Mapped[str] = mapped_column(String(32),unique=True)
    product_category: Mapped[List['Product']] = relationship('Product', back_populates='category',
                                                         cascade='all,delete-orphan')

    def __str__(self):
        return self.category_name


class Product(Base):

    __tablename__ = 'product'


    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    product_name: Mapped[str] = mapped_column(String(32))
    category_id: Mapped[int]= mapped_column(ForeignKey('category.id'))
    category: Mapped['Category']= relationship(Category,back_populates='product_category' )
    price: Mapped[float] = mapped_column(DECIMAL(10,2))
    description: Mapped[str] = mapped_column(String(128))
    date_post: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow())
    product_image: Mapped[str] = mapped_column(String,nullable=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    owner: Mapped['UserProfile'] = relationship('UserProfile',back_populates='product_owner')
    product_photo: Mapped[List['ProductPhotos']] = relationship('ProductPhotos',back_populates='product',
                                                     cascade='all, delete-orphan')
    rating: Mapped[List['Rating']] = relationship('Rating',back_populates='product_rating',
                                                     cascade='all, delete-orphan')
    product: Mapped[List['Review']] = relationship('Review', back_populates='product',
                                                   cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.product_name}, {self.price}, {self.date_post}'


class ProductPhotos(Base):

    __tablename__ = 'product_photos'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped['Product'] = relationship('Product', back_populates='product_photo')
    image: Mapped[str] = mapped_column(String,nullable=True)

    def __str__(self):
        return self.product


class Rating(Base):

    __tablename__ = 'rating'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product_rating: Mapped['Product'] = relationship('Product', back_populates='rating')
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    user_rating: Mapped['UserProfile'] = relationship('UserProfile', back_populates='users')
    stars: Mapped[StarsChoices] = mapped_column(Enum(StarsChoices),default=StarsChoices.five)

    def __str__(self):
        return f'{self.product_rating}, {self.stars}'


class Review(Base):

    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    author_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    author: Mapped['UserProfile'] = relationship('UserProfile', back_populates='author')
    text: Mapped[str] = mapped_column(String(128))
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped['Product'] = relationship('Product', back_populates='product')
    date_review: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow())


    def __str__(self):
        return self.text


class Cart(Base):
    __tablename__ = 'cart'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'), unique=True)
    users: Mapped['UserProfile'] = relationship('UserProfile', back_populates='cart_user',
                                                )
    items: Mapped[List['CartItem']] = relationship('CartItem', back_populates='cart',
                                                   cascade='all, delete-orphan')


class CartItem(Base):
    __tablename__ = 'cart_item'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    cart_id: Mapped[int] = mapped_column(ForeignKey('cart.id'))
    cart: Mapped['Cart'] = relationship('Cart', back_populates='items')
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped['Product'] = relationship('Product')
    quantity: Mapped[int] = mapped_column(Integer, default=1)

class Favorite(Base):
    __tablename__ = 'favorite'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('user_profile.id'))
    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='favorite')
    items: Mapped[list['FavoriteItem']] = relationship('FavoriteItem', back_populates='favorite')


class FavoriteItem(Base):
    __tablename__ = 'favorite_items'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    favorite_id: Mapped[int] = mapped_column(Integer, ForeignKey('favorite.id'))
    product_id: Mapped[int] = mapped_column(Integer, ForeignKey('product.id'))
    favorite: Mapped['Favorite'] = relationship('Favorite', back_populates='items')
    product: Mapped['Product'] = relationship('Product')