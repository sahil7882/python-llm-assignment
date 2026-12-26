# Fetch a list of books as JSON, save it in SQLite and print it.

import sqlite3
import requests

URL = "https://raw.githubusercontent.com/benoitvallon/100-best-books/master/books.json"


def fetch_books():
    response = requests.get(URL, timeout=20)
    response.raise_for_status()  # stop here if the API returned an error
    return response.json()


def save_books(db, books):
    db.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER,
            UNIQUE (title, author)
        )
    """)
    # IGNORE so running the script twice doesn't add the same book again
    db.executemany(
        "INSERT OR IGNORE INTO books (title, author, year) "
        "VALUES (:title, :author, :year)",
        books,
    )
    db.commit()


def show_books(db):
    total = db.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    print(f"{total} books saved. The 10 newest:\n")
    rows = db.execute(
        "SELECT title, author, year FROM books ORDER BY year DESC LIMIT 10"
    )
    for title, author, year in rows:
        print(f"{year}  {title:<35}  {author}")


if __name__ == "__main__":
    db = sqlite3.connect("books.db")
    save_books(db, fetch_books())
    show_books(db)
    db.close()
