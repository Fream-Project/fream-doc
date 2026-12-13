# Die Beispiel-Plugins

Drei Repositorys dienen als lauffähige Vorlagen für eigene Plugins. Jedes eigene Plugin bekommt ein eigenes Repository. Jede Datei ist ausführlich kommentiert, die Kommentare erklären jeden Baustein an der Stelle, an der er verwendet wird.

| Repository | Art | Stufe | Zeigt |
|---|---|---|---|
| `fream-example-plugin` | Server und Client | sandbox | Endpunkte mit Rechten und Limit, geprüfte Einstellung, Key-Value-Speicher, Event-Listener, Nachrichten an Clients, jede Andockstelle für Seiten, Konfigurationsseite |
| `fream-example-ui-plugin` | nur Client | ui | Bereiche, Seitenersatz, Abfangen von Benachrichtigungen, Navigationseintrag, Geräteeinstellungen |
| `fream-example-native-plugin` | nur Client | native | ein eigenes Programm mit JSON-Zeilen, gestartet aus einem Kasten in den Einstellungen |

## Als Vorlage verwenden

Für ein Plugin mit Server-Code dient `fream-example-plugin` als Ausgangspunkt. Die ID steht dort nur an zwei Stellen, alle Pfade, Schlüssel und Rechte werden aus der Konstante `ExamplePlugin.ID` gebildet.

1. Das Repository kopieren oder forken. `fream.version` in `pom.xml` ist die Server-Version, für die das Plugin gebaut wird.
2. `artifactId` und `name` in `pom.xml` ändern.
3. Eine ID wählen und in `fream-plugin.properties` sowie in `ExamplePlugin.ID` eintragen.
4. Die Java-Dateien in das Package `org.fream.plugins.<id>` verschieben, mit `_` statt `-` in der ID.
5. Die Klassen umbenennen und nicht benötigte Teile löschen.
6. `title` in `fream-client/plugin.json` anpassen.

Ein Test schlägt fehl, solange Manifest und `ExamplePlugin.ID` verschiedene IDs nennen. Außerhalb dieses Repositorys ersetzt eine eigene Parent POM die von Fream, dann brauchen `fream-plugin-api` und Spring eine Versionsangabe. Für ein reines Client-Plugin der Stufe ui oder native gilt dasselbe mit dem passenden Beispiel-Modul.

## `fream-example-plugin`

```
fream-example-plugin/
  pom.xml
  src/main/java/org/fream/plugins/example/
    ExamplePlugin.java            Deskriptor, ID, Rechte, Limit, Client Teil, Konfigurationsseite
    ExampleSettings.java          Einstellung plugin.example.greeting mit Prüfung der Werte
    ExampleController.java        Endpunkte unter /api/plugins/example/
    ExampleNotes.java             Notizen pro Nutzer im Key Value Speicher
    ExampleWelcomeListener.java   Willkommensnotiz für neue Nutzer (Event UserCreated)
  src/main/resources/
    fream-plugin.properties
    fream-client/
      plugin.json                 Stufe sandbox, alle fünf Andockstellen
      fream-plugin-sdk.js
      page.html                   eigene Seite mit Gruß, Ping und Notizen
      game.html                   Panel auf Spielseiten
      settings.html               Abschnitt in den Einstellungen mit einer Nutzereinstellung
      background.html             unsichtbar, macht aus Nachrichten Toasts
      style.css
    fream-admin/
      index.html                  Konfigurationsseite im Adminpanel
  src/test/java/...               Tests ohne Server
```

### Endpunkte

| Endpunkt | Recht | Zweck |
|---|---|---|
| `GET /hello` | `plugin.example.greet` | Gruß aus der Einstellung |
| `POST /ping` | nur `plugin.example.use` | Nachricht an alle Clients des Nutzers |
| `GET /notes` | `plugin.example.notes` | Notizen des Nutzers und sein Limit |
| `POST /notes` | `plugin.example.notes` | Notiz anlegen, 409 bei erreichtem Limit |
| `DELETE /notes/{id}` | `plugin.example.notes` | eigene Notiz löschen |
| `GET /stats` | `plugin.example.stats` | Statistik für die Konfigurationsseite |

Alle Pfade liegen unter `/api/plugins/example/`. Die Rechte `greet` und `notes` erlauben Rollen, die den Standards folgen. `stats` ist standardmäßig verboten und damit nur für die Admin-Rolle und ausdrücklich berechtigte Rollen erreichbar. Das Limit `plugin.example.max_notes` liegt bei 20 Notizen und lässt sich pro Rolle ändern.

