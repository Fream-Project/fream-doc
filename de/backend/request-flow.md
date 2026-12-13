# Anfragen, Sicherheit und Fehler

![Der Weg einer Anfrage durch den Server](../../diagrams/overview-request-flow.svg)

## Weg einer Anfrage

1. **Security Filter Chain** (`config.SecurityConfig`). CSRF ist aus, weil die API-Tokens statt Cookies nutzt. CORS erlaubt nur die Origins aus `app.cors.allowed-origins` (Umgebungsvariable `FREAM_CORS_ORIGINS`), standardmäßig die Client-Webview und die Entwicklungsserver, ohne Credentials. Der Signaling-WebSocket nutzt dieselbe Liste. Das Adminpanel gilt als eigene Origin, hinter einem Reverse Proxy über die Header `X-Forwarded-Host` und `X-Forwarded-Proto`. Alle Pfade unter `/api/` passieren die Chain. Die Prüfungen kommen in den nächsten Schritten.
2. **JWT Filter** (`authentication.JwtAuthenticationFilter`). Er liest den Token aus dem Header `Authorization: Bearer` oder, für Streams, aus dem Parameter `token`. Ein gültiger Token, dessen Nutzer existiert, wird zum angemeldeten Nutzer der Anfrage. Der Filter lädt die **wirksamen Rechte** des Nutzers genau jetzt (nicht aus dem Token) und legt sie in den Security Context. Ein gelöschter Nutzer bekommt `401`. Ein gesperrter Nutzer oder einer ohne Rolle bekommt `403` mit `ACCOUNT_LOCKED` oder `NO_ROLE`.
3. **Interceptoren** (`config.WebConfig`) in dieser Reihenfolge
   - `OnlineTrackingInterceptor` markiert den Nutzer als online.
   - `PluginEndpointInterceptor` schließt die Endpunkte von Plugins, die nicht laufen (`404 PLUGIN_NOT_AVAILABLE`). Ein Endpunkt gehört zu einem Plugin über seinen Pfad `/api/plugins/<id>/` und über das Package seines Controllers.
   - `PermissionInterceptor` prüft `@RequiresPermission` an Methode oder Klasse und `plugin.<id>.use` für Plugin-Endpunkte. Ohne Login `401 NOT_LOGGED_IN`, ohne Recht `403 PERMISSION_DENIED` mit dem Schlüssel des Rechts.
4. **Method Security.** `@PreAuthorize("isAuthenticated()")` an den meisten Controllern.
5. **Controller.** Prüfungen im Code, wo eine Regel von den Daten abhängt, zum Beispiel `CurrentUser.require(...)` für Anhänge oder `PermissionService.visible(...)` für versteckte Spiele.
6. **Service** über sein Interface.

## Einen neuen Endpunkt schützen

```java
@PostMapping("/api/gm/something")
@PreAuthorize("isAuthenticated()")
@RequiresPermission(CorePermissions.ADMIN_GAMES)
public ResponseEntity<?> something() { ... }
```

- `@RequiresPermission` nimmt einen oder mehrere Schlüssel. Alle werden gebraucht.
- Neue Rechte des Kerns sind eine Konstante und eine Zeile in `CorePermissions`.
- Der Test `EndpointProtectionTest` schlägt fehl, wenn ein Endpunkt kein Recht, keine Login-Prüfung hat und nicht auf seiner Liste öffentlicher Endpunkte steht. Er schlägt auch fehl, wenn Code ein Recht nennt, das es nicht gibt. So wird nichts aus Versehen veröffentlicht.

## Fehler

| Quelle | Antwort |
|---|---|
| `PermissionException` irgendwo | `403` mit `status`, `error` (Code), `message` und `permission`. |
| Upload zu groß für den Server | `413 FILE_TOO_LARGE`. |
| Entscheidungen im Controller | Status und ein kleiner JSON-Body mit festem `error` Code oder ein kurzer Text. |
| Unbekannter Pfad unter `/api/` | Der echte Status mit einem kleinen JSON-Body (`SpaErrorController`). |
| Unbekannter Pfad anderswo | Das Adminpanel (`index.html`), das im Browser routet. |

## Signaling-WebSocket

`/api/ws/signaling` wird beim Handshake von `SignalingAuthHandshakeInterceptor` mit demselben Token geprüft. Siehe [Features](features.md).

<!-- page nav -->

---

[‹ Aufbau](overview.md) · [Inhalt](../README.md) · [Kern-Packages ›](core-packages.md) · [English](../../en/backend/request-flow.md)
