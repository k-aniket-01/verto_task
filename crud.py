from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import HTTPException, status
import models, schemas
from database import engine, SessionLocal, Base


def get_product(db: Session, product_id: int):
    return db.get(models.Product, product_id)


def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def update_product(db: Session, product_id: int, product: schemas.ProductUpdate):
    db_product = get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    for key, value in product.dict().items():
        setattr(db_product, key, value)
    db.commit()
    db.refresh(db_product)
    return db_product


def delete_product(db: Session, product_id: int):
    db_product = get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return {"detail": "Product deleted"}


def increase_stock(db: Session, product_id: int, amount: int):
    db_product = get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.stock_quantity += amount
    db.commit()
    db.refresh(db_product)
    return db_product


def decrease_stock(db: Session, product_id: int, amount: int):
    db_product = get_product(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    if db_product.stock_quantity < amount:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Insufficient stock"
        )
    db_product.stock_quantity -= amount
    db.commit()
    db.refresh(db_product)
    return db_product


def get_low_stock(db: Session):
    return db.query(models.Product).filter(models.Product.stock_quantity < models.Product.low_stock_threshold).all()

