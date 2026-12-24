"""Topic 29: SQLite database"""

import sqlite3

# ":memory:" is a temporary database. Use a file name to keep the data.
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

cursor.execute(
    "CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, price REAL)"
)

# Always pass values with ? to prevent SQL injection
cursor.executemany(
    "INSERT INTO books (title, price) VALUES (?, ?)",
    [("Python", 30.0), ("SQL", 25.0), ("Web", 40.0)],
)
cursor.execute("UPDATE books SET price = ? WHERE title = ?", (28.0, "SQL"))
cursor.execute("DELETE FROM books WHERE title = ?", ("Web",))
connection.commit()

for row in cursor.execute("SELECT * FROM books ORDER BY price"):
    print(row)

connection.close()

# PRACTICE
# 1. Add an author column.
# 2. Select only the books cheaper than 29.
