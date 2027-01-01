# Server-Plugins

Alle Typen für Server-Plugins stammen aus dem Modul `fream-plugin-api`.

## Services des Kerns

Plugins erhalten die Service-Interfaces der Plugin-API per Konstruktor Injection, genau wie der Kern.

```java
@Service
public class LibraryReport {
    private final GameServiceInterface games;
    private final OwningGameServiceInterface owned;

    public LibraryReport(GameServiceInterface games, OwningGameServiceInterface owned) {
        this.games = games;
        this.owned = owned;
    }

    public int countFor(UUID userId) {
        return owned.findByUserUUID(userId).size();
    }
}
```

Services liefern Domain-Interfaces wie `Game` oder `User`, keine Entities. Selbst erzeugte Objekte lehnen die Services ab, sie müssen über die Services geladen werden.

`GameServiceInterface.findById` und `findAllByProviderIdentifier` liefern Spiele vollständig geladen, sie lassen sich also auch außerhalb einer Transaktion lesen, zum Beispiel in einem Event-Listener. `findAllByProviderIdentifier(provider, id)` findet alle Spiele mit dieser ID beim Provider, denn mehrere Spiele dürfen sie tragen, etwa die Fassungen eines Spiels für verschiedene Plattformen. `Game.getPlatformId()` nennt die Plattform eines Spiels, `PlatformServiceInterface` listet die Plattformen des Servers. `GameServiceInterface.summaries()` liefert ID, Titel, Plattform, Bibliothek, Ordner und Provider-IDs jedes Spiels, für Übersichten.

## Aktueller Nutzer und Rechte

```java
@GetMapping("/api/plugins/hello/me")
public ResponseEntity<?> me() {
    return currentUser.currentUserId()                      // CurrentUserAccess
            .map(id -> ResponseEntity.ok(Map.of(
                    "canGreet", permissions.has(id, "plugin.hello.greet"),   // PermissionCheck
                    "maxItems", permissions.limit(id, "plugin.hello.items"))))
            .orElseGet(() -> ResponseEntity.status(401).build());
}
```

- `@RequiresPermission("plugin.hello.greet")` an Methode oder Klasse verlangt alle genannten Rechte.
- Rechte und Limits eines Plugins heißen `plugin.<id>.<name>` und werden im Deskriptor (`.permissions(...)`, `.limits(...)`) oder über einen `PermissionContributor` deklariert.
- `plugin.<id>.use` existiert für jedes Plugin. Ohne dieses Recht hat ein Nutzer keinen Zugriff auf das Plugin.

## Events

```java
@Component
public class WelcomeListener implements FreamEventListener<CoreEvents.UserCreated> {
    @Override
    public Class<CoreEvents.UserCreated> eventType() {
        return CoreEvents.UserCreated.class;
    }

    @Override
    public void onEvent(CoreEvents.UserCreated event) {
        // event.userId() verwenden und benötigte Daten über die Services laden
    }
}
```

Events werden nach dem Commit der auslösenden Transaktion zugestellt, jeder Listener unabhängig von den anderen. Der Kern meldet unter anderem angelegte und gelöschte Nutzer, Online und Offline-Status, Freundschaften, hinzugefügte, geänderte und entfernte Spiele, abgeschlossene Scans, Spiele in der Bibliothek, Beginn und Ende von Spielsitzungen, gespeicherte und gelöschte Medien sowie neue Spielstand-Archive.

## Einstellungen

- `SettingsContributor` deklariert Einstellungen mit Schlüssel `plugin.<id>.<name>` und Standardwert, in der Kategorie `SettingCategory.PLUGINS` oder einer eigenen Kategorie `SettingCategory.of("plugin.<id>")`.
- `SettingValidator` prüft Werte vor dem Speichern und lehnt sie mit einer Meldung ab.
- Gelesen werden Werte über `SettingsServiceInterface.getSettingValueByKeyOr(key, fallback)`.
- `SettingUpdatedEvent` meldet Änderungen.
- Schlüssel, Tokens und Passwörter werden mit `SettingDefinition.secret(...)` deklariert. Die API sendet ihren Wert nie, das Adminpanel zeigt nur, ob einer gesetzt ist. Ein Plugin liest nur den Wert seiner eigenen geheimen Einstellungen (`plugin.<id>.*`). Bei Geheimnissen des Kerns oder anderer Plugins bekommt es den Fallback, `findAll` listet sie ohne Wert, und `SettingUpdatedEvent` trägt für sie keinen Wert.

