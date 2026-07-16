from pydantic import BaseModel, Field
from typing import Optional


class ItemCreate(BaseModel):
    """Fields required when creating a new item."""

    name: str = Field(..., min_length=1, max_length=100, examples=["Alice"])
    email: str = Field(..., examples=["alice@example.com"])
    description: Optional[str] = Field(None, max_length=300)


class ItemUpdate(BaseModel):
    """All fields are optional — allows partial updates."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[str] = None
    description: Optional[str] = Field(None, max_length=300)


class ItemResponse(BaseModel):
    """What we send back to the client — always includes the id."""

    id: int
    name: str
    email: str
    description: Optional[str] = None
