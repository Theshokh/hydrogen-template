from typing import Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class Item(BaseModel):
    id: int
    name: str
    description: str | None = None

_DB: Dict[int, Item] = {}

@router.get("/ping")
async def ping():
    return {"message": "pong"}

@router.get("/items", response_model=List[Item])
async def list_items():
    return list(_DB.values())

@router.post("/items", response_model=Item, status_code=201)
async def create_item(item: Item):
    if item.id in _DB:
        raise HTTPException(status_code=409, detail="Item already exists")
    _DB[item.id] = item
    return item

@router.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    item = _DB.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.delete("/items/{item_id}", status_code=204)
async def delete_item(item_id: int):
    if item_id not in _DB:
        raise HTTPException(status_code=404, detail="Item not found")
    del _DB[item_id]
    return None