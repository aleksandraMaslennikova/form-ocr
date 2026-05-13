from fastapi import Request
from fastapi.responses import JSONResponse

from common.exceptions import CustomException


async def custom_exception_handler(_: Request, exc: CustomException) -> JSONResponse:
    return JSONResponse(status_code=exc.code, content={"error": exc.message})
