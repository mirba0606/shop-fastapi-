from shop.db.models import Product
from shop.db.schema import ProductSchema
from shop.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, APIRouter,  Query
from typing import Optional, List
from sqlalchemy import asc, desc, paginate



product_router = APIRouter(prefix='/product', tags=["Products"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_router.get('/search/', response_model=List[ProductSchema])
async def product_search(product_name: str, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.product_name.ilike(f'%{product_name}%')).all()
    if product_db is None:
        raise HTTPException(status_code=404, detail='Product Not Found')
    return product_db


@product_router.post("/create/", response_model=ProductSchema)
async def product_create(product: ProductSchema, db: Session = Depends(get_db)):
    product_db = Product(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db


@product_router.post('/',response_model =ProductSchema)
async def product_create(product:ProductSchema,db:Session=Depends(get_db)):
    product_db = Product(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db


@product_router.get('/',response_model=Page[ProductSchema])
async def product_list(min_price: int | None = Query(None, alias='price[from]'),
                       max_price:  Optional[float] = Query(None, alias='price[to]'),
                       order_by: Optional[str] = Query(None, regex='^(asc|desc)$'),
                       db:Session = Depends(get_db)):
    query = db.query(Product)

    if min_price is not None:
      query = query.filter(Product.price >= min_price)

    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    if order_by == 'asc':
        query = query.order_by(asc(Product.price))
    elif order_by == 'desc' :
        query = query.order_by(desc(Product.price))

    products = query.all()


    if not products:
        raise  HTTPException(status_code=404, detail='Product  not found')
    return paginate(products)


@product_router.get('/{product_id}', response_model=ProductSchema)
async def product_detail(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()

    if product is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')
    return product


@product_router.put('/{product_id}', response_model=ProductSchema)
async def product_update(product_id: int, product: ProductSchema, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()

    if product_db is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')


    for product_key, product_values in product.dict().items():
        setattr(product_db, product_key, product_values)

    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db


@product_router.delete('/{product_id}')
async def product_delete(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()

    if product_db is None:
        raise HTTPException(status_code=400, detail='Мындай маалымат жок')

    db.delete(product_db)
    db.commit()
    return {"message": "This Product is deleted"}
