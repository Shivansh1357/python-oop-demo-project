## Architecture Overview

### Layers
- Domain: Entities (`Product`), exceptions, ports (`ProductRepository`, `UnitOfWork`)
- Services: `ProductService` orchestrates business rules and validations
- Infra: `InMemoryProductRepository` (simple adapter for demo)
- API: FastAPI routers and Pydantic schemas
- Core: Logging (request id), DI wiring

### OOP Practices
- Encapsulation of invariants in `Product` object via `__post_init__` and methods
- Repository protocol decouples service from storage
- Service as application layer for orchestration and validation
- Dependency injection via FastAPI `Depends` and `app.state`

### Request Flow
1. HTTP → Router → DTO validation
2. DI provides `ProductService`
3. Service uses repository to perform actions
4. Domain raises typed exceptions mapped to HTTP
5. Response serialized via Pydantic models (from_attributes)