> **Warnung**
>
> Server-Plugins laufen als Java-Code im selben Prozess wie der Kern. Die Regeln für Geheimnisse sperren den Zugriff über die Dienste des Kerns und über die API, auch aus den Admin-Seiten von Plugins, die mit dem Login des Admins arbeiten. Ein Plugin, das absichtlich direkt die Datenbank liest, halten sie nicht auf. Nur Plugins installieren, deren Signatur vertraut wird.
## Spiele packen

`GamePackerInterface` packt einen Ordner in die Chunks mit `manifest.sha256`, die Bibliotheken enthalten, mit dem Script `fream-packer.sh` des Kerns. `pack(source, target, chunkSize, tmpDir, output)` braucht ein leeres oder fehlendes Ziel, `verify(packed, output)` prüft Prüfsummen und Archive, `output` bekommt die Zeilen des Scripts als Fortschritt. Beide blockieren, bis das Script endet, ein Unterbrechen des Threads hält es an. `missingTools()` nennt Programme, die dem Server fehlen.

## Aktive Aufgaben

`TaskProgressServiceInterface` zeigt Arbeit eines Plugins in der Liste der aktiven Aufgaben oben im Adminpanel. `startTask(name, message, link)` legt einen Eintrag an, `sendUpdate(name, message)` ändert seinen Text und `finishTask(name, message)` entfernt ihn. Der Name muss unter den laufenden Aufgaben eindeutig sein. `link` ist ein Pfad im Adminpanel (ein Schrägstrich am Anfang, etwa `/plugin/<id>/<page>#/route`), den ein Klick auf den Eintrag öffnet. Ein Teil nach `#/` erreicht die Seite des Plugins als eigene Route. Andere Links werden ignoriert.

## Sandbox

`SandboxInterface.run(job, output)` führt ein Programm aus, dem nicht vertraut wird, siehe den Abschnitt Sandbox unter [Voraussetzungen](../installation/requirements.md). Ein `Job` nennt den Befehl, die `Mount`s (Ordner des Servers, Pfad in der Sandbox, nur lesbar, beschreibbar oder als Overlay), Umgebungsvariablen, den Startordner, Netzwerk, eine virtuelle Anzeige (`DISPLAY` wird gesetzt), ein Zeitlimit und Grenzen für Speicher und CPU. Mounts können die Systemordner der Sandbox nicht überdecken. `Mount.overlay(host, inside, changes)` zeigt einen Ordner beschreibbar, während er auf dem Server bleibt, wie er ist. Was der Auftrag schreibt, landet in `changes`, und ein späterer Auftrag mit demselben `changes` sieht es wieder. Das geht, wo `Status.overlays()` es meldet (bubblewrap 0.11 und Linux 5.11), sonst wird der Auftrag abgelehnt. `Result` enthält den Exit Code, ob das Zeitlimit es beendet hat und ob ein Programm die Speichergrenze erreicht hat (`outOfMemory`, der Exit Code allein würde dann täuschen), `output` bekommt jede Zeile. Ein Unterbrechen des Threads beendet das Programm mit allem, was es gestartet hat.

`status(refresh)` sagt, ob Jobs laufen können, ob Grenzen und eine Anzeige möglich sind und was fehlt. Ein Job, der etwas verlangt, das der Server nicht kann, scheitert mit `SandboxUnavailableException`, er läuft nie ohne den Schutz.

## Spiele importieren

`GameImportInterface.importPackage(request)` übernimmt ein fertiges Paket in eine Bibliothek und legt sein Spiel direkt über die Provider-ID an, ohne das Raten eines Scans. Der `ImportRequest` nennt den Paketordner, die Bibliothek, den Ordnernamen in der Bibliothek, Provider und ID des Spiels, die Startdatei, die Plattform (leer für die Standardplattform der Bibliothek), die Executoren und ob das Paket vorher geprüft wird. `removeGame(gameId, deleteFiles)` nimmt ein Spiel wieder aus seiner Bibliothek, mit seinem Ordner oder ohne, unter derselben Sperre wie Importe und Scans.

