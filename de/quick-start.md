# Quick Start

Diese Anleitung richtet einen Fream Server und einen Client mit einem ersten Spiel ein. Zu jedem Schritt gibt es eine ausführliche Beschreibung in den weiteren Kapiteln.

## 1. Server starten

Voraussetzung ist ein Linux-System mit Java 26. Die Server-Jar wird in einem eigenen Ordner gestartet.

Die aktuelle Version des Backends herunterladen und folgende Befehle ausführen, um einen Ordner anzulegen und die Jar zu starten. Die Version im Beispiel ist 0.7.0 und wird durch die aktuelle Version ersetzt.

```bash
mkdir -p /opt/fream && cd /opt/fream
java -jar fream-0.7.0.jar
```

Beim ersten Start legt der Server den Nutzer `admin` an und gibt das Passwort einmalig im Terminal aus.

```
--- Admin Account Created ---
>>> User: admin
>>> Password: k2P9...
--- !!! You should change it !!! ---
```

Der Server ist danach auf Port 8080 erreichbar. Details unter [Server unter Linux](installation/server-linux.md).

### Konfiguration mit application.properties

Die Standardwerte stehen in der `application.properties` in der Jar. Eine eigene `application.properties` im Startordner neben der Jar, hier `/opt/fream/application.properties`, überschreibt einzelne Werte. Sie enthält nur die Einträge, die abweichen sollen, und wird beim nächsten Start gelesen.

```properties
server.port=9000
app.jwt_expiration_ms=604800000
```

| Eintrag | Standard | Wirkung |
|---|---|---|
| `server.port` | `8080` | HTTP-Port des Servers und des Adminpanels |
| `app.jwt_expiration_ms` | `86400000` (24 Stunden) | Wie lange eine Anmeldung gilt, in Millisekunden |
| `app.jwt.secret` | leer | Eigener Token-Schlüssel, alternativ über die Umgebungsvariable `FREAM_JWT_SECRET`. Leer heißt, der Server erzeugt beim ersten Start einen und speichert ihn in `app.jwt.secret-file`. |
| `app.jwt.secret-file` | `./data/jwt.secret` | Datei des erzeugten Token-Schlüssels |
| `app.cors.allowed-origins` | Client und Entwicklungsserver | Web Origins, deren Seiten die API aufrufen dürfen, alternativ über `FREAM_CORS_ORIGINS` |
| `server.request.header.forwarded.strategy` | `framework` | Wertet hinter einem Reverse Proxy die Header `X-Forwarded-Host`, `X-Forwarded-Proto` und `X-Forwarded-Port` aus, siehe [Server unter Linux](installation/server-linux.md#https) |
| `spring.datasource.url` | `jdbc:h2:file:./data/freamdb;...` | Lage der Datenbank, standardmäßig eine H2-Datei im Ordner `data` |
| `spring.servlet.multipart.max-file-size`, `spring.servlet.multipart.max-request-size` | `500MB` | Größte Datei bei Uploads, bspw. für Runtimes. Größen, die im Adminpanel unter **Settings** oder als Limits der Rollen eingestellt sind, etwa `plugin_upload_max_mb` oder `chat.attachment_mb`, können diesen Wert nicht überschreiten. Ein größerer Upload wird vorher abgelehnt. |
| `springdoc.swagger-ui.enabled`, `springdoc.api-docs.enabled` | `true` | Die API-Übersicht unter `/swagger-ui/index.html` und `/v3/api-docs` |

Jeder Eintrag lässt sich auch beim Start als Option setzen, bspw. `java -jar fream-0.7.0.jar --server.port=9000`. Eine Option geht der Datei vor. Einstellungen wie Medienordner, Registrierung oder Provider-Schlüssel stehen nicht in dieser Datei, sondern werden im Adminpanel unter **Settings** gesetzt.

## 2. Im Adminpanel anmelden

Unter `http://<server>:8080/` mit dem Nutzer `admin` anmelden und das Passwort anschließend im Profil ändern.

## 3. Rechte anpassen

Unter **Roles** die Rolle **USER** öffnen und ihre Rechte prüfen. Der Nutzer `admin` darf alles. Nutzer mit der Rolle USER dürfen standardmäßig keine Spiele herunterladen (`game.download`). Sollen weitere Nutzer Spiele installieren, dieses Recht erlauben. Weitere Rechte wie Chat, Mehrspieler oder Remote Play sind standardmäßig erlaubt und lassen sich dort einschränken. Siehe [Rollen und Rechte](administration/roles-rights.md).

## 4. Spiel vorbereiten

Spielordner werden mit `fream-packer.sh` aus dem Repository in Chunks gepackt. Das Ziel liegt in einem Bibliotheksordner.

```bash
./fream-packer.sh pack ~/my-games/MyGame /srv/fream/games/MyGame
```

Der Scan sucht die Metadaten anhand des Ordnernamens. Der Ordner sollte deshalb den Namen des Spiels tragen.

## 5. Bibliothek anlegen und scannen

Unter **Libraries** den Ordner `/srv/fream/games` als Bibliothek anlegen und einen Scan starten. Wird ein Spiel nicht automatisch erkannt, lässt es sich von Hand identifizieren. Siehe [Bibliotheken und Spiele](administration/libraries-games.md).

## 6. Executor anlegen

Unter **Game Executors** einen Executor anlegen und anschließend mit dem Spiel verknüpfen.

- Ein natives Linux-Spiel benötigt einen nativen Executor, dessen Plan in `ON_GAME_START` den Befehl `"{GAME_EXE}" {LAUNCH_OPTIONS}` ausführt.
- Ein Spiel für ein anderes System benötigt eine Runtime, zum Beispiel einen Compatibility Layer, die vorher unter **Runtimes** angelegt wird.

Siehe [Executoren](administration/executors.md) und [Execution Plans](administration/execution-plans.md).

## 7. Client installieren

Den Fream Client installieren und starten, die Serveradresse eingeben, bspw. `http://192.168.13.12:8080`, und anmelden oder registrieren. In den **Einstellungen** einen Speicherordner für Spiele festlegen. Siehe [Client unter Linux](installation/client-linux.md).

## 8. Spielen

Das Spiel im Katalog zur Bibliothek hinzufügen, installieren und mit **Spielen** starten. Der Client lädt die Chunks, führt die Installationsschritte aus und startet das Spiel.

> **Tipp**
>
> Schlägt ein Schritt des Execution Plans fehl, zeigt der Client Phase, Schritt, Feld und Ursache an. Häufige Ursachen sind falsche Pfade oder fehlende bzw. falsch konfigurierte Runtimes.

## Nächste Schritte

- Nutzer anlegen oder die Registrierung öffnen, siehe [Nutzer und Registrierung](administration/users.md)
- Rechte festlegen, siehe [Rollen und Rechte](administration/roles-rights.md)
- Cloud Saves einrichten, siehe [Cloud Saves](administration/save-games.md)

<!-- page nav -->

---

[‹ Begriffe](introduction/glossary.md) · [Inhalt](README.md) · [Voraussetzungen ›](installation/requirements.md) · [English](../en/quick-start.md)
