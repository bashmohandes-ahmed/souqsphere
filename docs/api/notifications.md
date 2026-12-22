# Notifications API

| Method | Path | Description |
|---|---|---|
| GET | /api/notifications | List notifications (paginated) |
| POST | /api/notifications | Create notifications record |
| GET | /api/notifications/{id} | Fetch one |
| PATCH | /api/notifications/{id} | Update |
| DELETE | /api/notifications/{id} | Delete |

Auth: Bearer token. Errors: RFC7807 problem+json.