1. Alles wird geprüft, bevor sich etwas bewegt, und die Metadaten werden beim Provider geladen. Eine falsche Anfrage endet mit `IllegalArgumentException`, ein beschädigtes Paket mit `PackerException`, das Paket bleibt, wo es war.
2. Auf demselben Dateisystem wird das Paket in die Bibliothek umbenannt. Sonst wird es zuerst in einen versteckten Ordner der Bibliothek kopiert und dann umbenannt, das Original verschwindet danach. Scans überspringen versteckte Ordner.
3. Ordner und Spiel entstehen in einer Transaktion. Scans und Importe laufen nacheinander, ein Scan sieht also nie einen Ordner ohne sein Spiel.
4. Das neue Spiel wird mit `GameAdded` gemeldet und vollständig geladen zurückgegeben.

## Provider

Ein Plugin kann Metadaten, GIF oder Runtime-Provider bereitstellen, indem es eine der abstrakten Klassen erweitert. Der Provider ist eine Spring-Bean und erscheint im Adminpanel wie ein eingebauter.

```java
@Component
public class MyMetadataProvider extends AbstractGameApiProvider {
    @Override public String getProviderName() { return "my-provider"; }
    @Override public Set<GameApiCapability> getCapabilities() { return Set.of(/* ... */); }
    @Override public List<GameResultForm> findGames(String name, int limit) { /* Suche */ }
    @Override public ProviderGame getGameDetailsById(String id) { /* Details */ }
    @Override public String buildMediaUrl(String mediaId, MediaCategory category) { /* URL */ }
}
```

Provider deklarieren ihre Einstellungen selbst, etwa einen API-Key, und erhalten automatisch einen Schalter zum Aktivieren.

## Daten

### Key-Value-Speicher

Für kleine Datenmengen ohne eigene Tabellen steht ein Key-Value-Speicher bereit.

```java
PluginDataStore store = dataStores.forPlugin("hello");      // PluginDataStores
store.put("visits", userId.toString(), "{\"count\": 3}");
Optional<String> json = store.get("visits", userId.toString());
```

Collections dürfen bis zu 100 Zeichen lang sein, Schlüssel bis zu 200 und Werte bis zu einer Million Zeichen.

### Eigene Tabellen

Jedes Plugin hat ein eigenes Datenbankschema `plugin_<id>` (`PluginSchema.of(id)`), in dem seine Entities liegen.

```java
@Entity(name = "hello_Visit")
@Table(name = "visit", schema = "plugin_hello")
public class Visit {
    @Id private UUID id;
    private UUID userId;        // ID statt Beziehung zur Kern-Entity
    private int count;
}
```

- Entity-Namen benötigen das Präfix des Plugins, da sie serverweit eindeutig sein müssen.
- Join-Tabellen und Collection-Tabellen liegen ebenfalls im eigenen Schema.
- Beziehungen zu Entities des Kerns oder anderer Plugins sind nicht erlaubt, stattdessen werden IDs gespeichert.
- Flyway-Migrationen liegen in der Jar unter `db/plugin/<id>/V1__beschreibung.sql` und laufen im eigenen Schema, bevor Hibernate die Entities liest. Hibernate legt keine Tabellen an. Ein Plugin mit Entities ohne Migrationen wird abgelehnt.

Vor jeder Installation und jedem Update sichert der Server die Datenbank. "Daten löschen" im Plugin-Menü entfernt Schema, Speichereinträge, Medien und Einstellungen des Plugins.

### Medien

Dateien speichern Plugins über `MediaServiceInterface` mit eigenen Kategorien `MediaCategory.of("plugin.<id>.<name>")`. Medien mit Besitzer sind nur für diesen lesbar, Medien ohne Besitzer für alle angemeldeten Nutzer. Die Größe begrenzt `plugin_media_max_mb`.

## Nachrichten an Clients

