from fastapi import FastAPI
from routes import todos, health, login, register
from middleware import LoggingMiddleware
from exceptions import (
    general_exception_handler,
    validation_exception_handler
)
from fastapi.exceptions import RequestValidationError
app = FastAPI(
    title="Todo Management API",
    description="""
    ## Todo Application

    A REST API built using FastAPI and PostgreSQL.

    ### Features
    - User Registration
    - JWT Authentication
    - Create, Read, Update and Delete Todos
    - Search Existing Tasks
    - Task Suggestions
    - Request Logging Middleware
    """,
    version="1.0.0"
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

# Register middleware
app.add_middleware(LoggingMiddleware)

app.include_router(todos.router)
app.include_router(health.router)
app.include_router(login.router)
app.include_router(register.router)