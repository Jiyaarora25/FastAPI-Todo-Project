 
# Todo Management API

**Version:** 1.0.0  
**Technology:** FastAPI, Python, PostgreSQL, JWT, Docker

## 1. Project Overview

The Todo Management API is a RESTful backend application developed using FastAPI and PostgreSQL.

It allows users to register and log in, and authenticated users can create, view, update, delete, search, and get suggestions for Todo tasks.

The application uses JWT (JSON Web Token) for authentication and custom middleware for request logging.

### Features

- User registration
- User login
- JWT-based authentication
- Create, read, update, and delete Todo tasks
- Search existing tasks
- Task suggestions
- Request logging middleware
- PostgreSQL database integration
- Docker-based application and database setup

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | Building REST APIs |
| PostgreSQL | Storing users and Todo tasks |
| Psycopg2 | Connecting Python with PostgreSQL |
| Pydantic | Request data validation |
| JWT | User authentication |
| python-jose | Creating and verifying JWT tokens |
| pwdlib | Password hashing and verification |
| Docker | Containerizing the application |
| Docker Compose | Running the application and database together |
| Postman | Testing API endpoints |

## 3. Base URL

When running locally:

`http://localhost:8000`

## 4. Authentication

The application uses JWT-based authentication.

Users first log in using their registered email and password. After successful login, the server generates an access token.

This token must be sent with protected Todo API requests.

**Authorization header:**

`Authorization: Bearer <access_token>`

**Token expiry:** 30 minutes.

The registration and login endpoints do not require an existing JWT token. Todo endpoints require authentication.

## 5. API Endpoints Overview

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| GET | `/` | Check API availability | No |
| GET | `/register` | Get all registered users | No |
| POST | `/register` | Register a new user | No |
| GET | `/register/{email}` | Get user by email | No |
| POST | `/login` | Login and generate JWT | No |
| GET | `/todos` | Get all Todo tasks | Yes |
| POST | `/todos` | Create a Todo task | Yes |
| GET | `/todos/{todo_id}` | Get Todo by ID | Yes |
| PUT | `/todos/{todo_id}` | Update a Todo task | Yes |
| DELETE | `/todos/{todo_id}` | Delete a Todo task | Yes |
| GET | `/todos/search` | Search Todo tasks | Yes |
| GET | `/todos/suggestions` | Get task suggestions | Yes |

## 6. User Registration APIs

### 6.1 Get All Registered Users

**Endpoint:** `GET /register`

**Description:** Retrieves all registered users.

**Authentication:** Not required.

**Success Response:**

```json
[
  {
    "id": 1,
    "firstname": "Jiya",
    "lastname": "Arora",
    "email": "jiya@example.com"
  }
]
```

The API returns user IDs, first names, last names, and email addresses. Passwords are not included in this response.

### 6.2 Register a New User

**Endpoint:** `POST /register`

**Description:** Registers a new user.

**Authentication:** Not required.

**Request Body:**

```json
{
  "firstname": "Jiya",
  "lastname": "Arora",
  "email": "jiya@example.com",
  "password": "mypassword123"
}
```

**Success Response:**

```json
{
  "message": "User Registered Successfully"
}
```

**Error Response — Duplicate Email:**

HTTP Status: `400 Bad Request`

```json
{
  "detail": "Email already registered"
}
```

### 6.3 Get User by Email

**Endpoint:** `GET /register/{email}`

**Description:** Retrieves a registered user using their email address.

**Authentication:** Not required.

**Example:**

`GET /register/jiya@example.com`

**Success Response:**

```json
{
  "id": 1,
  "firstname": "Jiya",
  "lastname": "Arora",
  "email": "jiya@example.com"
}
```

**Error Response:**

HTTP Status: `404 Not Found`

```json
{
  "detail": "User not found"
}
```

## 7. User Login API

### Login User

**Endpoint:** `POST /login`

**Description:** Authenticates a user using their email and password. If the credentials are valid, the API generates a JWT access token.

**Authentication:** Not required.

**Request Body:**

```json
{
  "email": "jiya@example.com",
  "password": "mypassword123"
}
```

