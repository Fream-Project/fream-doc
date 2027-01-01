# Aufbau des Backends

Das Backend ist ein Maven-Projekt im Repository `fream-backend` mit Spring Boot 4.2 auf Java 26. Es gibt zwei Module. Plugins liegen in eigenen Repositorys und bauen gegen die Plugin-API.

Tomcat, Hibernate, der PostgreSQL-Treiber und Objenesis stehen in der `pom.xml` von `fream-backend` auf neueren Versionen als in Spring Boot 4.2.0, weil diese Versionen Sicherheitslücken schließen. Der Kommentar dort nennt die CVEs. Sobald Spring Boot selbst gleich neue oder neuere Versionen mitbringt, fallen die Einträge weg. Plugins, deren Tests den Server starten, brauchen dieselben Einträge.

Aus den Test-Startern von `fream-server` ist JSONAssert ausgeschlossen. Die Tests nutzen es nicht, und es bringt `android-json` mit, ein seit 2013 nicht mehr gepflegtes Paket mit der Lücke CVE-2026-110974, für die es keine Korrektur geben wird. Für JSON in Tests gibt es Jackson und `jsonPath`.

| Modul | Inhalt |
|---|---|
| `fream-plugin-api` | Öffentliche Schnittstelle für Plugins mit Service-Interfaces, Domain-Interfaces, Werttypen, Events, dem Plugin-Vertrag und Werkzeugen. Enthält weder Entities noch Servercode. |
| `fream-server` | Der Server mit Controllern, Entities, Repositorys, Service-Implementierungen, Sicherheit, Plugin-System und Adminpanel. Hängt von der Plugin-API ab. |

## Interface und Implementierung

Die Trennung der beiden Module ist eine zentrale Designregel. Für jeden Bereich enthält die Plugin-API zwei Arten von Interfaces.

- ein **Domain-Interface**, zum Beispiel `Game`, `User` oder `Media`, das beschreibt, was anderer Code lesen und ändern darf
- ein **Service-Interface**, zum Beispiel `GameServiceInterface`, mit den Operationen

Der Server enthält die **Entity** (`GameEntity implements Game`), das **Repository** und den **Service** (`GameService implements GameServiceInterface`). Controller und andere Services sprechen nur über die Interfaces miteinander. So nutzen Plugins dieselben Operationen wie der Kern, und der Server kann sein Datenbankmodell ändern, ohne Plugins zu brechen.

Manche Operationen ergeben nur im Server Sinn, zum Beispiel Uploads aus einem Multipart-Request. Sie liegen in einem zweiten Interface mit der Endung `Internal` im Server, zum Beispiel `UserServiceInternal`. Die Bean ist dieselbe.

In den Diagrammen dieses Kapitels haben Klassen der Plugin-API einen grünen Kopf und das Stereotyp `API`. Klassen des Servers haben einen blauen Kopf.

## Start des Servers

`FreamApplication.main` startet den Server in mehreren Schritten.

1. **Vor Spring** sieht sich der `PluginLauncher` den Ordner `plugins/` an. Er übernimmt neue Jars aus `staging/`, prüft Signaturen, Manifeste und Abhängigkeiten und entscheidet, welche Jars geladen werden. Das Ergebnis landet in `plugins/state.json`.
2. Ein Class Loader entsteht, der die erlaubten Plugin-Jars sieht.
3. Spring startet mit diesem Class Loader. Plugin-Klassen werden wie jede andere Bean gefunden, weil ihre Packages unter `org.fream.plugins` liegen.
4. Bevor Hibernate die Tabellen abbildet, sichert der Server die Datenbank, wenn sich Plugins geändert haben, legt das Schema jedes Plugins an und führt seine Migrationen aus.
5. Initializer legen fehlende Einstellungen, die Admin-Rolle, den ersten Admin und die Inhaltsrechte an.

Ein Neustart aus dem Adminpanel schließt den Spring-Context und führt diese Schritte im selben Prozess erneut aus. Scheitert der Start mit Plugins, startet der Server noch einmal ohne Plugins und meldet den Fehler im Plugin-Menü.

## Daten

| Daten | Ablage |
|---|---|
| Datenbank | Standardmäßig H2 als Datei in `data/`, PostgreSQL ist auch möglich. Beim Start führt `CoreSchemaMigrator` die Flyway-Migrationen in `db/migration/<vendor>/` aus, nach einem Backup nach `data/backups/`. |
| Medien | Unterhalb der Einstellung `fream_data_root_path`, ein Ordner pro Medienkategorie |
| Spiele | Bibliotheksordner, nur lesender Zugriff |
| Plugins | Eigenes Datenbankschema und Key-Value-Speicher pro Plugin |

## Übersicht der Packages

| Package | Kapitel |
|---|---|
| `authentication`, `config`, `events`, `permission`, `settings`, `system` | [Kern-Packages](core-packages.md) |
| `gamemanagement`, `mediamanagement`, `api` | [Spieleverwaltung](game-management.md) |
| `user`, `social` | [Nutzer und Social](social-users.md) |
| `features.multiplayer`, `features.savegamesynchro`, `features.ytdownloader` | [Features](features.md) |
| `plugin` | [Plugin-System](plugin-system.md) |

Die [Klassendiagramme](diagrams.md) listen das Diagramm jedes Packages.

<!-- page nav -->

---

[‹ Die API nutzen](../administration/api.md) · [Inhalt](../README.md) · [Anfragen, Sicherheit und Fehler ›](request-flow.md) · [English](../../en/backend/overview.md)
