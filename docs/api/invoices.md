# Invoices API

| Method | Path | Description |
|---|---|---|
| GET | /api/invoices | List invoices (paginated) |
| POST | /api/invoices | Create invoices record |
| GET | /api/invoices/{id} | Fetch one |
| PATCH | /api/invoices/{id} | Update |
| DELETE | /api/invoices/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