**Success Response:**

```json
{
  "message": "Login Successful",
  "access_token": "your_generated_jwt_token",
  "token_type": "bearer"
}
```

**Error Response:**

HTTP Status: `401 Unauthorized`

```json
{
  "detail": "Invalid Email or Password"
}
```

The same error message is returned when the email does not exist or the password is incorrect.

## 8. JWT Authentication

JWT stands for JSON Web Token. It is used to verify the identity of a user when accessing protected endpoints.

### JWT Configuration

| Setting | Value |
|---|---|
| Algorithm | HS256 |
| Token Expiry | 30 minutes |
| Token Subject (`sub`) | User email |
| Token Type | Bearer |

### Authentication Process

1. User sends email and password to `/login`.
2. Server retrieves the user from PostgreSQL.
3. Server verifies the submitted password.
4. If credentials are valid, the server creates a JWT token.
5. The token contains the user's email in the `sub` claim and an expiry time in the `exp` claim.
6. User sends the token in the Authorization header.
7. `get_current_user()` verifies the token's signature and expiry.
8. The server retrieves the corresponding user from the database.
9. If the token is valid and the user exists, the request can access the protected endpoint.

### Protected Endpoints

- `GET /todos`
- `POST /todos`
- `GET /todos/{todo_id}`
- `PUT /todos/{todo_id}`
- `DELETE /todos/{todo_id}`
- `GET /todos/search`
- `GET /todos/suggestions`

**Invalid or expired token response:**

HTTP Status: `401 Unauthorized`

```json
{
  "detail": "Invalid or expired token"
}
```

## 9. Todo Request Model

The Todo model is defined using Pydantic.

**Model:**

```python
class Todo(BaseModel):
    task: str
    done: bool = False
```

| Field | Data Type | Description |
|---|---|---|
| task | String | Task description; required |
| done | Boolean | Task completion status; defaults to false |

Example:

```json
{
  "task": "Learn FastAPI",
  "done": false
}
```

## 10. Todo Management APIs

All Todo APIs require a valid JWT access token.

### 10.1 Get All Todos

**Endpoint:** `GET /todos`

**Description:** Retrieves all Todo tasks stored in the database.

**Authentication:** Required.

**Success Response:**

The API returns the database records for the Todo tasks.

Example response:

```json
[
  {
    "id": 1,
    "task": "Learn FastAPI",
    "done": false
  },
  {
    "id": 2,
    "task": "Learn Docker",
    "done": true
  }
]
```

### 10.2 Create a New Todo

**Endpoint:** `POST /todos`

**Description:** Creates a new Todo task.

**Authentication:** Required.

**Request Body:**

```json
{
  "task": "Learn PostgreSQL",
  "done": false
}
```

**Success Response:**

```json
{
  "message": "Todo added",
  "id": 3
}
```

The API returns the generated database ID of the newly created task.

### 10.3 Get Todo by ID

**Endpoint:** `GET /todos/{todo_id}`

**Description:** Retrieves a Todo task using its ID.

**Authentication:** Required.

**Example:**

`GET /todos/1`

**Success Response:**

```json
{
  "id": 1,
  "task": "Learn FastAPI",
  "done": false
}
```

**Error Response:**

HTTP Status: `404 Not Found`

```json
{
  "detail": "Todo not found"
}
```

### 10.4 Update Todo

**Endpoint:** `PUT /todos/{todo_id}`

**Description:** Updates the task description and completion status of an existing Todo.

**Authentication:** Required.

**Example:**

`PUT /todos/1`

**Request Body:**

```json
{
  "task": "Learn FastAPI in detail",
  "done": true
}
```

**Success Response:**

```json
{
  "message": "Todo updated",
  "data": {
    "task": "Learn FastAPI in detail",
    "done": true
  }
}
```

**Error Response:**

HTTP Status: `404 Not Found`

```json
{
  "detail": "Todo not found"
}
```

### 10.5 Delete Todo

**Endpoint:** `DELETE /todos/{todo_id}`

**Description:** Deletes a Todo task using its ID.

**Authentication:** Required.

**Example:**

`DELETE /todos/1`

**Success Response:**

