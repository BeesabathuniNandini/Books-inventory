# Books-inventory

A Python-based Books Inventory Management System to manage book records, track inventory, update book details, and perform CRUD operations efficiently.

# Books Inventory Manager

A beginner-friendly command-line inventory app for an online bookstore. It uses Python 3.10+, `uv` for project management, and `tabulate` to display book tables.

## Setup

Install [uv](https://docs.astral.sh/uv/) if it is not already available, then run these commands from this folder:

```powershell
uv sync
```

## Run the application

```powershell
uv run python main.py
```

Choose a menu number to list or search books, add a book, view price statistics, group the catalog by genre, save the inventory to `books.json`, or exit.

## Run tests and type checking

```powershell
uv run python -m unittest -v
uv run mypy main.py inventory tests.py
```

## Project layout

- `main.py` contains prompts, error messages, and all printing.
- `inventory/data.py` contains the typed book model and starter catalog.
- `inventory/services.py` contains inventory operations that return values.
- `inventory/errors.py` defines inventory-specific exceptions.
- `inventory/storage.py` saves the catalog as JSON.
- `tests.py` checks service behavior and JSON serialization.