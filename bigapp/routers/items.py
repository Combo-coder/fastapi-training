from fastapi import APIRouter, Depends, HTTPException
from ..dependency import get_token_header

router = APIRouter(
    tags=["items"], 
    prefix="/items", 
    dependencies=[Depends(get_token_header)])


fake_items_db = {"plumbus": {"name": "Plumbus"}, "gun": {"name": "Portal Gun"}}

@router.get("/")
async def get_items():
    return fake_items_db


@router.get("/{item_id}")
async def get_item(item_id: str):
    if item_id not in fake_items_db:
        raise HTTPException(status_code=404, detail="item not found")
    
    return fake_items_db[item_id]
    

