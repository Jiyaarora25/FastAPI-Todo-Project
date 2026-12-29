
from fastapi import APIRouter, HTTPException, Depends
from database import conn, cursor
from schemas import Todo
from auth import get_current_user

router = APIRouter()


@router.get("/todos")
def get_todos(current_user: dict = Depends(get_current_user)):

    cursor.execute("SELECT * FROM todos")

    return cursor.fetchall()

@router.get("/todos/search")
def search_todos(
    keyword: str,
    current_user: dict = Depends(get_current_user)
):
    cursor.execute(
        """
        SELECT * FROM todos
        WHERE task ILIKE %s
        """,
        (f"%{keyword}%",)
    )

    return cursor.fetchall()
@router.get("/todos/suggestions")
def suggest_todos(
    keyword: str,
    current_user: dict = Depends(get_current_user)
):
    cursor.execute(
        """
        SELECT DISTINCT task
        FROM todos
        WHERE task ILIKE %s
        ORDER BY task
        LIMIT 10
        """,
        (f"%{keyword}%",)
    )

    return cursor.fetchall()

@router.post("/todos")
def add_todo(
    todo: Todo,
    current_user: dict = Depends(get_current_user)
):

    cursor.execute(
        """
        INSERT INTO todos (task, done)
        VALUES (%s, %s)
        RETURNING id
        """,
        (todo.task, todo.done)
    )

    new_id = cursor.fetchone()["id"]

    conn.commit()

    return {
        "message": "Todo added",
        "id": new_id
    }


@router.get("/todos/{todo_id}")
def get_todo(
    todo_id: int,
    current_user: dict = Depends(get_current_user)
):

    cursor.execute(
        "SELECT * FROM todos WHERE id=%s",
        (todo_id,)
    )

    todo = cursor.fetchone()

    if todo is None:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todo


@router.put("/todos/{todo_id}")
def update_todo(
    todo_id: int,
    updated_todo: Todo,
    current_user: dict = Depends(get_current_user)
):

    cursor.execute(
        """
        UPDATE todos
        SET task=%s, done=%s
        WHERE id=%s
        """,
        (updated_todo.task, updated_todo.done, todo_id)
    )

    conn.commit()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return {
        "message": "Todo updated",
        "data": updated_todo
    }


@router.delete("/todos/{todo_id}")
def delete_todo(
    todo_id: int,
    current_user: dict = Depends(get_current_user)
):

    cursor.execute(
        "DELETE FROM todos WHERE id=%s",
        (todo_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return {
        "message": "Todo deleted"
    }

