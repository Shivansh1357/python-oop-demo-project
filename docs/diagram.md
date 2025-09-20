### Sequence

```mermaid
sequenceDiagram
  autonumber
  participant C as Client
  participant API as FastAPI Router
  participant S as ProductService
  participant R as ProductRepository
  participant D as Domain

  C->>API: POST /api/products
  API->>S: create(dto)
  S->>D: new Product(...)
  D-->>S: product
  S->>R: add(product)
  R-->>S: ack
  S-->>API: product
  API-->>C: 201 ProductOut
```


