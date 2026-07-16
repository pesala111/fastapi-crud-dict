from typing import Any

# This dictionary acts as our database
# key   → item id (int)
# value → item data (dict)
_db: dict[int, dict[str, Any]] = {}
_id_counter: int = 0


def get_db() -> dict[int, dict[str, Any]]:
    return _db


def next_id() -> int:
    global _id_counter
    _id_counter += 1
    return _id_counter


def reset_db() -> None:
    """Resets the database — used in tests."""
    global _db, _id_counter
    _db = {}
    _id_counter = 0