```json
{
  "message": "Todo deleted"
}
```

**Error Response:**

HTTP Status: `404 Not Found`

```json
{
  "detail": "Todo not found"
}
```

### 10.6 Search Existing Tasks

**Endpoint:** `GET /todos/search`

**Description:** Searches for existing Todo tasks using a keyword.

**Authentication:** Required.

**Query Parameter:**

| Parameter | Type | Description |
|---|---|---|
| keyword | String | Text to search for in task descriptions |

**Example:**

`GET /todos/search?keyword=learn`

**Success Response:**

```json
[
  {
    "id": 1,
    "task": "Learn FastAPI",
    "done": false
  },
  {
    "id": 2,
    "task": "Learn Docker",
    "done": true
  }
]
```

The API uses PostgreSQL `ILIKE` for case-insensitive partial matching.

For example, searching for `learn` can return tasks containing `Learn`, `learn`, or `LEARN`.

### 10.7 Get Task Suggestions

**Endpoint:** `GET /todos/suggestions`

**Description:** Provides suggestions based on existing Todo task descriptions.

**Authentication:** Required.

**Query Parameter:**

| Parameter | Type | Description |
|---|---|---|
| keyword | String | Keyword used to find matching task descriptions |

**Example:**

`GET /todos/suggestions?keyword=learn`

**Success Response:**

```json
[
  {
    "task": "Learn Docker"
  },
  {
    "task": "Learn FastAPI"
  }
]
```

**Implementation Details:**

- Uses PostgreSQL `ILIKE` for case-insensitive matching.
- Uses `DISTINCT` to avoid duplicate task descriptions.
- Uses `ORDER BY task` to sort suggestions alphabetically.
- Uses `LIMIT 10` to return a maximum of 10 suggestions.

## 11. Health Check API

**Endpoint:** `GET /`

**Description:** Checks whether the API application is running.

**Authentication:** Not required.

**Success Response:**

```json
{
  "message": "Todo API Running"
}
```

This endpoint confirms that the application is responding. It does not independently verify the PostgreSQL database connection.

## 12. Logging Middleware

The project implements custom request logging middleware using Starlette's `BaseHTTPMiddleware`.

**File:** `middleware.py`

**Purpose:**

- Logs incoming HTTP requests.
- Records the HTTP method and request URL.
- Records when a request starts and completes.
- Logs the response status code.
- Calculates request execution time.

**Example Log Output:**

```text
Request started: GET http://localhost:8000/todos
Request completed: GET http://localhost:8000/todos
Status code: 200
Execution time: 0.0123 seconds
```

The middleware uses `call_next(request)` to pass the request to the next application component and receives the response.

## 13. Password Security

The project uses `pwdlib` for password hashing and verification.

The authentication module uses:

```python
password_hash = PasswordHash.recommended()
```

### Password Handling in the Current Implementation

- Login checks whether the stored password is an Argon2 hash.
- If it is an Argon2 hash, the submitted password is verified using `verify_password()`.
- If it is a legacy plaintext password, the submitted password is compared with it.
- When a legacy plaintext password is successfully verified, the application hashes it and updates the database.
- Newly registered passwords are currently inserted as plaintext by the registration endpoint. They are migrated to a hash after a successful login.

**Important:** Password hashing is therefore not yet applied directly during registration. Registration should be updated to call `hash_password()` before inserting a new password.

## 14. Main Application Configuration

The main application is created using FastAPI.

**File:** `main.py`

The application configuration includes:

- Application title: Todo Management API
- Application version: 1.0.0
- API description
- Logging middleware registration
- Todo router registration
- Health router registration
- Login router registration
- Registration router registration

The routers are included in the main application using `app.include_router()`.

## 15. Docker Integration

Docker is used to run the FastAPI application and PostgreSQL database in separate containers.

### 15.1 Dockerfile

The Dockerfile defines how the FastAPI application image is built.

**Main steps:**

1. Uses the Python 3.12 slim base image.
2. Sets `/app` as the working directory.
3. Copies `requirements.txt`.
4. Installs Python dependencies.
5. Copies the project files.
6. Exposes port 8000.
7. Starts the FastAPI application using Uvicorn.

