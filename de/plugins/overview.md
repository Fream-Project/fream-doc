# Was Plugins können

Plugins erweitern Fream, ohne den Kern zu verändern. Ein Plugin ist eine Jar-Datei, die der Server beim Start lädt, und kann Code für den Server, einen Teil für den Client oder beides enthalten.

![Arten von Plugins und Stufen von Client-Teilen](../../diagrams/overview-plugin-kinds.svg)

## Arten

| Art | Inhalt | Typischer Einsatz |
|---|---|---|
| **Server-Plugin** | Java-Code, der im Server läuft | Endpunkte, Metadaten, GIF oder Runtime-Provider, Reaktionen auf Events, eigene Einstellungen, Rechte und Tabellen |
| **Server und Client** | Java-Code und der Ordner `fream-client/` | Funktionen mit eigenem Backend und eigenen Seiten im Client |
| **Client-Plugin** | Nur `fream-client/` und `type=client` im Manifest, ohne Java-Code | Themes, kleine Werkzeugseiten, Anpassungen der Oberfläche |

## Stufen eines Client-Teils

Jede Stufe umfasst die Möglichkeiten der vorherigen. Jede Stufe wird geladen, wenn die Jar mit einem vertrauenswürdigen Schlüssel signiert ist oder der Admin sie bestätigt, die Entscheidung liegt beim Admin.

| Stufe | Möglichkeiten |
|---|---|
| `sandbox` | Eigene Seiten in abgeschotteten Frames, als Seite in der Navigation, Panel auf Spielseiten, Abschnitt in den Einstellungen, Fenster im Overlay oder unsichtbare Hintergrundseite |
| `theme` | Zusätzlich eine CSS-Datei für den gesamten Client |
| `ui` | Zusätzlich ein JavaScript-Modul mit vollem Zugriff im Client, das über Andockstellen Teile der Oberfläche ergänzt oder ersetzt |
| `native` | Zusätzlich ein eigenes Programm pro Plattform, mit dem das Modul über JSON-Zeilen kommuniziert |

Nutzer bestätigen jede neue Version eines Client-Teils und können Plugins ablehnen, die nicht als Pflicht markiert sind. Native Programme lassen sich immer ablehnen.

## Möglichkeiten auf dem Server

- alle **Service-Interfaces** der Plugin-API, die auch der Kern verwendet, etwa für Spiele, Nutzer, Medien, Einstellungen, Chats und Spielstände
- **Events** des Kerns über `FreamEventListener`
- **Einstellungen** über `SettingsContributor` und `SettingValidator`
- **Rechte und Limits** über den Deskriptor oder einen `PermissionContributor`
- **Provider** auf Basis von `AbstractGameApiProvider`, `AbstractGifApiProvider` oder `AbstractRuntimeApiProvider`
- **Daten** in einem Key-Value-Speicher oder in eigenen JPA-Entities mit Flyway-Migrationen in einem eigenen Schema
- **Nachrichten** an die Clients eines Nutzers über `PluginMessenger`
- eine eigene **Admin-Seite** hinter dem Zahnrad im Plugin-Menü

## Regeln

- Der Code liegt im Package `org.fream.plugins.<id>`. Klassen in anderen Kern-Packages führen zur Ablehnung.
- Endpunkte liegen unter `/api/plugins/<id>/` und antworten nur, solange das Plugin läuft.
- Plugins verwenden Interfaces statt Entities des Kerns. Eigene Entities speichern IDs statt Beziehungen zu Kern-Entities.
- Plugins ersetzen keine Implementierungen des Kerns. Nur die genannten Erweiterungspunkte dürfen implementiert werden.
- Voraussetzungen wie Versionen von Plugin-API, Server und Client und Abhängigkeiten werden geprüft, bevor Code geladen wird.

## Einstieg

1. [Das erste Plugin](getting-started.md) führt durch ein vollständiges Server-Plugin.
2. [Server-Plugins](server-plugins.md) beschreibt alle Erweiterungspunkte.
3. [Client-Teile](client-plugins.md) und [Stufen ui und native](ui-native.md) beschreiben die Clientseite.
4. [Signieren und Verteilen](signing-distribution.md) beschreibt die Veröffentlichung.
5. [Die Beispiel-Plugins](examples.md) dienen als Vorlagen.

<!-- page nav -->

---

[‹ Tests und Diagnose](../client/testing.md) · [Inhalt](../README.md) · [Das erste Plugin ›](getting-started.md) · [English](../../en/plugins/overview.md)
