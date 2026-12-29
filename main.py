from fastapi import FastAPI
from routes import todos, health, login, register
from middleware import LoggingMiddleware
app = FastAPI()

# Register middleware
app.add_middleware(LoggingMiddleware)

app.include_router(todos.router)
app.include_router(health.router)
app.include_router(login.router)
app.include_router(register.router)