### 15.2 Docker Compose

Docker Compose manages the application and database services together.

**Services:**

| Service | Image | Purpose |
|---|---|---|
| db | postgres:16 | PostgreSQL database |
| app | Built from Dockerfile | FastAPI backend |

### 15.3 Database Configuration

The PostgreSQL service uses:

| Setting | Value |
|---|---|
| Database | todo_db |
| Username | postgres |
| Container name | postgres-db |
| Internal service name | db |
| Port | 5432 |

### 15.4 Application Configuration

The FastAPI container uses:

- `DB_HOST=db` to connect to the PostgreSQL Compose service.
- Port `8000` to expose the API.

### 15.5 Persistent Storage

A Docker named volume called `postgres_data` stores PostgreSQL data.

This allows database data to persist even when containers are stopped or recreated.

### 15.6 Database Health Check

The PostgreSQL service uses `pg_isready` to check whether the database is ready to accept connections.

The FastAPI service uses:

```yaml
depends_on:
  db:
    condition: service_healthy
```

This makes Docker Compose wait for the database health check to succeed before starting the application service.

### 15.7 Docker Commands

Build and start containers:

```bash
docker compose up --build
```

Run containers in the background:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker ps
```

View application logs:

```bash
docker logs fastapi-app
```

Stop containers:

```bash
docker compose down
```

Stop containers and remove the database volume:

```bash
docker compose down -v
```

**Warning:** The last command deletes the Compose-managed database volume and its stored data.

## 16. Error Handling

The application uses FastAPI's `HTTPException` to handle errors.

| Status Code | Meaning | Example |
|---|---|---|
| 200 | Successful request | Login or Todo operation |
| 400 | Bad request | Duplicate registration email |
| 401 | Unauthorized | Invalid login or JWT |
| 404 | Resource not found | Todo or user not found |
| 422 | Validation error | Invalid request body or email |

FastAPI also performs automatic request validation using Pydantic models.

## 17. API Testing

The APIs can be tested using Postman.

### Testing Steps

1. Start the application.
2. Register a user using `POST /register`.
3. Log in using `POST /login`.
4. Copy the generated access token.
5. Open a protected Todo endpoint in Postman.
6. Select the Authorization tab.
7. Choose Bearer Token.
8. Paste the access token.
9. Send the request.

### API Documentation Interfaces

FastAPI automatically provides interactive API documentation.

| Documentation | URL |
|---|---|
| Swagger UI | `http://localhost:8000/docs` |
| ReDoc | `http://localhost:8000/redoc` |
| OpenAPI JSON | `http://localhost:8000/openapi.json` |

## 18. Security Considerations and Current Limitations

The following points describe the current implementation and improvements needed before production deployment.

1. **Password hashing:** The registration endpoint currently stores passwords as plaintext. New passwords should be hashed before insertion.
2. **JWT secret key:** The current `SECRET_KEY` is a placeholder in `auth.py`. It should be replaced with a strong secret stored in an environment variable.
3. **Database credentials:** The current Docker Compose file contains a hardcoded database password. Credentials should be moved to environment variables or a secure secrets mechanism.
4. **User information endpoints:** `GET /register` and `GET /register/{email}` are currently public. They expose user names and email addresses and should be protected or restricted.
5. **Todo ownership:** Todo endpoints require a valid JWT, but the current Todo queries do not filter tasks by the authenticated user's ID. Therefore, authenticated users currently access the shared Todo collection rather than separate personal Todo lists.
6. **HTTPS:** HTTPS should be configured when deploying the application publicly to protect credentials and tokens during transmission.
7. **Token expiry:** Access tokens currently expire after 30 minutes. The expiry period is configurable in `auth.py`.

## 19. Project Summary

The Todo Management API is a backend application developed using FastAPI and PostgreSQL.

It implements user registration, login, JWT authentication, Todo CRUD operations, task searching, task suggestions, and request logging middleware.

Docker and Docker Compose are used to containerize the backend and database services.

The project demonstrates REST API development, database integration, authentication, request validation, middleware implementation, and containerization.