```java
messenger.send("hello", userId, "ping", "{\"text\": \"Pong\"}");   // PluginMessenger
```

Die Nachricht erreicht alle Clients des Nutzers als Systemnachricht `plugin.hello.ping`. Der Client-Teil empfängt sie mit `fream.on('message', ...)`. Nachrichten werden nur versendet, solange das Plugin läuft. Ein Client, der nicht innerhalb einer Minute abholt, verpasst sie.

## Benachrichtigungen

Benachrichtigungen erreichen den Nutzer auch, wenn er gerade offline ist. Der Server bewahrt sie auf, bis ein Client sie angezeigt hat. Der Client zeigt sie wie eigene Benachrichtigungen an, ein Klick öffnet den Link.

```java
notifier.notify("hello", userId, PluginNotification.of(          // PluginNotifier
        Map.of("de", "Fertig", "en", "Done"),                     // Titel pro Sprache
        Map.of("de", "Der Export ist bereit.", "en", "The export is ready."))
        .withLink("/screens/catalog/game/" + gameId));           // optional, eine Seite des Clients
```

- Der Client nimmt den Text seiner Sprache, sonst Englisch, sonst den ersten.
- Titel haben höchstens 200 Zeichen, Texte höchstens 2000. Links müssen mit `/screens/` beginnen.
- Pro Nutzer bleiben höchstens 100 Benachrichtigungen, darüber fallen die ältesten weg.
- Online-Clients bekommen sie sofort, die übrigen holen sie beim nächsten Start mit `GET /api/notifications` und bestätigen jede mit `DELETE /api/notifications/{id}`.
- "Daten löschen" entfernt die Benachrichtigungen des Plugins, das Löschen eines Nutzers die Benachrichtigungen dieses Nutzers.

## Abhängigkeiten

Abhängigkeiten zu anderen Plugins werden im Manifest deklariert. `PluginRegistryInterface.isEnabled(id)` zeigt, ob eine optionale Abhängigkeit gerade läuft.

### Events zwischen Plugins

Plugins teilen keine Klassen. Sie tauschen einfache Daten über `PluginEvent` aus. Der Sender nutzt `PluginEvents.publish(type, data)`. Der Kern setzt das sendende Plugin anhand des aufrufenden Codes, kein Plugin kann also im Namen eines anderen senden. Der Typ besteht aus a bis z, Ziffern, Punkten, Unterstrichen und Bindestrichen, höchstens 64 Zeichen. Die Daten dürfen Text, Zahlen, true und false, null, Listen und Maps mit Text-Schlüsseln enthalten, höchstens 16384 Zeichen als JSON. Sie werden kopiert und lassen sich danach nicht mehr ändern.

```java
// Sender, Plugin requests
events.publish("request.accepted", Map.of("provider", "IGDB", "externalId", "100", "platformId", platformId));

// Empfänger, beliebiges Plugin
@Component
public class AcceptedListener implements FreamEventListener<PluginEvent> {
    public Class<PluginEvent> eventType() { return PluginEvent.class; }
    public void onEvent(PluginEvent e) {
        if (!e.pluginId().equals("requests") || !e.type().equals("request.accepted")) return;
        // e.data().get("externalId") ...
    }
}
```

Events von Plugins werden wie die des Kerns nach dem Commit der laufenden Transaktion zugestellt. Ist das sendende Plugin nicht installiert, kommen seine Events einfach nie an, eine optionale Abhängigkeit braucht also keinen weiteren Code.

## Admin-Seite

Eine eigene Konfigurationsseite wird im Deskriptor angegeben.

```java
.configPage("index.html")    // Datei in fream-admin/ der Jar
```

Das Adminpanel zeigt sie hinter dem Zahnrad an, ausgeliefert unter `/api/plugins/<id>/admin/`. Ohne eigene Seite zeigt das Zahnrad ein Formular mit den Einstellungen des Plugins.

Nach dem Laden schickt das Adminpanel der Seite eine Nachricht mit `postMessage`.

```json
{"type": "fream:init", "pluginId": "hello", "token": "<Login des Admins>", "theme": "dark"}
```

