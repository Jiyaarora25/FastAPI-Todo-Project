
import time
from starlette.middleware.base import BaseHTTPMiddleware


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        # Record request start time
        start_time = time.time()

        print(f"Request started: {request.method} {request.url}")

        # Process request
        response = await call_next(request)

        # Calculate execution time
        process_time = time.time() - start_time

        print(f"Request completed: {request.method} {request.url}")
        print(f"Status code: {response.status_code}")
        print(f"Execution time: {process_time:.4f} seconds")

        return response
