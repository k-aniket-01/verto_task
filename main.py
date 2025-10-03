from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, SessionLocal, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory Management API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/products/", response_model=schemas.ProductOut)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product)


@app.get("/products/", response_model=list[schemas.ProductOut])
def list_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.get("/products/{product_id}", response_model=schemas.ProductOut)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.put("/products/{product_id}", response_model=schemas.ProductOut)
def update_product(product_id: int, product: schemas.ProductUpdate, db:
    Session = Depends(get_db)):
    return crud.update_product(db, product_id, product)


@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    return crud.delete_product(db, product_id)


@app.post("/products/{product_id}/increase_stock", response_model=schemas.ProductOut)
def increase_stock(product_id: int, payload: schemas.StockChange, db: Session = Depends(get_db)):
    return crud.increase_stock(db, product_id, payload.amount)


@app.post("/products/{product_id}/decrease_stock", response_model=schemas.ProductOut)
def decrease_stock(product_id: int, payload: schemas.StockChange, db: Session = Depends(get_db)):
    return crud.decrease_stock(db, product_id, payload.amount)

@app.get("/products/low_stock", response_model=list[schemas.ProductOut])
def low_stock(db: Session = Depends(get_db)):
    return crud.get_low_stock(db)
