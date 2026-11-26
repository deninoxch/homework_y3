import logging

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("homework")

app = FastAPI(title="HomeWork: FastAPI")


def log_request(request: Request):
    logger.info(f"{request.method} {request.url.path}")


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


class Item(BaseModel):
    name: str
    description: str
    price: float
    is_available: bool = True


items_db: dict[int, Item] = {}


@app.post("/items/", dependencies=[Depends(log_request)])
def create_item(item: Item):
    item_id = len(items_db) + 1
    items_db[item_id] = item
    return {"item_id": item_id, **item.model_dump()}


@app.get("/items/{item_id}")
def get_item(item_id: int, details: bool = False):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    item = items_db[item_id]
    if details:
        return {"item_id": item_id, **item.model_dump()}
    return {"name": item.name}
