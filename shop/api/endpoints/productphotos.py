from shop.db.models import ProductPhotos
from shop.db.schema import ProductPhotosSchema
from shop.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, APIRouter
from typing import Optional, List


product_photos_router = APIRouter(prefix='/photos', tags=["ProductsPhotos"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_photos_router.post("/create/", response_model=ProductPhotosSchema)
async def photos_create(product: ProductPhotosSchema, db: Session = Depends(get_db)):
    product_db = ProductPhotos(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db


@product_photos_router.get('/', response_model=List[ProductPhotosSchema])
async def photos_list(db: Session = Depends(get_db)):
    return db.query(ProductPhotos).all()


@product_photos_router.get('/{product_photos_id}', response_model=ProductPhotosSchema)
async def photos_detail(product_id: int, db: Session = Depends(get_db)):
    product = db.query(ProductPhotos).filter(ProductPhotos.id == product_id).first()

    if product is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')
    return product


@product_photos_router.put('/{product_photos_id}', response_model=ProductPhotosSchema)
async def photos_update(product_id: int, product: ProductPhotosSchema, db: Session = Depends(get_db)):
    product_db = db.query(ProductPhotos).filter(ProductPhotos.id == product_id).first()

    if product_db is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')


    for product_key, product_values in product.dict().items():
        setattr(product_db, product_key, product_values)

    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db


@product_photos_router.delete('/{product_photos_id}')
async def photos_delete(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(ProductPhotos).filter(ProductPhotos.id == product_id).first()

    if product_db is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')

    db.delete(product_db)
    db.commit()
    return {"message": "This ProductPhotos is deleted"}
