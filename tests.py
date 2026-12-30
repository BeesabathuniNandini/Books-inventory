"""Unit tests for the books inventory manager."""

import json
import tempfile
import unittest
from pathlib import Path

from inventory.data import BOOKS, Book
from inventory.errors import BookNotFoundError, DuplicateBookError, InvalidPriceError
from inventory.services import (
    add_book,
    final_price,
    get_book,
    group_by_genre,
    list_books,
    price_stats,
    search_books,
    unique_genres,
)
from inventory.storage import save_books


class InventoryServiceTests(unittest.TestCase):
    """Check core inventory service behavior."""

    def setUp(self) -> None:
        self.books: list[Book] = list(BOOKS)

    def test_list_books_filters_and_paginates(self) -> None:
        page = list_books(self.books, genre="fantasy", in_stock_only=True, skip=1, limit=1)
        self.assertEqual(["The Name of the Wind"], [book["title"] for book in page])

    def test_get_book_raises_for_missing_id(self) -> None:
        with self.assertRaises(BookNotFoundError):
            get_book(self.books, 999)

    def test_search_is_case_insensitive_and_matches_keywords(self) -> None:
        result = search_books(self.books, "the diary")
        self.assertEqual(["The Diary of a Young Girl"], [book["title"] for book in result])

    def test_search_rejects_short_query(self) -> None:
        with self.assertRaises(ValueError):
            search_books(self.books, " ")

    def test_add_book_assigns_next_id_and_new_tags(self) -> None:
        added = add_book(
            self.books,
            title="Python Basics",
            author="John Smith",
            genre="Technology",
            price=19.99,
        )
        self.assertEqual(11, added["id"])
        self.assertEqual([], added["tags"])
        self.assertIsNone(added["discount"])

    def test_add_book_rejects_duplicate_and_invalid_price(self) -> None:
        with self.assertRaises(DuplicateBookError):
            add_book(
                self.books,
                title=" the hobbit ",
                author="j.r.r. tolkien",
                genre="Fantasy",
                price=10.0,
            )
        with self.assertRaises(InvalidPriceError):
            add_book(
                self.books,
                title="Valid title",
                author="A. Writer",
                genre="Fantasy",
                price=0,
            )

    def test_final_price_validates_price_and_discount(self) -> None:
        self.assertEqual(90.0, final_price(100.0, 10))
        self.assertEqual(100.0, final_price(100.0))
        with self.assertRaises(InvalidPriceError):
            final_price(100.0, 101)
        with self.assertRaises(InvalidPriceError):
            final_price(-1.0)

    def test_price_stats_handles_empty_and_populated_inventory(self) -> None:
        self.assertEqual((0.0, 0.0, 0.0), price_stats([]))
        minimum, maximum, average = price_stats(self.books)
        self.assertEqual(7.99, minimum)
        self.assertEqual(18.0, maximum)
        self.assertAlmostEqual(12.722, average, places=3)

    def test_grouping_and_unique_genres(self) -> None:
        grouped = group_by_genre(self.books)
        self.assertIn("The Hobbit", grouped["Fantasy"])
        self.assertEqual(sorted(grouped), unique_genres(self.books))

    def test_save_books_round_trips_json_data(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_path = Path(temporary_directory) / "books.json"
            save_books(self.books, output_path)
            with output_path.open(encoding="utf-8") as file:
                loaded_books = json.load(file)
        self.assertEqual(self.books, loaded_books)


if __name__ == "__main__":
    unittest.main()
