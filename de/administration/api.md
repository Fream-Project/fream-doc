# Die API nutzen

Adminpanel und Clients nutzen die REST API des Servers, die sich ebenso für eigene Skripte und Integrationen eignet. Die [API Reference](../api/README.md) beschreibt jeden Endpunkt mit Parametern, einem curl Beispiel und Antwortcodes.

## Anmeldung

Der Login liefert einen Token.

```bash
curl -s -X POST https://fream.example.org/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "password": "secret"}'
```

```json
{"token": "eyJhbGciOiJIUzI1NiJ9...", "expiresAt": 1795000000000, "userId": "6f1d2c4e-..."}
```

Dieser Token wird bei jeder weiteren Anfrage im Header `Authorization` mitgeschickt.

```bash
curl -s https://fream.example.org/api/gm/games/owned \
  -H "Authorization: Bearer $TOKEN"
```

Streams wie Medien oder Fortschrittsmeldungen akzeptieren den Token auch als Query Parameter `token`, da Player und Event Sources keine Header setzen können. Tokens sind 24 Stunden gültig.

## Rechte

Jeder Endpunkt prüft die Rechte des aufrufenden Nutzers. Für Skripte empfiehlt sich ein eigener Nutzer mit einer Rolle, die nur die benötigten Rechte enthält. `GET /api/user/permissions` liefert die Rechte des angemeldeten Nutzers.

## Antworten und Fehler

Erfolgreiche Anfragen antworten mit `200` und JSON, in einigen Fällen mit einfachem Text. Ein Neustart antwortet mit `202`. Fehler verwenden den passenden Statuscode und nach Möglichkeit einen JSON-Body mit festem Code in `error` und einer Beschreibung in `message`.

```json
{"status": 403, "error": "PERMISSION_DENIED", "permission": "admin.games.manage", "message": "You are missing the permission: Manage games"}
```

| Code | Bedeutung |
|---|---|
| `400` | Ungültige Anfrage, der Body nennt den Grund. |
| `401` | Nicht angemeldet oder Token ungültig beziehungsweise abgelaufen. |
| `403` | Recht fehlt (`PERMISSION_DENIED`), Konto gesperrt (`ACCOUNT_LOCKED`) oder ohne Rolle (`NO_ROLE`). |
| `404` | Nicht gefunden, auch bei Objekten, die der Nutzer nicht sehen darf, etwa versteckten Spielen. |
| `409` | Konflikt mit dem aktuellen Zustand, zum Beispiel beim letzten Admin. |
| `413` | Datei größer als das Limit. |

## Endpunkte von Plugins

Plugins stellen eigene Endpunkte unter `/api/plugins/<id>/` bereit. Diese antworten nur, solange das Plugin läuft, erfordern das Recht `plugin.<id>.use` und werden vom jeweiligen Plugin dokumentiert.

## WebSocket

Über `/api/ws/signaling` bauen die Clients Peer-to-Peer Verbindungen auf. Der WebSocket ist nicht als allgemeine API gedacht.

<!-- page nav -->

---

[‹ Plugins verwalten](plugins.md) · [Inhalt](../README.md) · [Aufbau ›](../backend/overview.md) · [English](../../en/administration/api.md)
