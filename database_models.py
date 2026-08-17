#create another product class for sqlalchemy for the database table    

from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base=declarative_base()
class Product(Base):
    __tablename__ = "products"

    id: int = Column(Integer, primary_key=True, index=True)
    name: str = Column(String, nullable=False)
    description: str = Column(String, nullable=True)
    price: float = Column(Float, nullable=False)
    quantity: int = Column(Integer, nullable=False)