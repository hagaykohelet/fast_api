import json
from importlib import reload
from typing import List, Dict
from pydantic import BaseModel

from fastapi import FastAPI, HTTPException
import uvicorn

DATA_FILE = "data.json"

app = FastAPI()


class Item(BaseModel):
    id: int
    name: str
    price: float


def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


@app.get("/items/")
def read_data():
    return load_data()


@app.put("/items/{item_id}")
def update_price(item_id: Item):
    items = load_data()
    for item in items:
        if item["id"] == item_id.id:
            item["price"] = item_id.price
            save_data(items)
            return item
    raise HTTPException(status_code=404, detail="item not found kkk")


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
