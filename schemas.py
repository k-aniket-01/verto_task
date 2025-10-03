from pydantic import BaseModel, Field
from typing import Optional


class ProductBase(BaseModel):
    name: str
    description: Optional[str] = ""
    stock_quantity: int = 0
    low_stock_threshold: int = 0

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    pass

class ProductOut(ProductBase):
    id: int

class Config:
    orm_mode = True
    
class StockChange(BaseModel):
    amount: int = Field(gt=0, description="Amount to increase or decrease")