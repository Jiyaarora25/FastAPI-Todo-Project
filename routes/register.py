from fastapi import APIRouter, HTTPException
from models.register import Register
from database import conn, cursor

router = APIRouter()

@router.get("/register")
def get_all_users():

    cursor.execute("select * from users")

    users = cursor.fetchall()

    return [
        {
            "id": user[0],
            "firstname": user[1],
            "lastname": user[2],
            "email": user[3]
        }
        for user in users
    ]
# Registration API
@router.post("/register")
def register(user: Register):

    # Check if email already exists
    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (user.email,)
    )

    existing_user = cursor.fetchone()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    cursor.execute(
        """
        INSERT INTO users
        (firstname, lastname, email, password)
        VALUES (%s, %s, %s, %s)
        """,
        (
            user.firstname,
            user.lastname,
            user.email,
            user.password
        ) )

    conn.commit()

    return {
        "message": "User Registered Successfully"
    }

@router.get("/register/{email}")
def get_user(email: str):

    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (email,)
    )

    user = cursor.fetchone()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user[0],
        "firstname": user[1],
        "lastname": user[2],
        "email": user[3]
    }
