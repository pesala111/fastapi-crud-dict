from typing import Optional
from app.database import get_db, next_id
from app.schemas import ItemCreate, ItemUpdate, ItemResponse


def create_item(payload: ItemCreate) -> ItemResponse:
    db = get_db()
    item_id = next_id()
    item = {"id": item_id, **payload.model_dump()}
    db[item_id] = item
    return ItemResponse(**item)


def get_item(item_id: int) -> Optional[ItemResponse]:
    db = get_db()
    item = db.get(item_id)
    return ItemResponse(**item) if item else None


def get_all_items() -> list[ItemResponse]:
    db = get_db()
    return [ItemResponse(**item) for item in db.values()]


def update_item(item_id: int, payload: ItemUpdate) -> Optional[ItemResponse]:
    db = get_db()
    item = db.get(item_id)
    if not item:
        return None
    updated_fields = payload.model_dump(exclude_unset=True)
    item.update(updated_fields)
    db[item_id] = item
    return ItemResponse(**item)


def delete_item(item_id: int) -> bool:
    db = get_db()
    if item_id not in db:
        return False
    del db[item_id]
    return True
