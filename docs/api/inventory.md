# Inventory API

| Method | Path | Description |
|---|---|---|
| GET | /api/inventory | List inventory (paginated) |
| POST | /api/inventory | Create inventory record |
| GET | /api/inventory/{id} | Fetch one |
| PATCH | /api/inventory/{id} | Update |
| DELETE | /api/inventory/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
