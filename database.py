import psycopg2
import os
from psycopg2.extras import RealDictCursor

conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    database="todo_db",
    user="postgres",
    password="1234"
)

cursor = conn.cursor(cursor_factory=RealDictCursor)

cursor.execute("""
 CREATE TABLE IF NOT EXISTS todos (
 id SERIAL PRIMARY KEY,
    task VARCHAR(255),
    done BOOLEAN DEFAULT FALSE
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    firstname VARCHAR(100),
    lastname VARCHAR(100),
    email VARCHAR(255) UNIQUE,
    password VARCHAR(255)
)
""")

conn.commit()