from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from .database import get_db, engine, Base
from .models import Product
from pydantic import BaseModel

app = FastAPI()

class ProductCreate(BaseModel):
    title: str
    price: int

@app.post("/products/")
async def create_product(item: ProductCreate, db: AsyncSession = Depends(get_db)):
    new_product = Product(title=item.title, price=item.price)
    db.add(new_product)
    await db.commit()
    await db.refresh(new_product)
    return new_product

@app.get("/products/")
async def get_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product))
    return result.scalars().all()

@app.put("/products/{p_id}")
async def update_product(p_id: int, item: ProductCreate, db: AsyncSession = Depends(get_db)):
    query = update(Product).where(Product.id == p_id).values(title=item.title, price=item.price)
    await db.execute(query)
    await db.commit()
    return {"message": "Yangilandi"}

@app.delete("/products/{p_id}")
async def delete_product(p_id: int, db: AsyncSession = Depends(get_db)):
    query = delete(Product).where(Product.id == p_id)
    await db.execute(query)
    await db.commit()
    return {"message": "O'chirildi"}

@app.get("/products/paged-search/")
async def paged_search(
    q: str = None,
    limit: int = 10,
    offset: int = 0,
    db: AsyncSession = Depends(get_db)
):
    query = select(Product).limit(limit).offset(offset)
    if q:
        query = query.where(Product.title.ilike(f"%{q}%"))
    result = await db.execute(query)
    return result.scalars().all()