from shop.db.models import Favorite, FavoriteItem, Product
from shop.db.schema import FavoriteSchema, FavoriteItemSchema
from fastapi import APIRouter, Depends, HTTPException
from shop.db.database import SessionLocal
from sqlalchemy.orm import Session

favorite_router = APIRouter(prefix='/favorite', tags=['Favorite'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@favorite_router.get('/', response_model=FavoriteSchema)
async def favorite_list(user_id:int, db: Session = Depends(get_db)):
    favorite = db.query(Favorite).filter(Favorite.user_id == user_id).first()
    if not favorite:
        raise HTTPException(status_code=404, detail='не найдена')

    return favorite


@favorite_router.post("/create/", response_model=FavoriteItemSchema)
async def favorite_create(item_data: FavoriteItemSchema, user_id: int, db: Session = Depends(get_db)):
    favorite = db.query(Favorite).filter(Favorite.user_id == user_id).first()
    if not favorite:
        favorite = Favorite(user_id=user_id)
        db.add(favorite)
        db.commit()
        db.refresh(favorite)

    product = db.query(Product).filter(Product.id == item_data.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail='Продукт не найдена')

    product_item = db.query(FavoriteItem).filter(FavoriteItem.favorite_id == favorite.id,
                              FavoriteItem.product_id == item_data.product_id).first()

    if product_item:
        raise HTTPException(status_code=404, detail='уже есть')

    favorite_item = FavoriteItem(favorite_id=favorite.id, product_id=item_data.product_id)
    db.add(favorite_item)
    db.commit()
    db.refresh(favorite_item)

    return favorite_item


@favorite_router.delete('/{product_id}')
async def favorite_delete(product_id: int, user_id: int, db: Session = Depends(get_db)):
    favorite = db.query(Favorite).filter(Favorite.user_id == user_id).first()

    if favorite is None:
        raise HTTPException(status_code=404, detail='не найдена')

    favorite_item = db.query(FavoriteItem).filter(FavoriteItem.favorite_id == favorite.id,
                              FavoriteItem.product_id == product_id).first()

    if favorite_item is None:
        raise HTTPException(status_code=404, detail='Продукт отсуствует')

    db.delete(favorite_item)
    db.commit()
    return {"message": "Продукт удален"}
