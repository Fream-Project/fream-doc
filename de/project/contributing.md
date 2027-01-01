# Mitarbeiten und Doku

## Dokumentation als Teil jeder Änderung

**Jede Änderung an Fream muss die Dokumentation in derselben Änderung aktualisieren.** Das gilt für neue Endpunkte, Einstellungen, Rechte und Plugin-Funktionen ebenso wie für geänderte Platzhalter oder Oberflächen. Die betroffenen Seiten im Repository `fream-doc` werden dabei auf Englisch und Deutsch angepasst.

Der Build erzeugt die Teile der Dokumentation, die aus dem Code stammen.

```bash
python3 tools/build.py
```

Er erzeugt die Diagramme, die API Reference, die Inhaltsverzeichnisse und die Zeile am Ende jeder Seite. Er schlägt fehl, wenn ein Endpunkt im Code keinen Text in `tools/api/endpoints.txt` hat, ein Text zu einem Endpunkt gehört, den es nicht mehr gibt, oder ein Body Beispiel kein gültiges JSON ist. Erzeugte Dateien werden nie von Hand bearbeitet.

## Aufbau des Repositorys

Die Dokumentation ist reines Markdown. `README.md` (Englisch) und `README.de.md` (Deutsch) sind die Startseite, `en/README.md` und `de/README.md` die Inhaltsverzeichnisse.

| Pfad | Inhalt |
|---|---|
| `en/`, `de/` | Die Seiten, gleiche Dateinamen in beiden Sprachen. Die Zeile am Ende jeder Seite mit Inhalt, vorheriger und nächster Seite und der anderen Sprache wird erzeugt. |
| `en/api/`, `de/api/` | API Reference, eine Seite pro Gruppe. Erzeugt. |
| `diagrams/` | SVG-Diagramme und ihr Index. Erzeugt. |
| `examples/` | Beispiele für Execution Plans mit Erklärung. |
| `tools/nav.json` | Abschnitte und Seiten mit ihren Titeln in beiden Sprachen, die Quelle der Inhaltsverzeichnisse |
| `tools/api/endpoints.txt` | Texte der API Reference. |
| `tools/api/endpoints.generated.json` | Aus dem Code gelesene Endpunkte. Erzeugt. |
| `tools/` | `build.py`, `gen_uml.py` (Klassendiagramme), `gen_figures.py` (Übersichtsgrafiken), `extract_api.py` (Endpunkte). |

Die Seiten nutzen das Markdown von GitHub. Links zwischen Seiten sind relative Pfade zur Markdown-Datei, zum Beispiel `[Rollen](../administration/roles-rights.md)`. Hinweise sind Zitatblöcke, die mit einem fett gesetzten Wort wie **Hinweis**, **Tipp**, **Warnung** oder **Achtung** beginnen.

## Regeln für Code

- Jeder sichtbare Text des Clients steht in den Dateien unter `fream-client/src/lib/i18n`.
- Client-Änderungen funktionieren auf jedem Linux-Gerät. Keine Sonderwege für einzelne Geräte.
- Ein Problem erst als Issue erstellen, dann nachstellen und den Code fixen.
- Während der Entwicklung keine Kompatibilitätsschichten für alte Namen oder Formate. Sauber umbenennen und auf neue Versionsstandards aktualisieren. Ausnahme ist die Datenbank, siehe unten.
- Test Oriented Development. Mit jeder Code-Erweiterung Tests schreiben, die die zusätzliche Änderung testen.

## Änderungen an der Datenbank

Ab 0.8 wird jede Datenbank einer älteren Fream-Version beim Start des Servers aktualisiert. Alle Änderungen am Datenbankschema finden in den Flyway-Migrationen des Kerns statt:

```
fream-backend/fream-server/src/main/resources/db/migration/h2/
fream-backend/fream-server/src/main/resources/db/migration/postgresql/
```

- Jede Änderung an Entities, Tabellen, Spalten, Indizes oder gespeicherten Daten, bspw. eine umbenannte oder entfernte Einstellung, braucht eine neue Migration `V<n>__fream_<version>_<was>.sql` mit der nächsten Nummer.
- Veröffentlichte Migrationen werden nie geändert, auch nicht zum Korrigieren. Eine Korrektur ist eine neue Migration!
- `V1__fream_0_7_0.sql` ist das Schema von 0.7.0. Datenbanken von 0.7 ohne Migrationshistorie werden als V1 markiert und bekommen nur die späteren Migrationen.
- Die DDL einer geänderten Entity lässt sich von Hibernate erzeugen. Den Server einmal mit `jakarta.persistence.schema-generation.scripts.action=create` auf einer leeren Datenbank starten und die betroffenen Zeilen übernehmen.
- Plugins halten ihre Tabellen im eigenen Schema mit eigenen Migrationen unter `db/plugin/<id>/`, siehe [Server-Plugins](../plugins/server-plugins.md).

## Tests, bevor eine Änderung fertig ist

```bash
(cd fream-backend && ./mvnw test)
(cd fream-client/src-tauri && cargo test --lib)
(cd fream-client && npm run check)
(cd fream-doc && python3 tools/build.py)
```

<!-- page nav -->

---

[‹ Nutzung von KI](ai-usage.md) · [Inhalt](../README.md) · [English](../../en/project/contributing.md)
