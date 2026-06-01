
from fastapi import FastAPI, Query
from models import Products
from database import SessionLocal, engine
import db_models as database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome ra ungama!"

products = [
    Products(id=1, name="Laptop", price=1000, description="A high-performance laptop suitable for gaming and work."),
    Products(id=2, name="Smartphone", price=500, description="A sleek smartphone with a powerful camera and long battery life."),
    Products(id=3, name="Headphones", price=150, description="Noise-cancelling headphones with superior sound quality."),
    Products(id=4, name="Smartwatch", price=200, description="A stylish smartwatch with fitness tracking features."),
]

@app.get("/products")
def get_products():
    db = SessionLocal()
    db.query
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int ):
    for product in products:
        if product.id == id:
            return product
    return {"message": "Product not found"}

@app.post("/product")
def create_product(product: Products):
    products.append(product)
    return product

@app.put("/product")
def update_product(id: int, updated_product: Products):
    for index, product in enumerate(products):
        if product.id == id:
            products[index] = updated_product
            return updated_product
    return {"message": "Product not found"}

@app.delete("/product")
def delete_product(id: int):
    for index, product in enumerate(products):
        if product.id == id:
            del products[index]
            return {"message": "Product deleted"}
    return {"message": "Product not found"}