# Orders API

| Method | Path | Description |
|---|---|---|
| GET | /api/orders | List orders (paginated) |
| POST | /api/orders | Create orders record |
| GET | /api/orders/{id} | Fetch one |
| PATCH | /api/orders/{id} | Update |
| DELETE | /api/orders/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
