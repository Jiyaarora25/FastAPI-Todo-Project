import psycopg2
from psycopg2.extras import RealDictCursor

conn = psycopg2.connect(
    host="localhost",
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

conn.commit()