Die Seite akzeptiert nur Nachrichten mit dem eigenen Origin, denn Seite und Adminpanel teilen sich den Origin. Mit dem Token ruft sie eigene Endpunkte und die API des Kerns auf. Einstellungen des Plugins speichert sie mit `POST /api/settings/set?key=<Schlüssel>&value=<Wert>`, wobei zuvor die `SettingValidator` des Plugins laufen. Dafür genügt das Recht, Plugins zu verwalten. `fream-example-plugin` enthält eine vollständige Seite in `fream-admin/index.html`.

Die Nachricht kann eintreffen, bevor ein Modul-Script der Seite läuft. Ein kleines klassisches Script im `<head>` fängt sie deshalb am besten zuerst ab und hält sie, bis das Modul bereit ist.

### Eigene Seiten in der Navigation

Seiten, mit denen Admins regelmäßig arbeiten, bekommen einen eigenen Eintrag in der Navigation des Adminpanels.

```java
.adminPages(AdminPage.of("requests", "Requests", "requests.html", RIGHT_MANAGE)   // Schlüssel, Titel, Datei, Recht
        .withBadge("manage/badge"))                                               // optional: Zähler
```

| Feld | Bedeutung |
|---|---|
| Schlüssel | `a-z`, `0-9` und `-`, eindeutig im Plugin. Die Seite liegt im Adminpanel unter `/plugin/<id>/<Schlüssel>`. |
| Titel | Text des Eintrags. |
| Datei | Die Seite in `fream-admin/` der Jar. |
| Recht | Ein Recht des Plugins oder ein Recht `admin.*` des Kerns. Nur Admins mit diesem Recht sehen den Eintrag. Die Endpunkte der Seite prüfen es selbst. |
| Zähler | Ein Endpunkt des Plugins relativ zu `/api/plugins/<id>/`, der `{"count": n}` liefert. Ist n größer als 0, steht die Zahl neben dem Eintrag. |

Die Seite bekommt dieselbe Nachricht `fream:init` wie die Konfigurationsseite, zusätzlich mit `page`. Das Adminpanel fragt den Zähler alle 30 Sekunden ab. Nach einer Änderung schickt die Seite `window.parent.postMessage({type: 'fream:badge'}, location.origin)`, dann fragt das Adminpanel sofort. `GET /api/admin/plugin-pages` liefert die Einträge, die der angemeldete Admin sehen darf. Ein Endpunkt eines Plugins darf nicht unter `/api/plugins/<id>/admin/` liegen, dort liefert der Server die Dateien aus `fream-admin/`.

## Regeln für den Code

Vor dem Einschalten prüft der Server diese Regeln und lehnt Plugins bei Verstößen mit Begründung ab.

- Alle Klassen liegen in `org.fream.plugins.<id>` oder darunter oder in eigenen Packages außerhalb von `org.fream`.
- Endpunkte liegen ausschließlich unter `/api/plugins/<id>/`.
- Entities liegen im eigenen Schema und haben keine Beziehungen zu fremden Entities.
- Plugin-Beans implementieren keine Interfaces von Fream, für die der Kern eine eigene Bean hat. Erlaubt sind die Erweiterungspunkte `FreamPlugin`, `ExternalApiProvider`, `SettingsContributor`, `SettingValidator` und `PermissionContributor`. `FreamEventListener` ist ebenfalls zulässig, da der Kern keine eigenen Listener Beans besitzt.

Zusätzlich gelten zwei Konventionen, damit Plugins über Updates hinweg lauffähig bleiben.

- Bibliotheken, die der Server mitbringt (Spring, Jackson, Plugin-API), werden als `provided` eingebunden. Der Server bringt nur Jackson 3 mit (`tools.jackson.core:jackson-databind`). Die Annotationen stammen weiter aus `com.fasterxml.jackson.annotation`.
- Kompiliert wird mit `-parameters`, was die Parent POM bereits einstellt, damit Spring die Parameternamen kennt.

<!-- page nav -->

---

[‹ Das erste Plugin](getting-started.md) · [Inhalt](../README.md) · [Client-Teile ›](client-plugins.md) · [English](../../en/plugins/server-plugins.md)
