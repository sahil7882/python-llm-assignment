# Read users from users.csv and insert them into a SQLite database.

import csv
import sqlite3

db = sqlite3.connect("users.db")
db.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")

added = 0
with open("users.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        name = row["name"].strip()
        email = row["email"].strip().lower()

        if not name or "@" not in email:
            print("Skipped, name or email missing:", row)
            continue

        try:
            db.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
            added += 1
        except sqlite3.IntegrityError:
            print("Skipped, email already saved:", email)

db.commit()
print(f"{added} users added\n")

for user in db.execute("SELECT id, name, email FROM users"):
    print(user)
db.close()