### Abläufe

Das Beispiel zeigt den vollständigen Weg zwischen Client-Teil, eigenem Backend und Kern.

1. Die Seite des Plugins ruft `fream.api('/hello')` auf und zeigt den Gruß aus der Einstellung.
2. Der Knopf ruft `POST /api/plugins/example/ping` auf. Der Controller schickt mit `PluginMessenger` eine Nachricht an alle Clients des Nutzers, die Hintergrundseite zeigt sie als Toast.
3. Notizen legt die Seite mit `fream.api('/notes', {method: 'POST', body: {text}})` an. Der Controller fragt das Limit über `PermissionCheck` ab und speichert über `ExampleNotes`.
4. Wird ein Nutzer angelegt, schreibt `ExampleWelcomeListener` ihm eine erste Notiz.
5. Auf der Konfigurationsseite sieht ein Admin die Statistik und ändert den Gruß. `ExampleSettings` lehnt leere und zu lange Werte mit einer Meldung ab.

### Tests

`ExamplePluginTest` läuft ohne Server. Der Key-Value-Speicher wird dort durch eine Variante im Speicher ersetzt. Geprüft werden Deskriptor, Namensräume, die Prüfung der Einstellung, Notizen mit Limit und der Event-Listener.

```bash
./mvnw test
```

## `fream-example-ui-plugin`

```
fream-example-ui-plugin/
  src/main/resources/
    fream-plugin.properties   type=client
    fream-client/
      plugin.json             Stufe ui, Script ui.js
      ui.js
```

`ui.js` fügt einen Kasten in `library.top` ein, ein Label in `navbar.end`, einen Schalter in `settings.top`, markiert Benachrichtigungen und fügt einen Navigationseintrag hinzu. Ist der Schalter an, ersetzt es die Download-Seite über `fream.pages.replace('/screens/downloads', ...)`. Der Schalter ist eine Geräteeinstellung, ein Neuladen wendet ihn an. Am Ende der Datei sind die übrigen Aufrufe der Stufe ui aufgelistet.

Das Plugin mit einem vertrauenswürdigen Schlüssel signieren oder im Plugin-Menü bestätigen, siehe [Signieren und Verteilen](signing-distribution.md).

## `fream-example-native-plugin`

```
fream-example-native-plugin/
  src/main/resources/
    fream-plugin.properties   type=client
    fream-client/
      plugin.json             Stufe native, Programm für linux-x86_64 und linux-aarch64
      ui.js                   Kasten in den Einstellungen mit Start, Ping und Stopp
      bin/helper.sh           das Programm
```

`helper.sh` ist ein Shell-Skript und läuft deshalb auf jedem Linux ohne Compiler. Ein echtes Plugin liefert ein kompiliertes Programm pro Plattform. Das Skript meldet sich nach dem Start mit `{"type":"ready"}`, beantwortet `{"type":"ping"}` mit `{"type":"pong", ...}` und endet bei `{"type":"quit"}`. Protokollzeilen schreibt es nach stderr, der Client legt sie in `stderr.log` im Datenordner ab. Beim Stoppen beendet der Client das Programm ohne Vorwarnung, deshalb speichert ein Programm wichtige Daten sofort.

## Alle drei bauen

Jedes Repository baut für sich, die Jar liegt in `target/`.

```bash
./mvnw package
```

## Testen

1. Die Jars im Plugin-Menü hochladen oder nach `plugins/staging/` kopieren, signierte Jars zusammen mit ihrer `.sig` Datei. Das Signieren ist optional, siehe [Signieren und Verteilen](signing-distribution.md).
2. Den Server neu starten. Unsignierte Jars mit **Load anyway** bestätigen und den Server erneut starten.
3. Im Client anmelden und die Plugins im Zustimmungsdialog annehmen.
4. Die Ergebnisse prüfen, in der Bibliothek (Beispiel ui), in den Einstellungen (alle drei), in der Navigation (eigene Seite mit Notizen) und im Adminpanel hinter dem Zahnrad des ersten Beispiels.

<!-- page nav -->

---

[‹ Signieren und Verteilen](signing-distribution.md) · [Inhalt](../README.md) · [Überblick ›](../steam-emulator/overview.md) · [English](../../en/plugins/examples.md)
