from fastapi.exceptions import RequestValidationError
from fastapi import Request
from fastapi.responses import JSONResponse


async def general_exception_handler(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal Server Error",
            "detail": "Something went wrong on the server"
        }
    )
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation Error",
            "details": exc.errors()
        }
    )