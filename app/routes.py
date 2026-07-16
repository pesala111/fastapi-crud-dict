from fastapi import APIRouter, HTTPException, status
from app.schemas import ItemCreate, ItemUpdate, ItemResponse
from app import service

router = APIRouter()


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate):
    return service.create_item(payload)


@router.get("/", response_model=list[ItemResponse])
def list_items():
    return service.get_all_items()


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    item = service.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    return item


@router.patch("/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, payload: ItemUpdate):
    item = service.update_item(item_id, payload)
    if not item:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    deleted = service.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
