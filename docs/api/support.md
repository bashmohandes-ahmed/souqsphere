# Support API

| Method | Path | Description |
|---|---|---|
| GET | /api/support | List support (paginated) |
| POST | /api/support | Create support record |
| GET | /api/support/{id} | Fetch one |
| PATCH | /api/support/{id} | Update |
| DELETE | /api/support/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
