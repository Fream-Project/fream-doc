# Platzhalter

Platzhalter sind Namen in geschweiften Klammern, die der Client unmittelbar vor der Ausführung eines Schritts ersetzt. Bleibt danach ein Platzhalter übrig, bricht der Schritt mit einem Fehler ab. Tippfehler führen so nicht zu unerwarteten Pfaden.

## Pfade des Spiels

| Platzhalter | Wert | Verfügbar |
|---|---|---|
| `{GAME_DIR}` | Ordner des installierten Spiels. | Spielphasen |
| `{GAME_EXE}` | Voller Pfad der Startdatei des Spiels (`execPath` des Spiels). | Spielphasen |
| `{EXE_DIR}` | Ordner der Startdatei. | Spielphasen |
| `{PREFIX_PATH}` | Prefix-Ordner des Spiels. Nur wenn `usesPrefix` an ist. | Spielphasen |
| `{HOME}` | Home-Ordner des Nutzers auf dem Gerät. | immer |

## Runtimes

| Platzhalter | Wert | Verfügbar |
|---|---|---|
| `{RUNTIME_PATH_n}` | Ordner der n ten Runtime des Executors, gezählt ab 0. | immer |
| `{DOWNLOADED_ENTITY_n}` | Die geladene Datei der Runtime n, mit ihrer eigenen Endung. | `ON_RUNTIME_INSTALL` |

`{RUNTIME_PATH}` ohne Nummer gibt es nicht. Bei mehreren Runtimes wäre er mehrdeutig, er gilt deshalb als unbekannt.

## Nutzer

| Platzhalter | Wert | Verfügbar |
|---|---|---|
| `{USER_ID}` | Die Fream-ID des Nutzers (UUID). | immer |
| `{USER_NUMID}` | Eine Zahl, abgeleitet aus der User ID. Nützlich, wo ein Programm eine numerische ID erwartet, zum Beispiel die Steam-ID im Fream Steam Emulator. Derselbe Nutzer bekommt auf jedem Gerät dieselbe Zahl. | immer |
| `{USERNAME}` | Der Name des Nutzers. Hat Text-Optionen, siehe unten. | immer |
| `{USER_AVATAR}` | Pfad des Profilbilds des Nutzers als Bilddatei. Die Datei fehlt, wenn der Nutzer kein Bild hat. Animierte Bilder werden zu ihrem ersten Bild. | `ON_GAME_START` |
| `{LAUNCH_OPTIONS}` | Die Argumente aus den Startoptionen des Nutzers. | `ON_GAME_START` |

## Lobby und Netzwerk

| Platzhalter | Wert | Verfügbar |
|---|---|---|
| `{VIRTUAL_IP}` | Eigene Adresse im virtuellen LAN. | mit einer Lobby verbunden |
| `{VIRTUAL_BROADCAST}` | Broadcast-Adresse des virtuellen LANs. | mit einer Lobby verbunden |
| `{LOBBY_NAME}` | Name der Lobby. Hat Text-Optionen. | in einer Lobby |
| `{LOBBY_HOST_IP}` | Virtuelle Adresse des Hosts der Lobby. | in einer Lobby |
| `{LOBBY_LIST_...}` | Eine Liste der Lobby-Mitglieder, siehe unten. | in einer Lobby |
| `{FREAM_BRIDGE}` | Adresse der Game Bridge für dieses Spiel, zum Beispiel für den Fream Steam Emulator. Sie wird als Umgebungsvariable `FREAM_BRIDGE={FREAM_BRIDGE}` gesetzt. | `ON_GAME_START` |

### Mitgliederlisten

`{LOBBY_LIST_...}` erzeugt eine Zeile pro Lobby-Mitglied aus den Feldern `IP`, `UUID`, `NUMID` und `NAME`. Bei einem Feld folgt nur der Trenner zwischen den Zeilen.

```
{LOBBY_LIST_IP_"\n"}
```

Bei mehreren Feldern folgen ein Trenner zwischen den Feldern und einer zwischen den Zeilen.

```
{LOBBY_LIST_NUMID_NAME_"="_"\n"}
```

Das ergibt Zeilen wie `123456789=alice`. Ein Programm, das eine Liste der anderen Spieler braucht, etwa eine Konfigurationsdatei eines Emulators, lässt sich so mit `CREATE_TEXT_FILE` versorgen.

## Text-Optionen

`{USERNAME}` und `{LOBBY_NAME}` lassen sich an die Anforderungen eines Programms anpassen.

```
{USERNAME_<min>_<max>_"<verboten>"_"<ersatz>"}
```

1. Jedes verbotene Zeichen wird durch `ersatz` ersetzt. Standard ist `_`, ein leerer Ersatz `""` entfernt das Zeichen.
2. Ein Text länger als `max` wird gekürzt. `0` heißt kein Maximum.
3. Ein Text kürzer als `min` wird aufgefüllt.

`verboten` entspricht einer Zeichenklasse eines regulären Ausdrucks ohne Klammern, also Bereichen wie `a-z`, einzelnen Zeichen und einem führenden `^` für "alles außer". `{USERNAME_1_10_"^a-zA-Z0-9 ._"}` behält zum Beispiel Buchstaben, Ziffern, Leerzeichen, Punkte und Unterstriche und kürzt nach zehn Zeichen.

## Eigene Platzhalter

Mit `pathVariables` definiert ein Plan eigene Platzhalter.

```json
"pathVariables": {
  "DATA": "{PREFIX_PATH}/data",
  "CONFIG": "{DATA}/config"
}
```

- Namen beginnen mit einem Großbuchstaben und nutzen `A-Z`, `0-9` und `_`.
- Sie dürfen eingebaute Platzhalter und einander nutzen, aber keine Zyklen bilden. Der Server prüft das beim Speichern.
- Eingebaute Namen lassen sich nicht neu belegen.
- Sie gelten in allen Schritten und in Spielstand-Einträgen.

## Erlaubt in Spielstand-Pfaden

Spielstand-Einträge akzeptieren nur `{GAME_DIR}`, `{EXE_DIR}`, `{PREFIX_PATH}`, `{HOME}`, `{USER_ID}` und eigene Pfad-Variablen. Lobby-Werte, `{GAME_EXE}`, Runtime-Pfade und Text-Optionen lehnt der Server ab, weil sie sich zwischen Sitzungen ändern.

<!-- page nav -->

---

[‹ Execution Plans](execution-plans.md) · [Inhalt](../README.md) · [Cloud Saves ›](save-games.md) · [English](../../en/administration/placeholders.md)
