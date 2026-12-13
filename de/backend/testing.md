# Tests

Alle Tests des Backends laufen über Maven.

```bash
cd fream-backend
./mvnw test
```

Einzelne Module oder Testklassen lassen sich gezielt ausführen.

```bash
./mvnw test -pl fream-server -am -Dtest=PermissionResolutionTest -Dsurefire.failIfNoSpecifiedTests=false
```

## Was getestet wird

| Bereich | Beispiele |
|---|---|
| Plugin-API | Versionen und Bereiche, Manifeste, Signaturen, Deskriptoren, Werttypen. Reine Unit-Tests. |
| Controller | Jeder Endpunkt über MockMvc mit echtem Spring-Context, einschließlich der erwarteten Statuscodes. |
| Rechte | `PermissionResolutionTest` (wie Rechte entstehen), `RoleServiceEscalationTest` (Regeln gegen Rechteausweitung), `PermissionHttpTest` (gesperrte Nutzer mit gültigem Token), `EndpointProtectionTest` (kein Endpunkt ohne Schutz). |
| Architektur | `ServiceContractTest` stellt sicher, dass jedes Service-Interface der Plugin-API genau eine Implementierung hat. `ForeignObjectsTest` prüft, dass Services fremde Objekte ablehnen. |
| Plugin-System | Prüfungen, Code-Regeln, Registry, Launcher, Repositorys, Löschen von Daten, Client-Teile, ein Ende-zu-Ende-Test mit einer echten Plugin-Jar. `ExamplePluginJarTest` lädt die Vorlage `fream-example-plugin` signiert auf einen echten Server und prüft jeden ihrer Bausteine über HTTP. Die Beispiel-Module werden deshalb vor dem Server gebaut. Der Build installiert außerdem die Klassen des Servers (Classifier `classes`) und seine Testhelfer (`test-jar`, mit `TestLogin`, `PluginJars` und `PluginJarBuilder`), damit Plugin-Repositorys in ihren eigenen Tests einen echten Server mit ihrem Plugin starten können. |
| Social und Multiplayer | Lobbys mit vielen Spielern gleichzeitig, Chats, Freunde, Kommentare, Geräte. |
| Spielstände | Prüfung von Einträgen und Pfad-Variablen, Upload, Wiederherstellen, Konflikte der Art. |

## Test-Plugins

Der Ordner `fream-server/src/test/java/org/fream/plugins/` enthält kleine Plugins, die absichtlich gegen Regeln verstoßen, etwa durch zyklische Abhängigkeiten, Fehler beim Start, Endpunkte außerhalb des eigenen Pfads, Klassen in Kern-Packages oder eine zu neue API. Die Registry-Tests prüfen, dass jedes mit dem richtigen Grund abgelehnt wird.

## Helfer

| Helfer | Nutzung |
|---|---|
| `@WithDefaultUser` | Ein angemeldeter normaler Nutzer mit den Rechten, die die Rolle USER standardmäßig gibt. Ein Test hält ihn mit `CorePermissions` im Gleichschritt. |
| `TestLogin.newUser(context)` | Ein echter Nutzer mit echtem Token, für Tests gegen den laufenden Server. |
| `TestPriorities` | Freie Rollenprioritäten. Die Priorität ist eindeutig und alle Tests teilen eine Datenbank, deshalb vergibt `block()` jedem Test einen eigenen Bereich von 100 Werten und `freeAbove` und `freeBelow` den nächsten freien Wert neben einer Rolle. |

## Tests, die zusätzliche Daten brauchen

`PlanTemplatesTest` prüft Execution Plans aus einem Ordner außerhalb des Backend-Repositorys mit denselben Prüfungen wie beim Speichern eines Plans. Er wird übersprungen, wenn `FREAM_TEST_PLAN_DIR` nicht gesetzt ist, und erscheint dann im Build als übersprungener Test. Für die Beispielpläne aus `fream-doc` in `fream-backend` ausführen.

```bash
FREAM_TEST_PLAN_DIR=$PWD/../fream-doc/examples/execution-plans ./mvnw test -pl fream-server -Dtest=PlanTemplatesTest -Dsurefire.failIfNoSpecifiedTests=false
```

<!-- page nav -->

---

[‹ Klassendiagramme](diagrams.md) · [Inhalt](../README.md) · [Aufbau ›](../client/overview.md) · [English](../../en/backend/testing.md)
