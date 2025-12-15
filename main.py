from fastapi import FastAPI,Depends
from model import Product
from db import SessionLocal, engine
import db_model
from sqlalchemy.orm import Session

app = FastAPI()
db_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return  "O shera uth zra phir sa whi jalwa dikha apnaaa"


   

def init_db():
 db = SessionLocal()
 count=db.query(db_model.Product).count
 if(count==0):
   for product in products:
       db.add(db_model.Product(**product.model_dump()))
       db.commit()
 
init_db()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close() 

@app.get("/products")

def get_all_products(db:Session=Depends(get_db)):
       db_products=db.query(db_model.Product).all()
       return db_products

@app.get("/product_by_id/{id}")
def get_prduct_by_id(id:int,db:Session=Depends(get_db)):
     db_product=db.query(db_model.Product).filter(db_model.Product.id==id).first()
     if db_product:
         return db_product
     return "product not found"

@app.post("/products")
def add_product(product:Product,db:Session=Depends(get_db)):
    db.add(db_model.Product(**product.model_dump()))
    db.commit()
    return db.query(db_model.Product).all()

@app.put("/products")
def update_product(id:int,product:Product,db:Session=Depends(get_db)):
    db_product=db.query(db_model.Product).filter(db_model.Product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product updated"
    else:
         return "Not Found"
@app.delete("/products")
def del_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(db_model.Product).filter(db_model.Product.id==id).first()
    if db_product:
     db.delete(db_product)    
     db.commit()    
     return 'Ura diya'
    else:
        return "Not Found"

@app.get("/asyn")
async def read_root():
     return {"message": "Hello World from FastAPI!"}
# 3. Define a synchronous route (for simple, non-I/O tasks)
@app.get("/status")
def get_status():
 return {"status": "OK"}        