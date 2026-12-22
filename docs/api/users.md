# Users API

| Method | Path | Description |
|---|---|---|
| GET | /api/users | List users (paginated) |
| POST | /api/users | Create users record |
| GET | /api/users/{id} | Fetch one |
| PATCH | /api/users/{id} | Update |
| DELETE | /api/users/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
