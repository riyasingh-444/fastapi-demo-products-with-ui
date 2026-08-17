from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal,engine
import database_models
from sqlalchemy.orm import Session
from fastapi import Depends #for dependency injection

app=FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"]# Adjust this to your frontend URL

)  


database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return"Hello welcome"

products=[
    Product(id=1, name="phone", description="smartphone", price=1000, quantity=5),
    Product(id=2, name="laptop", description="gaming laptop", price=2000, quantity=3),
    Product(id=3, name="tablet", description="android tablet", price=500, quantity=10),
    Product(id=4, name="headphones", description="wireless headphones", price=150, quantity=15)  
]


#for data in table in our postgresql database we will use sqlalchemy to connect to the database and fetch the data from the table and return it as a list of products
def get_db():
    db=SessionLocal()
    try:
        #closing the connection after the query is executed used try and finnally as if somethinbg goes wrong in the query then the connection will be closed in the finnally block
        yield db
    finally:
        db.close()

def init_db():
    db=SessionLocal()
    try:
        count=db.query(database_models.Product).count()
        if count==0:
            for product in products:
        # model.dump will be used to convert the pydantic model to a dictionary and then we will use the ** operator to unpack the dictionary and pass it as keyword arguments to the Product class in database_models.py
        #model_dump will give u dictionary and ** will give you key value pairs
                db.add(database_models.Product(**product.model_dump()))
            db.commit()
    finally:
        db.close()
init_db()        


@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    #query
    db_products=db.query(database_models.Product).all()
    return db_products

#search by product id
@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "product not found"


#add a new product
@app.post("/products")
def add_product(product: Product, db:Session=Depends(get_db)):
    new_product = database_models.Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    return new_product


#update a product
@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return db_product

    else:
        return "product not found" 


#delete a product
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else:
        return "product not found" 