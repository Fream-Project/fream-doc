# Kern-Packages

Alle Packages liegen unter `org.fream`. Jeder Abschnitt nennt die wichtigen Klassen und zeigt das Klassendiagramm des Packages. Die Diagramme entstehen aus dem Code, siehe [Klassendiagramme](diagrams.md).

## Wurzel-Package

`FreamApplication` startet den Plugin-Launcher, dann Spring, und bietet `restart()` für den Neustart aus dem Adminpanel. Scheitert ein Start mit Plugins, startet sie erneut ohne Plugins.

![Package org.fream](../../diagrams/backend-root.svg)

## authentication

Anmeldung und Tokens.

| Klasse | Aufgabe |
|---|---|
| `AuthController` | Login, Registrierung, Namensprüfung, Tokenprüfung. |
| `JwtUtils` | Erstellt und prüft Tokens (HMAC). Der Schlüssel kommt aus `FREAM_JWT_SECRET` oder der Datei `data/jwt.secret`. |
| `JwtAuthenticationFilter` | Macht aus einem Token den Nutzer der Anfrage und lädt die Rechte. Siehe [Anfragen, Sicherheit und Fehler](request-flow.md). |
| `AdminSetup` | Legt den ersten Admin an oder setzt ihn mit `--resetAdmin` zurück. |

![Package authentication](../../diagrams/backend-authentication.svg)

### authentication.quickconnect

`QuickConnectService` hält wartende Sitzungen im Speicher. Ein Gerät ohne Login bekommt einen geheimen Session-Key und einen kurzen Code aus sechs Zeichen. Ein angemeldeter Nutzer bestätigt den Code, dann bekommt das wartende Gerät bei seiner nächsten Abfrage einen Token. Falsche Codes werden gebremst.

![Package authentication.quickconnect](../../diagrams/backend-authentication-quickconnect.svg)

## config

Spring-Konfiguration für Sicherheit, CORS, den Signaling-WebSocket, die Interceptoren (`WebConfig`) und die Fehlerbehandlung (`GlobalExceptionHandler`, `SpaErrorController`).

Zwei Klassen sorgen dafür, dass wachsende Wertelisten in bestehenden Datenbanken speicherbar bleiben.

- `EnumCheckConstraints` entfernt feste Wertelisten von Enum-Spalten, die Hibernate nicht aktualisieren würde. Neue Enum-Werte lassen sich dann in einer bestehenden Datenbank speichern.
- `OpenValueConverters` speichern die erweiterbaren Werttypen (siehe `OpenValue` unten) über ihren Namen.

![Package config](../../diagrams/backend-config.svg)

## events

Events des Kerns für Plugins und für den Kern selbst.

- `FreamEvent` (Plugin-API) ist die Basis. `CoreEvents` enthält die Events des Kerns, zum Beispiel `GameAdded`, `GameUpdated`, `ExecutorChanged`, `UserCreated`, `GameSessionEnded` oder `SaveArchiveCreated`. Events tragen IDs, keine Entities. Plugins senden sich über `PluginEvents` gegenseitig `PluginEvent`, der Kern setzt den Absender.
- `FreamEvents` veröffentlicht ein Event.
- `FreamEventDispatcher` liefert es nach dem Commit der Transaktion an jeden `FreamEventListener`. Events einer zurückgerollten Änderung kommen nie an. Jeder Listener läuft für sich, ein scheiternder Listener hält die anderen nicht auf.

![Package events](../../diagrams/backend-events.svg)

## permission

Rollen, Rechte und Limits. Die Regeln erklärt [Rollen und Rechte](../administration/roles-rights.md).

| Klasse | Aufgabe |
|---|---|
| `CorePermissions` | Die Rechte und Limits des Kerns mit ihren Standards. |
| `RoleEntity`, `RoleRepository` | Rollen mit Priorität, Grants und Limits. |
| `PermissionService` | Berechnet die wirksamen Rechte eines Nutzers, hält sie im Cache, beantwortet `has`, `limit` und `visible` (Spiele). |
| `RoleService` | Änderungen an Rollen und an den Rollen von Nutzern, mit den Regeln gegen Rechteausweitung. |
| `PermissionInterceptor` | Prüft `@RequiresPermission`. |
| `CurrentUser` | Statischer Helfer für Prüfungen im Code mit `has`, `require` und `isAdmin` |
| `RoleBootstrap` | Legt die Admin-Rolle und beim ersten Start die Rolle USER an. |
| `RoleController` | Endpunkte für Rollen und die Rechte von Nutzern. |

![Package permission](../../diagrams/backend-permission.svg)

## settings

Einstellungen werden deklariert, nicht von Hand angelegt. Ein `SettingsContributor` (Kern, Provider oder Plugin) liefert `SettingDefinition`s. Beim Start legt `SettingsInitializer` fehlende mit ihrem Standard an und aktualisiert Name, Kategorie und Standard bestehender. Der Wert, den ein Admin gesetzt hat, bleibt.

- `SettingValidator` prüft einen neuen Wert vor dem Speichern.
- `SettingUpdatedEvent` informiert andere Teile des Servers über eine Änderung.
- `SettingCategory` ist ein erweiterbarer Werttyp. Plugins ergänzen Kategorien mit dem Namen `plugin.<id>`.

![Package settings](../../diagrams/backend-settings.svg)

## system

`BackendVersion` liest die Version aus dem Maven-Build. `InfoController` veröffentlicht sie mit der Version der Plugin-API. `RestartController` löst den Neustart aus.

![Package system](../../diagrams/backend-system.svg)

## Erweiterbare Werte

Medienkategorien, Einstellungskategorien, Nachrichtentypen und API-Domains müssen sich durch Plugins erweitern lassen. Sie sind `OpenValue` Typen statt Java-Enums. Die Werte des Kerns sind Konstanten in Großbuchstaben. Plugins fügen Werte mit dem Namen `plugin.<id>.<name>` hinzu. Gespeichert wird der Name, ein neuer Wert braucht also keine Änderung der Datenbank.

<!-- page nav -->

---

[‹ Anfragen, Sicherheit und Fehler](request-flow.md) · [Inhalt](../README.md) · [Spieleverwaltung ›](game-management.md) · [English](../../en/backend/core-packages.md)
