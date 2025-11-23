from shop.db.models import Rating
from shop.db.schema import RatingSchema
from shop.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException, APIRouter
from typing import Optional,List



rating_router = APIRouter(prefix='/rating', tags=['Ratings'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@rating_router.post('/', response_model=RatingSchema)
async def rating_create(rating: RatingSchema, db: Session = Depends(get_db)):
    rating_db = Rating(**rating.dict())
    db.add(rating_db)
    db.commit()
    db.refresh(rating_db)
    return rating_db


@rating_router.get('/', response_model=List[RatingSchema])
async def rating_list(db: Session = Depends(get_db)):
    return db.query(Rating).all()


@rating_router.get('/{rating_id}', response_model=RatingSchema)
async def rating_detail(rating_id: int, db: Session = Depends(get_db)):
    rating = db.query(Rating).filter(Rating.id == rating_id).first()

    if rating is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')
    return rating


@rating_router.put('/{rating_id}', response_model=RatingSchema)
async def rating_update(rating_id: int, rating: RatingSchema, db: Session = Depends(get_db)):
    rating_db = db.query(Rating).filter(Rating.id == rating_id).first()

    if rating_db is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')


    for courier_key, courier_values in rating.dict().items():
        setattr(rating_db, courier_key, courier_values)


    db.add(rating_db)
    db.commit()
    db.refresh(rating_db)
    return rating_db


@rating_router.delete('/{rating_id}')
async def rating_delete(rating_id: int, db: Session = Depends(get_db)):
    rating_db = db.query(Rating).filter(Rating.id == rating_id).first()

    if rating_db is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')

    db.delete(rating_db)
    db.commit()
    return {"message": "This Rating is deleted"}
