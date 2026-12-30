"""Command-line interface for the books inventory manager."""

from tabulate import tabulate

from inventory.data import BOOKS, Book
from inventory.errors import (
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError,
)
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


def display_books(books: list[Book]) -> None:
    """Print books in a readable table."""
    rows = [
        [
            book["id"],
            book["title"],
            book["author"],
            book["genre"],
            f"${book['price']:.2f}",
            book["year"],
            "Yes" if book["in_stock"] else "No",
            book.get("publisher", {}).get("name", "Unknown"),
            book.get("discount"),
        ]
        for book in books
    ]
    if not rows:
        print("No books found.")
        return
    print(
        tabulate(
            rows,
            headers=[
                "ID",
                "Title",
                "Author",
                "Genre",
                "Price",
                "Year",
                "In stock",
                "Publisher",
                "Discount %",
            ],
            tablefmt="grid",
        )
    )


def show_menu() -> None:
    """Print the available inventory commands."""
    print(
        "\nBooks Inventory Manager\n"
        "1. List all books\n"
        "2. Get a book by ID\n"
        "3. Search books by title\n"
        "4. Add a new book\n"
        "5. Calculate price statistics\n"
        "6. Group books by genre\n"
        "7. Save books to JSON\n"
        "8. Exit"
    )


def handle_add_book(books: list[Book]) -> None:
    """Prompt for book details and add a book."""
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    genre = input("Genre: ").strip()
    try:
        price = float(input("Price: ").strip())
    except ValueError:
        print("Invalid price. Enter a number greater than zero.")
        return

    year_text = input("Publication year (press Enter for this year): ").strip()
    if year_text:
        try:
            year = int(year_text)
        except ValueError:
            print("Invalid year. Enter a whole number.")
            return
    else:
        year = None

    tag_text = input("Tags separated by commas (optional): ").strip()
    tags = [tag.strip() for tag in tag_text.split(",") if tag.strip()]
    book = add_book(
        books,
        title=title,
        author=author,
        genre=genre,
        price=price,
        year=year,
        tags=tags,
    )
    print(f'Added "{book["title"]}" with ID {book["id"]}.')


def run() -> None:
    """Run the interactive inventory menu."""
    books: list[Book] = list(BOOKS)
    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()
        try:
            if choice == "1":
                display_books(list_books(books, limit=len(books)))
            elif choice == "2":
                try:
                    book_id = int(input("Enter book ID: ").strip())
                except ValueError:
                    raise ValueError("Book ID must be a whole number.") from None
                display_books([get_book(books, book_id)])
            elif choice == "3":
                query = input("Enter at least 2 characters to search: ")
                display_books(search_books(books, query))
            elif choice == "4":
                handle_add_book(books)
            elif choice == "5":
                minimum, maximum, average = price_stats(books)
                print(
                    f"Lowest: ${minimum:.2f} | Highest: ${maximum:.2f} "
                    f"| Average: ${average:.2f}"
                )
                try:
                    price = float(input("Try a price (or press Enter to skip): ").strip())
                except ValueError:
                    print("That was not a valid number; statistics are still available.")
                else:
                    print(f"Final price without discount: ${final_price(price):.2f}")
            elif choice == "6":
                for genre, titles in group_by_genre(books).items():
                    print(f"{genre}: {', '.join(titles)}")
                print(f"Genres: {', '.join(unique_genres(books))}")
            elif choice == "7":
                save_books(books)
                print("Books saved to books.json.")
            elif choice == "8":
                print("Goodbye!")
                return
            else:
                print("Invalid choice. Please enter a number from 1 to 8.")
        except (ValueError, BookNotFoundError, DuplicateBookError, InvalidPriceError) as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"Could not complete the file operation: {error}")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
