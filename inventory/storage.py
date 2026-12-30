"""JSON file storage for the book inventory."""

import json
from pathlib import Path

from inventory.data import Book


def save_books(books: list[Book], path: str | Path = "books.json") -> None:
    """Save all books as readable JSON."""
    output_path = Path(path)
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(books, file, indent=2, ensure_ascii=False)
        file.write("\n")
