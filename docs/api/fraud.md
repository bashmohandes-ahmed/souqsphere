# Fraud API

| Method | Path | Description |
|---|---|---|
| GET | /api/fraud | List fraud (paginated) |
| POST | /api/fraud | Create fraud record |
| GET | /api/fraud/{id} | Fetch one |
| PATCH | /api/fraud/{id} | Update |
| DELETE | /api/fraud/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
