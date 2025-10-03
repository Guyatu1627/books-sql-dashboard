import sqlite3
import pandas as pd

# 1. Connect to SQLite database (or create if not exists)
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

# 2. Create a Books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    rating REAL
)
""")

# 3. Insert sample data (only if empty)
cursor.execute("SELECT COUNT(*) FROM books")
if cursor.fetchone()[0] == 0:
    sample_books = [
        ("The Great Gatsby", "F. Scott Fitzgerald", 4.2),
        ("To Kill a Mockingbird", "Harper Lee", 4.5),
        ("1984", "George Orwell", 4.4),
        ("Animal Farm", "George Orwell", 4.1),
        ("Pride and Prejudice", "Jane Austen", 4.3),
        ("Emma", "Jane Austen", 4.0),
        ("Moby Dick", "Herman Melville", 3.8),
    ]
    cursor.executemany("INSERT INTO books (title, author, rating) VALUES (?, ?, ?)", sample_books)
    conn.commit()

# 4. Query: Most popular author (by number of books in dataset)
query_popular_author = """
SELECT author, COUNT(*) as book_count
FROM books
GROUP BY author
ORDER BY book_count DESC
LIMIT 1
"""

df_popular_author = pd.read_sql_query(query_popular_author, conn)
print("📚 Most Popular Author:")
print(df_popular_author, "\n")

# 5. Query: Average rating across all books
query_avg_rating = """
SELECT AVG(rating) as avg_rating
FROM books
"""

df_avg_rating = pd.read_sql_query(query_avg_rating, conn)
print("⭐ Average Book Rating:")
print(df_avg_rating, "\n")

# 6. Query: Top 3 books by rating
query_top_books = """
SELECT title, author, rating
FROM books
ORDER BY rating DESC
LIMIT 3
"""

df_top_books = pd.read_sql_query(query_top_books, conn)
print("🏆 Top 3 Books by Rating:")
print(df_top_books, "\n")

# 7. Close connection
conn.close()
