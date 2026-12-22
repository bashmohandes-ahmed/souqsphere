# Auth API

| Method | Path | Description |
|---|---|---|
| GET | /api/auth | List auth (paginated) |
| POST | /api/auth | Create auth record |
| GET | /api/auth/{id} | Fetch one |
| PATCH | /api/auth/{id} | Update |
| DELETE | /api/auth/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
