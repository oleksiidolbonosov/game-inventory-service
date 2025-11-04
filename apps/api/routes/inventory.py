"""Inventory routes."""
from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from apps.core.redis_client import get_redis
import json

router = APIRouter()

class Item(BaseModel):
    id: str = Field(..., description="Unique item id")
    name: str = Field(..., description="Item display name")
    qty: int = Field(1, ge=1, description="Quantity")
    meta: Optional[Dict[str, Any]] = Field(default_factory=dict)

def player_inventory_key(player_id: str) -> str:
    return f"player:{player_id}:inventory"

@router.get("/{player_id}", response_model=List[Item], summary="Get player inventory")
async def get_inventory(player_id: str, redis=Depends(get_redis)):
    """Return player's inventory (list of items)."""
    data = await redis.get(player_inventory_key(player_id))
    items = json.loads(data) if data else []
    return items

@router.post("/{player_id}/add", response_model=List[Item], summary="Add item to inventory")
async def add_item(player_id: str, item: Item, redis=Depends(get_redis)):
    """Add or merge item into player's inventory."""
    key = player_inventory_key(player_id)
    data = await redis.get(key)
    items = json.loads(data) if data else []
    for it in items:
        if it.get("id") == item.id:
            it["qty"] = it.get("qty", 0) + item.qty
            break
    else:
        items.append(item.dict())
    await redis.set(key, json.dumps(items))
    return items

@router.delete("/{player_id}/remove", response_model=List[Item], summary="Remove item from inventory")
async def remove_item(player_id: str, item_id: str, redis=Depends(get_redis)):
    """Remove item by id (if exists)."""
    key = player_inventory_key(player_id)
    data = await redis.get(key)
    items = json.loads(data) if data else []
    new_items = [it for it in items if it.get("id") != item_id]
    await redis.set(key, json.dumps(new_items))
    return new_items
