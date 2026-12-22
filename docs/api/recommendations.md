# Recommendations API

| Method | Path | Description |
|---|---|---|
| GET | /api/recommendations | List recommendations (paginated) |
| POST | /api/recommendations | Create recommendations record |
| GET | /api/recommendations/{id} | Fetch one |
| PATCH | /api/recommendations/{id} | Update |
| DELETE | /api/recommendations/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
