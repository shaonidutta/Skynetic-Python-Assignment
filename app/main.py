from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from contextlib import asynccontextmanager

from app.core.config import settings
from app.db.mongodb import mongodb
from app.routes import books


@asynccontextmanager
async def lifespan(app: FastAPI):
    mongodb.connect()
    print(f"Connected to MongoDB at {settings.mongodb_uri}")
    yield
    mongodb.disconnect()
    print("Disconnected from MongoDB")


app = FastAPI(
    title=settings.app_name,
    description="A RESTful API for managing book inventory with MongoDB",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(books.router)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []
    for error in exc.errors():
        field = " -> ".join(str(loc) for loc in error["loc"])
        message = error["msg"]
        errors.append(f"{field}: {message}")

    return JSONResponse(
        status_code=400,
        content={
            "detail": "Validation error",
            "errors": errors
        }
    )


@app.get("/", tags=["root"])
async def root():
    return {
        "message": "Welcome to Book Inventory API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", tags=["health"])
async def health_check():
    return {
        "status": "healthy",
        "database": "connected" if mongodb.db is not None else "disconnected"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )
