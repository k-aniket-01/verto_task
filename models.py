from sqlalchemy import Column, Integer, String, Text
from database import Base
class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True, nullable=False)
    description = Column(Text, default="")
    stock_quantity = Column(Integer, default=0)
    low_stock_threshold = Column(Integer, default=0)