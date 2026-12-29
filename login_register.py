from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
import psycopg2

app = FastAPI()

# PostgreSQL Connection
conn = psycopg2.connect(
    host="localhost",
    database="login_reg",
    user="postgres",
    password="1234"
)

cursor = conn.cursor()

# Create Table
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


