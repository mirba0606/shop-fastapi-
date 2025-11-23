from fastapi import FastAPI
from sqladmin import Admin
from .views import *
from shop.db.models import *
from shop.db.database import engine


def setup_admin(app: FastAPI):
    admin = Admin(app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CategoryAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ProductPhotosAdmin)
    admin.add_view(RatingAdmin)
    admin.add_view(ReviewAdmin)
