from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.core.logging import RequestIdMiddleware, setup_logging
from app.core.deps import init_dependencies
from app.api.routers.products import router as products_router


def create_app() -> FastAPI:
    setup_logging()
    app = FastAPI(title="OOP FastAPI Example", version="0.1.0")

    # Middleware
    app.add_middleware(RequestIdMiddleware)

    # Routers
    app.include_router(products_router, prefix="/api")

    # Health
    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    # Domain -> HTTP error mapping
    from app.domain.exceptions import NotFoundError, ValidationError, DomainError

    @app.exception_handler(NotFoundError)
    def not_found_handler(_, exc: NotFoundError):
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(ValidationError)
    def validation_handler(_, exc: ValidationError):
        return JSONResponse(status_code=409, content={"detail": str(exc)})

    @app.exception_handler(DomainError)
    def domain_handler(_, exc: DomainError):
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    # Initialize dependencies upfront so TestClient has them without lifespan
    init_dependencies(app)

    return app


# For `uvicorn app.main:app --factory`
app = create_app


