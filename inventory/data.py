"""Book types and starter inventory data."""

from typing import TypedDict


class Publisher(TypedDict):
    """Publisher details stored inside a book."""

    name: str
    country: str


class Book(TypedDict):
    """Fields shared by books in the inventory."""

    id: int
    title: str
    author: str
    genre: str
    price: float
    year: int
    in_stock: bool
    tags: list[str]
    publisher: Publisher
    discount: float | int | None


BOOKS: list[Book] = [
    {
        "id": 1,
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "genre": "Fantasy",
        "price": 14.99,
        "year": 1937,
        "in_stock": True,
        "tags": ["adventure", "classic"],
        "publisher": {"name": "HarperCollins", "country": "United Kingdom"},
        "discount": 10,
    },
    {
        "id": 2,
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "genre": "Romance",
        "price": 9.5,
        "year": 1813,
        "in_stock": True,
        "tags": ["classic", "society"],
        "publisher": {"name": "T. Egerton", "country": "United Kingdom"},
        "discount": None,
    },
    {
        "id": 3,
        "title": "A Brief History of Time",
        "author": "Stephen Hawking",
        "genre": "Science",
        "price": 18.0,
        "year": 1988,
        "in_stock": False,
        "tags": ["physics", "space"],
        "publisher": {"name": "Bantam Books", "country": "United States"},
        "discount": 5,
    },
    {
        "id": 4,
        "title": "The Martian",
        "author": "Andy Weir",
        "genre": "Science Fiction",
        "price": 12.75,
        "year": 2011,
        "in_stock": True,
        "tags": ["space", "survival"],
        "publisher": {"name": "Crown Publishing", "country": "United States"},
        "discount": None,
    },
    {
        "id": 5,
        "title": "The Name of the Wind",
        "author": "Patrick Rothfuss",
        "genre": "Fantasy",
        "price": 16.25,
        "year": 2007,
        "in_stock": True,
        "tags": ["magic", "adventure"],
        "publisher": {"name": "DAW Books", "country": "United States"},
        "discount": 15,
    },
    {
        "id": 6,
        "title": "Educated",
        "author": "Tara Westover",
        "genre": "Memoir",
        "price": 13.99,
        "year": 2018,
        "in_stock": False,
        "tags": ["memoir", "education"],
        "publisher": {"name": "Random House", "country": "United States"},
        "discount": None,
    },
    {
        "id": 7,
        "title": "The Little Prince",
        "author": "Antoine de Saint-Exupery",
        "genre": "Fable",
        "price": 8.25,
        "year": 1943,
        "in_stock": True,
        "tags": [],
        "publisher": {"name": "Reynal & Hitchcock", "country": "United States"},
        "discount": None,
    },
    {
        "id": 8,
        "title": "Dune",
        "author": "Frank Herbert",
        "genre": "Science Fiction",
        "price": 15.0,
        "year": 1965,
        "in_stock": True,
        "tags": ["space", "politics"],
        "publisher": {"name": "Chilton Books", "country": "United States"},
        "discount": 20,
    },
    {
        "id": 9,
        "title": "The Diary of a Young Girl",
        "author": "Anne Frank",
        "genre": "Memoir",
        "price": 10.5,
        "year": 1947,
        "in_stock": True,
        "tags": ["history", "memoir"],
        "publisher": {"name": "Contact Publishing", "country": "Netherlands"},
        "discount": None,
    },
    {
        "id": 10,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "genre": "Classic",
        "price": 7.99,
        "year": 1925,
        "in_stock": True,
        "tags": ["classic", "american"],
        "publisher": {"name": "Charles Scribner's Sons", "country": "United States"},
        "discount": 10,
    },
]
