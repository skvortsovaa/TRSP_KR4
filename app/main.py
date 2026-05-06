from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.exceptions import CustomExceptionA, CustomExceptionB
from app.routers import errors, memory_users, products, validation
from app.schemas import ErrorResponse

app = FastAPI(
    title="Контрольная работа №4 — FastAPI",
    description="Alembic, custom exceptions, validation and tests.",
    version="1.0.0",
)


@app.exception_handler(CustomExceptionA)
async def custom_exception_a_handler(request: Request, exc: CustomExceptionA):
    print(f"CustomExceptionA: {exc.message}; path={request.url.path}")
    body = ErrorResponse(error_code=exc.error_code, message=exc.message)
    return JSONResponse(status_code=exc.status_code, content=body.model_dump())


@app.exception_handler(CustomExceptionB)
async def custom_exception_b_handler(request: Request, exc: CustomExceptionB):
    print(f"CustomExceptionB: {exc.message}; path={request.url.path}")
    body = ErrorResponse(error_code=exc.error_code, message=exc.message)
    return JSONResponse(status_code=exc.status_code, content=body.model_dump())


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    print(f"Validation error: {exc.errors()}; path={request.url.path}")
    body = ErrorResponse(
        error_code="VALIDATION_ERROR",
        message="Request validation failed",
        details=exc.errors(),
    )
    return JSONResponse(status_code=422, content=body.model_dump())


@app.get("/", tags=["health"])
def root():
    return {"message": "KR4 FastAPI project is running"}


app.include_router(products.router)
app.include_router(errors.router)
app.include_router(validation.router)
app.include_router(memory_users.router)
