from fastapi import FastAPI
from pydantic import BaseModel

class Product(BaseModel):
    name:str
    price:int|float

app = FastAPI()

@app.get("/products/")
def home():
    return {"message": "Hello from my first server!"}

@app.get("products/get")
def get_message():
    return {"message": "Get path" }

@app.post("products/post")
def post_message():
    return {"message": "get post" }

@app.delete("products/delete")
def post_message():
    return {"message": "get delete" }

@app.post("products/put")
def put_message():
    return {"message": "get put" }