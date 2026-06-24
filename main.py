import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.issues import router as issues_router

app = FastAPI()


items =[{"id":1, "name":"Item One"},{"id":2, "name":"Item Two"},{"id":3, "name":"Item Three"}]

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/items")
def get_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id :int):
    for item in items:
        if item["id"] == item_id:
          return item
    return{"error":"item not found"}

@app.post("/items")
def create_item(item:dict):
    items.append(item)
    return item

app.include_router(issues_router)
