from fastapi import APIRouter, HTTPException
from models.login import Login
from database import conn, cursor

from auth import (
    verify_password,
    hash_password,
    create_access_token
)

router = APIRouter()


@router.post("/login")
def login(user: Login):

    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (user.email,)
    )

    existing_user = cursor.fetchone()

    if existing_user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid Email or Password"
        )

    stored_password = existing_user["password"]

    # Verify password
    if stored_password.startswith("$argon2"):
        password_valid = verify_password(
            user.password,
            stored_password
        )
    else:
        # Support existing plaintext passwords temporarily
        password_valid = user.password == stored_password

        if password_valid:
            new_hash = hash_password(user.password)

            cursor.execute(
                "UPDATE users SET password=%s WHERE id=%s",
                (new_hash, existing_user["id"])
            )
            conn.commit()

    if not password_valid:
        raise HTTPException(
            status_code=401,
            detail="Invalid Email or Password"
        )

    # Generate JWT token
    access_token = create_access_token(
        data={"sub": existing_user["email"]}
    )

    return {
        "message": "Login Successful",
        "access_token": access_token,
        "token_type": "bearer"
    }
