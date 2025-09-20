# OOP FastAPI Example

A small FastAPI service demonstrating OOP best practices in Python using domain models, repository + service layers, dependency injection, logging middleware with request IDs, and tests.

## Quickstart

```bash
python -m venv venv
source venv/Scripts/activate  # on Windows Git Bash
# or: source venv/bin/activate # on macOS/Linux

pip install -r requirements.txt
pytest -q --disable-warnings --maxfail=1

# Run the server (easy way)
python run_server.py

# Alternative: Run with uvicorn CLI
PYTHONPATH=src uvicorn app.main:app --factory --reload
# or on Windows: set PYTHONPATH=src && uvicorn app.main:app --factory --reload
```

Open http://localhost:8000/docs for Swagger UI.

To test the API quickly:
```bash
# In another terminal (while server is running)
python test_server.py
```

## Highlights
- Clean OOP domain (`app/domain`) with invariants and methods
- Repository interface + in-memory repo implementation
- Service layer with business rules and validation
- FastAPI routers using DI for the service
- Structured logging and `X-Request-ID` middleware
- Full unit + API tests

## Related Learning Resources
- Cosmic Python (DDD in Python): `https://github.com/cosmicpython/code`
- FastAPI Best Practices: `https://github.com/zhanymkanov/fastapi-best-practices`
- FastAPI RealWorld Example App: `https://github.com/nsidnev/fastapi-realworld-example-app`
- Full Stack FastAPI Template: `https://github.com/tiangolo/full-stack-fastapi-template`


