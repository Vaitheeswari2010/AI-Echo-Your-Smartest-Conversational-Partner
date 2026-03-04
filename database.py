import sqlite3

def create_connection():
    conn = sqlite3.connect("database/reviews.db")
    return conn


def create_table():

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reviews(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    title TEXT,
    review TEXT,
    rating INTEGER,
    username TEXT,
    helpful_votes INTEGER,
    review_length INTEGER,
    platform TEXT,
    language TEXT,
    location TEXT,
    version TEXT,
    verified_purchase TEXT,
    month INTEGER,
    year INTEGER,
    sentiment TEXT

    )
    """)

    conn.commit()
    conn.close()
def insert_review(data):

    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO reviews(
    date,title,review,rating,username,helpful_votes,
    review_length,platform,language,location,
    version,verified_purchase,month,year,sentiment
    )

    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """,data)

    conn.commit()
    conn.close()