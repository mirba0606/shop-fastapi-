import fastapi, redis, uvicorn
from shop.db.database import SessionLocal
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi_limiter import FastAPILimiter
import redis.asyncio as redis
from sqladmin import ModelView
from shop.api.endpoints import (auth, category, product, productphotos,rating, review, cart,favorite)
from shop.admin.setup import setup_admin
from starlette.middleware.sessions import SessionMiddleware
from shop.config import SECRET_KEY


async def init_redis():
    return redis.Redis.from_url('redis://localhost', encoding='utf-8', decode_responses=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    redis = await init_redis()
    await FastAPILimiter.init(redis)
    yield
    await redis.close()


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


shop_app = fastapi.FastAPI(lifespan=lifespan)
shop_app.add_middleware(SessionMiddleware, secret_key='SECRET_KEY')
setup_admin(shop_app)


shop_app.include_router(auth.auth_router)
shop_app.include_router(category.category_router)
shop_app.include_router(product.product_router)
shop_app.include_router(productphotos.product_photos_router)
shop_app.include_router(rating.rating_router)
shop_app.include_router(review.review_router)
shop_app.include_router(cart.cart_router)
shop_app.include_router(favorite.favorite_router)


if __name__ == "__main__":
    uvicorn.run(shop_app, host="127.0.0.1", port=9000)


# if __name__ == "__main__":
#     uvicorn.run(shop_app, host="127.0.0.1", port=8000)