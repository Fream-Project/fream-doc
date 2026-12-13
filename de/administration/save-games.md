# Cloud Saves

Fream speichert Spielstände auf dem eigenen Server. Jeder Ort auf dem Gerät, dessen Inhalt abgeglichen werden soll, ist ein **Spielstand-Eintrag**. Pro Eintrag gibt es ein eigenes Archiv in der Cloud mit eigenen Versionen und eigener Konfliktprüfung.

## Spielstand-Einträge

Einträge lassen sich sowohl am Spiel als auch im Execution Plan des Executors definieren.

| Feld | Bedeutung |
|---|---|
| `name` | Kurzer Name aus `a-z`, `0-9`, `_` und `-`, bis 40 Zeichen. Einträge werden über den Namen zugeordnet. |
| `path` | Ort auf dem Gerät. Muss mit einem Platzhalter beginnen, `..` ist nicht erlaubt. |
| `kind` | `DIRECTORY` für einen Ordner, `FILE` für eine einzelne Datei |
| `binding` | Legt fest, wer das Archiv teilt, siehe unten |
| `shareKey` | Gruppenname für `GROUP` und `GLOBAL` |
| `perDevice` | Mit `true` hat jedes Gerät ein eigenes Archiv, etwa für Controller-Einstellungen. |

Eintrag an einem Spiel

```json
[
  {"name": "saves", "path": "{GAME_DIR}/save", "kind": "DIRECTORY", "binding": "GAME"}
]
```

Einträge in einem Plan für einen Emulator, der alle Spielstände an einem Ort ablegt

```json
"saveEntries": [
  {"name": "saves", "path": "{PREFIX_PATH}/user/save", "kind": "DIRECTORY", "binding": "GROUP", "shareKey": "emu"},
  {"name": "config", "path": "{PREFIX_PATH}/config.ini", "kind": "FILE", "binding": "GLOBAL", "shareKey": "emu", "perDevice": true}
],
"saveEntriesMode": "REPLACE"
```

## Bindungen

| Bindung | Ein Archiv pro |
|---|---|
| `GAME` | Spiel und Eintragsname, gemeinsam für alle Executoren des Spiels |
| `GROUP` | Spiel, Share Key und Eintragsname. Ohne Share Key dient die Executor-ID als Schlüssel. |
| `GLOBAL` | Share Key und Eintragsname über alle Spiele hinweg, nur in Plans |

Mit `perDevice` wird zusätzlich die Geräte-ID Teil der Identität.

## Einträge von Plan und Spiel

`saveEntriesMode` im Plan legt fest, wie die Einträge kombiniert werden. Bei `MERGE` (Standard) gelten beide Listen, ein Plan-Eintrag mit gleichem Namen ersetzt den Eintrag des Spiels. Bei `REPLACE` gelten nur die Einträge des Plans, was sich für Emulatoren mit zentralem Spielstandordner eignet. Ohne gewählten Executor gelten nur die Einträge des Spiels.

## Zeitpunkte des Abgleichs

1. **Vor dem Start**, nach `ON_GAME_INSTALL` und vor den Schritten von `ON_GAME_START`. Neuere Versionen aus der Cloud werden heruntergeladen.
2. **Nach dem Ende**, nach `ON_GAME_CLOSE`. Geänderte lokale Stände werden hochgeladen.
3. **Manuell** über die Spielseite.

## Konflikte

Ein Konflikt liegt vor, wenn sich seit dem letzten Abgleich sowohl der lokale Stand als auch die Cloud geändert haben. Vor dem Start fragt der Client pro Eintrag nach der gewünschten Lösung.

| Auswahl | Wirkung |
|---|---|
| Lokal | Der lokale Stand bleibt und wird später hochgeladen. |
| Cloud | Der Stand aus der Cloud wird übernommen. |
| Überspringen | Das Spiel startet ohne Entscheidung. Nach dem Ende wird nichts hochgeladen, der Konflikt bleibt markiert. |

Bei Remote Play leitet der Host die Frage an den Zuschauer weiter. Bleibt eine Antwort zwei Minuten aus, wird übersprungen. Ist der Server nicht erreichbar, startet das Spiel trotzdem.

## Versionen

Jeder Upload erzeugt eine neue Version. Wie viele ältere Versionen pro Archiv erhalten bleiben, legt das Limit `savegame.history` fest (Standard 5). Auf der Spielseite lassen sich ältere Versionen wiederherstellen, Versionen löschen, bei Einträgen pro Gerät die Version eines anderen Geräts übernehmen und Archive nicht mehr genutzter Einträge entfernen.

## Sicherheit

Der Client schreibt nur innerhalb von Spielordner, Prefix oder Home-Ordner und nie direkt in deren Wurzel. Einträge dürfen nicht ineinander liegen. Downloads werden zunächst neben das Ziel entpackt und erst danach verschoben, sodass ein fehlerhafter Download die vorhandenen Daten nicht beschädigt.

<!-- page nav -->

---

[‹ Platzhalter](placeholders.md) · [Inhalt](../README.md) · [Nutzer und Registrierung ›](users.md) · [English](../../en/administration/save-games.md)
