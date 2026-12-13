# Spieleverwaltung

Spiele, Bibliotheken, Executoren, Runtimes, Medien und die externen Provider.

## gamemanagement

Die Controller und Admin-Services des Spielebereichs.

| Klasse | Aufgabe |
|---|---|
| `GameController` | Katalog, eigene Bibliothek, Spieldetails, Bearbeiten, Identifizieren, Medien von Spielen, Executoren von Spielen. |
| `LibraryController`, `LibraryAdminService` | Bibliotheken und ihre Scans. |
| `LibraryWatchtower` | Führt Scans aus. Vergleicht die Ordner auf der Platte mit den bekannten Spielen, sucht Metadaten für neue Ordner und entfernt Spiele ohne Ordner. Es läuft immer nur ein Scan gleichzeitig. |
| `GameAdminService` | Baut die Spieldaten für die API, bearbeitet Spiele, fügt Medien hinzu, prüft Spielstand-Einträge. |
| `GameExecutorController` | Executoren und ihre Execution Plans. Prüft Pfad-Variablen und Spielstand-Einträge vor dem Speichern. |
| `RuntimeController` | Runtime-Quellen, Releases, Download und Upload von Runtimes. |
| `DownloadController` | Manifest und Chunks eines Spiels. Lehnt Chunknamen mit Pfad ab. |
| `TagController` | Tags und die Tags von Spielen. Legt das Inhaltsrecht jedes Tags an und entfernt es. |
| `TaskProgressService` | Fortschritt von Hintergrundaufgaben als Server Sent Events. Schaltet das Puffern im Proxy für diese Antworten ab. |
| `GameSizeCache` | Merkt sich die Größe von Spielordnern, weil das Durchlaufen großer Ordner bei jeder Listenanfrage langsam ist. |

![Package gamemanagement](../../diagrams/backend-gamemanagement.svg)

### gamemanagement.database

Ein Unterpackage pro Entity, jedes mit Interface (Plugin-API), Entity, Repository und Service.

| Package | Inhalt |
|---|---|
| `game` | `Game`, `GameEntity`, `GameMetadata`. Ein Spiel kennt Bibliothek, Ordner, Metadaten, Medien, Genres, Tags, Executoren, Provider-IDs und Spielstand-Einträge. |
| `library` | `Library`, `LibraryEntity`, `ScannedFolder`. |
| `genre` | Genres von Spielen. |
| `tag` | `TagEntity`. Tags gibt es nur im Server. |
| `executor` | `GameExecutor` mit seinem `Operator` und Execution Plan. |
| `executor.operators` | `NativeOperator` und `CompatibilityRuntimeOperator` (geordnete Runtime-IDs). |
| `runtime` | `GameRuntime` (eine gespeicherte Runtime-Datei) und `RuntimeSource` (eine Release-Quelle). |
| `runtime.execution` | `ExecutionPlanForm`, `ExecutionStepForm` und `StepPhase` definieren das Format der Execution Plans. Der Client hat dasselbe Modell in Rust. |

![Package gamemanagement.database.game](../../diagrams/backend-gamemanagement-database-game.svg)

![Package gamemanagement.database.executor](../../diagrams/backend-gamemanagement-database-executor.svg)

![Package gamemanagement.database.runtime](../../diagrams/backend-gamemanagement-database-runtime.svg)

![Package gamemanagement.database.runtime.execution](../../diagrams/backend-gamemanagement-database-runtime-execution.svg)

## mediamanagement

Alle Dateien, die der Server außer Spielen speichert, sind **Medien**, darunter Cover, Trailer, Profilmedien, Anhänge, Cloud Saves, Runtimes und Plugin-Dateien.

| Klasse | Aufgabe |
|---|---|
| `Media`, `MediaEntity` | Eine gespeicherte Datei mit Kategorie, Typ, Besitzer, Größe und Originalname. |
| `MediaCategory` | Erweiterbarer Werttyp. Bestimmt den Ordner unter `fream_data_root_path`. |
| `MediaService` | Upload, Download von einer URL, Löschen, physischer Pfad. |
| `MediaController` | Streamt Medien mit Range-Requests und prüft, wer welche Kategorie lesen darf. |
| `FileUpload` | Ein Upload unabhängig von der Webschicht. Der Server verpackt Multipart-Dateien, Plugins können einen aus Bytes erzeugen. |
| `MediaSchemaMigration` | Macht neue Kategorien in bestehenden Datenbanken speicherbar. |

![Package mediamanagement](../../diagrams/backend-mediamanagement.svg)

## api

Verbindungen zu externen Diensten. Jeder Provider ist eine Spring-Bean, die `ExternalApiProvider` implementiert und ihre eigenen Einstellungen deklariert. `ApiProviderRegistry` findet alle, auch die von Plugins, und gibt den passenden heraus.

| Package | Inhalt |
|---|---|
| `api` | `ApiProviderRegistry`, `ExternalApiProvider`, `ApiDomain`, `OpenValue`, `HttpJson`. |
| `api.game` | `AbstractGameApiProvider` und die eingebauten Metadaten-Provider. `TitleSimilarity` bewertet, wie gut ein gefundener Titel zu einem Ordnernamen passt. `ProviderGame` ist das Ergebnis unabhängig vom Provider. |
| `api.gif` | `AbstractGifApiProvider` und der eingebaute GIF-Provider. |
| `api.runtime` | `AbstractRuntimeApiProvider` und der Provider für Release-Seiten von Code-Repositorys. |
| `api.dto` | Ergebnis-Records von Suchen. |

![Package api](../../diagrams/backend-api.svg)

![Package api.game](../../diagrams/backend-api-game.svg)

<!-- page nav -->

---

[‹ Kern-Packages](core-packages.md) · [Inhalt](../README.md) · [Nutzer und Social ›](social-users.md) · [English](../../en/backend/game-management.md)
