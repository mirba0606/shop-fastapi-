from shop.db.models import *
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.username]
    name = 'User'
    name_plural = 'Users'


class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.product_name]


class ProductPhotosAdmin(ModelView, model=ProductPhotos):
    column_list = [ProductPhotos.id]


class RatingAdmin(ModelView, model=Rating):
    column_list = [Rating.id]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.author_id]
