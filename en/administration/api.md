# Using the API

The admin panel and the clients use the REST API of the server, which is equally suited for own scripts and integrations. The [API Reference](../api/README.md) describes every endpoint with parameters, a curl example and response codes.

## Authentication

The login returns a token.

```bash
curl -s -X POST https://fream.example.org/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "password": "secret"}'
```

```json
{"token": "eyJhbGciOiJIUzI1NiJ9...", "expiresAt": 1795000000000, "userId": "6f1d2c4e-..."}
```

This token is sent with every further request in the `Authorization` header.

```bash
curl -s https://fream.example.org/api/gm/games/owned \
  -H "Authorization: Bearer $TOKEN"
```

Streams such as media or progress events also accept the token as query parameter `token`, as players and event sources cannot set headers. Tokens are valid for 24 hours.

## Rights

Every endpoint checks the rights of the calling user. For scripts, a dedicated user with a role containing only the required rights is recommended. `GET /api/user/permissions` returns the rights of the logged in user.

## Responses and errors

Successful requests answer with `200` and JSON, in some cases with plain text. A restart answers with `202`. Errors use the matching status code and, where possible, a JSON body with a fixed code in `error` and a description in `message`.

```json
{"status": 403, "error": "PERMISSION_DENIED", "permission": "admin.games.manage", "message": "You are missing the permission: Manage games"}
```

| Code | Meaning |
|---|---|
| `400` | Invalid request, the body states the reason. |
| `401` | Not logged in, or the token is invalid or expired. |
| `403` | Right missing (`PERMISSION_DENIED`), account locked (`ACCOUNT_LOCKED`) or without role (`NO_ROLE`). |
| `404` | Not found, also for objects the user may not see, such as hidden games. |
| `409` | Conflict with the current state, for example concerning the last admin. |
| `413` | File larger than the limit. |

## Plugin endpoints

Plugins provide their own endpoints under `/api/plugins/<id>/`. They only answer while the plugin runs, require the right `plugin.<id>.use` and are documented by the respective plugin.

## WebSocket

Clients use `/api/ws/signaling` to establish peer to peer connections. The WebSocket is not intended as a general purpose API.

<!-- page nav -->

---

[‹ Managing plugins](plugins.md) · [Contents](../README.md) · [Structure ›](../backend/overview.md) · [Deutsch](../../de/administration/api.md)
