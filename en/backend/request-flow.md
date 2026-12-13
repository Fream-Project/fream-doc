# Requests, security and errors

![The way of a request through the server](../../diagrams/overview-request-flow.svg)

## Way of a request

1. **Security filter chain** (`config.SecurityConfig`). CSRF is off because the API uses tokens, not cookies. CORS allows only the origins in `app.cors.allowed-origins` (environment variable `FREAM_CORS_ORIGINS`), by default the client webview and the dev servers, without credentials. The signaling WebSocket uses the same list. The admin panel counts as the server's own origin, behind a reverse proxy through the headers `X-Forwarded-Host` and `X-Forwarded-Proto`. All paths below `/api/` pass the chain. The checks happen in the next steps.
2. **JWT filter** (`authentication.JwtAuthenticationFilter`). It reads the token from the header `Authorization: Bearer` or, for streams, from the parameter `token`. A valid token whose user exists becomes the logged in user of the request. The filter loads the **effective rights** of the user right now (not from the token) and puts them into the security context. A deleted user gets `401`. A locked user or a user without role gets `403` with `ACCOUNT_LOCKED` or `NO_ROLE`.
3. **Interceptors** (`config.WebConfig`) in this order
   - `OnlineTrackingInterceptor` marks the user as online.
   - `PluginEndpointInterceptor` closes the endpoints of plugins that do not run (`404 PLUGIN_NOT_AVAILABLE`). An endpoint belongs to a plugin by its path `/api/plugins/<id>/` and by the package of its controller.
   - `PermissionInterceptor` checks `@RequiresPermission` on the method or class, and `plugin.<id>.use` for plugin endpoints. Without login `401 NOT_LOGGED_IN`, without the right `403 PERMISSION_DENIED` with the key of the right.
4. **Method security.** `@PreAuthorize("isAuthenticated()")` on most controllers.
5. **Controller.** Checks inside the code where a rule depends on the data, for example `CurrentUser.require(...)` for attachments or `PermissionService.visible(...)` for hidden games.
6. **Service** through its interface.

## Protecting a new endpoint

```java
@PostMapping("/api/gm/something")
@PreAuthorize("isAuthenticated()")
@RequiresPermission(CorePermissions.ADMIN_GAMES)
public ResponseEntity<?> something() { ... }
```

- `@RequiresPermission` takes one or more keys. All of them are needed.
- New rights of the core are a constant and a line in `CorePermissions`.
- The test `EndpointProtectionTest` fails if an endpoint has no right, no login check and is not on its list of public endpoints. It also fails if code names a right that does not exist. So nothing is published by mistake.

## Errors

| Source | Answer |
|---|---|
| `PermissionException` anywhere | `403` with `status`, `error` (code), `message` and `permission`. |
| Upload too large for the server | `413 FILE_TOO_LARGE`. |
| Controller decisions | Status and a small JSON body with a fixed `error` code, or a short text. |
| Unknown path below `/api/` | The real status with a small JSON body (`SpaErrorController`). |
| Unknown path elsewhere | The admin panel (`index.html`), which routes in the browser. |

## Signaling WebSocket

`/api/ws/signaling` is authenticated at the handshake by `SignalingAuthHandshakeInterceptor` with the same token. See [Features](features.md).

<!-- page nav -->

---

[‹ Structure](overview.md) · [Contents](../README.md) · [Core packages ›](core-packages.md) · [Deutsch](../../de/backend/request-flow.md)
