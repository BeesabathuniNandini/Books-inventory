"""Functions for working with books in the inventory."""

from datetime import date
from math import isfinite

from inventory.data import Book
from inventory.errors import (
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError,
)


def list_books(
    books: list[Book],
    genre: str | None = None,
    in_stock_only: bool = False,
    skip: int = 0,
    limit: int = 5,
) -> list[Book]:
    """Filter books and return one page of results."""
    if skip < 0 or limit < 0:
        raise ValueError("skip and limit must be zero or greater.")
    filtered = [
        book
        for book in books
        if (genre is None or book["genre"].casefold() == genre.casefold())
        and (not in_stock_only or book["in_stock"])
    ]
    return filtered[skip : skip + limit]


def get_book(books: list[Book], book_id: int) -> Book:
    """Find one book by its ID."""
    for book in books:
        if book["id"] == book_id:
            return book
    raise BookNotFoundError(f"No book with ID {book_id} was found.")


def search_books(books: list[Book], query: str) -> list[Book]:
    """Search book titles for every keyword in a query."""
    cleaned_query = query.strip().casefold()
    if len(cleaned_query) < 2:
        raise ValueError("Search query must contain at least 2 characters.")
    keywords = cleaned_query.split()
    return [
        book
        for book in books
        if all(keyword in book["title"].casefold() for keyword in keywords)
    ]


def add_book(
    books: list[Book],
    *,
    title: str,
    author: str,
    genre: str,
    price: float,
    year: int | None = None,
    tags: list[str] | None = None,
) -> Book:
    """Add a new book and return the created record."""
    if not title.strip() or not author.strip() or not genre.strip():
        raise ValueError("Title, author, and genre cannot be empty.")
    if not isfinite(price) or price <= 0:
        raise InvalidPriceError("Price must be a finite number greater than zero.")
    normalized_title = title.strip().casefold()
    normalized_author = author.strip().casefold()
    if any(
        book["title"].strip().casefold() == normalized_title
        and book["author"].strip().casefold() == normalized_author
        for book in books
    ):
        raise DuplicateBookError(
            f'"{title.strip()}" by {author.strip()} is already in the inventory.'
        )

    next_id = max((book["id"] for book in books), default=0) + 1
    new_book: Book = {
        "id": next_id,
        "title": title.strip(),
        "author": author.strip(),
        "genre": genre.strip(),
        "price": float(price),
        "year": date.today().year if year is None else year,
        "in_stock": True,
        "tags": [] if tags is None else list(tags),
        "publisher": {"name": "Independent", "country": "Unknown"},
        "discount": None,
    }
    books.append(new_book)
    return new_book


def final_price(price: float, discount: float | int | None = None) -> float:
    """Return a price after applying a valid percentage discount."""
    if not isfinite(price) or price <= 0:
        raise InvalidPriceError("Price must be a finite number greater than zero.")
    if discount is None:
        return price
    if not isfinite(discount) or discount < 0 or discount > 100:
        raise InvalidPriceError("Discount must be a finite percentage from 0 to 100.")
    return price * (1 - discount / 100)


def price_stats(books: list[Book]) -> tuple[float, float, float]:
    """Return the minimum, maximum, and average book prices."""
    if not books:
        return 0.0, 0.0, 0.0
    prices = [book["price"] for book in books]
    return min(prices), max(prices), sum(prices) / len(prices)


def group_by_genre(books: list[Book]) -> dict[str, list[str]]:
    """Group book titles under their genres."""
    grouped: dict[str, list[str]] = {}
    for book in books:
        grouped.setdefault(book["genre"], []).append(book["title"])
    return grouped


def unique_genres(books: list[Book]) -> list[str]:
    """Return all distinct genres in alphabetical order."""
    return sorted({book["genre"] for book in books})
