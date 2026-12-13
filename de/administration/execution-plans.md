# Execution Plans

Ein Execution Plan gehört zu einem Executor und beschreibt die Schritte, die der Client bei Installation, Start und Ende eines Spiels ausführt. Alle Spiele des Executors verwenden denselben Plan, Platzhalter passen ihn an das jeweilige Spiel an.

## Aufbau

```json
{
  "usesPrefix": true,
  "environmentVariables": {
    "TOOL_DATA": "{PREFIX_PATH}/data"
  },
  "pathVariables": {
    "USER_HOME": "{PREFIX_PATH}/data/home"
  },
  "steps": [
    {"phase": "ON_RUNTIME_INSTALL", "type": "UNPACK_ARCHIVE", "commandOrPath": "{DOWNLOADED_ENTITY_0}"},
    {"phase": "ON_GAME_INSTALL", "type": "CREATE_DIRECTORY", "commandOrPath": "{PREFIX_PATH}/data"},
    {"phase": "ON_GAME_START", "type": "EXECUTE_COMMAND",
     "commandOrPath": "\"{RUNTIME_PATH_0}/run\" \"{GAME_EXE}\" {LAUNCH_OPTIONS}",
     "workingDirectory": "{EXE_DIR}"}
  ],
  "saveEntries": [
    {"name": "saves", "path": "{USER_HOME}/saves", "kind": "DIRECTORY", "binding": "GAME"}
  ],
  "saveEntriesMode": "MERGE"
}
```

| Feld | Bedeutung |
|---|---|
| `usesPrefix` | Mit `true` (Standard) legt der Client pro Spiel einen Prefix-Ordner an, verfügbar als `{PREFIX_PATH}`. Mit `false` entfällt der Ordner und `{PREFIX_PATH}` ist nicht definiert. |
| `environmentVariables` | Variablen für jeden Befehl des Plans. Werte dürfen Platzhalter enthalten. |
| `pathVariables` | Eigene Platzhalter, zum Beispiel ein Home-Ordner im Prefix. Sie dürfen einander und die eingebauten Platzhalter nutzen. |
| `steps` | Die Schritte, siehe unten. |
| `saveEntries` | Spielstand-Einträge des Plans, siehe [Cloud Saves](save-games.md). |
| `saveEntriesMode` | Bei `MERGE` (Standard) gelten die Einträge von Plan und Spiel, bei `REPLACE` nur die des Plans. |

Fehlende Felder oder `null` ersetzt der Server durch ihre Standardwerte. Variablen, Schritte und Spielstand-Einträge sind dann leer.

## Phasen

| Phase | Wann |
|---|---|
| `ON_RUNTIME_INSTALL` | Nachdem eine Runtime des Executors geladen wurde. |
| `ON_GAME_INSTALL` | Einmal nach der Installation des Spiels. Fehlte noch eine Runtime, stattdessen beim ersten Start. |
| `ON_GAME_START` | Bei jedem Start. Läuft, nachdem die Cloud Saves geladen wurden. |
| `ON_MULTIPLAYER_LOBBY_CHANGE` | Während das Spiel läuft, wenn der Nutzer eine Lobby betritt oder verlässt. |
| `ON_GAME_CLOSE` | Nachdem das Spiel beendet wurde. Die Cloud Saves werden nach diesen Schritten hochgeladen. |
| `ON_GAME_UNINSTALL` | Wenn das Spiel entfernt wird. |
| `ON_RUNTIME_UNINSTALL` | Wenn eine Runtime entfernt wird. |

## Schritttypen

| Typ | `commandOrPath` | Weitere Felder |
|---|---|---|
| `CREATE_DIRECTORY` | Anzulegender Ordner, mit Elternordnern. | |
| `DELETE_DIRECTORY` | Zu löschender Ordner. Fehlt er, passiert nichts. | |
| `CREATE_TEXT_FILE` | Zu schreibende Datei. Elternordner werden angelegt. | `content` mit dem Text, Platzhalter erlaubt |
| `UNPACK_ARCHIVE` | Zu entpackendes Archiv (`.tar`, `.tar.gz`, `.tar.xz`, `.zip`). Die Art wird am Inhalt erkannt, nicht an der Endung. | `workingDirectory` als Ziel, Standard ist der Runtime-Ordner des Archivs |
| `INSTALL_REDISTRIBUTABLE` | Setup-Datei oder Ordner mit Setup-Dateien (`.exe`, `.msi`), die nacheinander ausgeführt werden. Ein fehlender Pfad wird übersprungen, ein fehlschlagender Installer erzeugt nur eine Warnung. | |
| `EXECUTE_COMMAND` | Eine Befehlszeile. | `workingDirectory`, `background`. |

### Befehle

Befehle werden wie in einer Shell in Wörter zerlegt, Anführungszeichen und Backslashes werden berücksichtigt. Sie laufen jedoch **nicht** in einer Shell, Pipes, `&&` und `$VARIABLEN` stehen daher nicht zur Verfügung. Bei Bedarf wird eine Shell explizit aufgerufen.

```json
{"phase": "ON_GAME_START", "type": "EXECUTE_COMMAND",
 "commandOrPath": "sh -c \"[ -s '{USER_AVATAR}' ] && cp '{USER_AVATAR}' '{PREFIX_PATH}/avatar.png' || true\""}
```

Ein Exit Code ungleich 0 bricht die Phase ab. Der Client zeigt dann das Ende der Fehlerausgabe an.

### Der Startschritt

Als Spiel gilt der **letzte** zutreffende `EXECUTE_COMMAND` in `ON_GAME_START`, der nicht als `background` markiert ist. Der Client wartet auf diesen Prozess und wertet sein Ende als Ende des Spiels. Fehlt ein solcher Schritt, bricht der Start mit einer Fehlermeldung ab.

### Hintergrundbefehle

Mit `"background": true` startet ein `EXECUTE_COMMAND` in `ON_GAME_START` parallel zum Spiel, ohne dass der Client wartet, z. B. ein lokaler Server für das Spiel. Beim Ende des Spiels beendet Fream das Programm mit SIGTERM und nach zwei Sekunden mit SIGKILL. In anderen Phasen hat der Schalter keinen Effekt.

### Schritte abhängig von der Lobby

`runOn` macht die Ausführung eines Schritts von der Lobby abhängig, mit der der Nutzer gerade verbunden ist.

| `runOn` | Der Schritt läuft |
|---|---|
| `ALWAYS` (Standard) | immer |
| `IN_LOBBY` | in einer Lobby, als Host oder Gast |
| `NO_LOBBY` | außerhalb jeder Lobby |
| `LOBBY_HOST` | in einer Lobby, die der Nutzer erstellt hat |
| `LOBBY_GUEST` | in der Lobby eines anderen |

Damit kann ein Plan beim Host zusätzlich einen Server starten und bei Gästen einen Befehl zum Beitreten ausführen.

## Windows-Spiele mit umu

Ein Plan kann Proton direkt mit `proton run` starten. Proton nutzt dann die Bibliotheken des Systems, ein 32-Bit-Spiel braucht dafür 32-Bit-Bibliotheken wie FreeType auf dem Gerät. Startet der Plan Proton stattdessen über `umu-run`, läuft das Spiel in einer Container-Laufzeitumgebung, die diese Bibliotheken selbst mitbringt. Auf dem Gerät wird nur noch der 32-Bit-Grafiktreiber benötigt.

Der Executor verknüpft dafür zwei Runtimes, Proton als Runtime 0 und umu als Runtime 1. Als Runtime-Quelle für umu dient das Repository `Open-Wine-Components/umu-launcher`, dessen Release ein `.tar` Archiv enthält.

```json
{
  "environmentVariables": {
    "WINEPREFIX": "{PREFIX_PATH}",
    "PROTONPATH": "{RUNTIME_PATH_0}/GE-Proton10-6",
    "GAMEID": "umu-0",
    "STORE": "none",
    "UMU_FOLDERS_PATH": "{RUNTIME_PATH_1}/data"
  },
  "steps": [
    {"phase": "ON_RUNTIME_INSTALL", "type": "UNPACK_ARCHIVE", "commandOrPath": "{DOWNLOADED_ENTITY_0}"},
    {"phase": "ON_RUNTIME_INSTALL", "type": "UNPACK_ARCHIVE", "commandOrPath": "{DOWNLOADED_ENTITY_1}",
     "workingDirectory": "{RUNTIME_PATH_1}"},
    {"phase": "ON_GAME_INSTALL", "type": "CREATE_DIRECTORY", "commandOrPath": "{PREFIX_PATH}"},
    {"phase": "ON_GAME_INSTALL", "type": "EXECUTE_COMMAND",
     "commandOrPath": "\"{RUNTIME_PATH_1}/umu/umu-run\" cmd /c exit"},
    {"phase": "ON_GAME_START", "type": "EXECUTE_COMMAND",
     "commandOrPath": "\"{RUNTIME_PATH_1}/umu/umu-run\" \"{GAME_EXE}\" {LAUNCH_OPTIONS}",
     "workingDirectory": "{EXE_DIR}"}
  ]
}
```

| Variable | Bedeutung |
|---|---|
| `WINEPREFIX` | Der Prefix-Ordner selbst. umu legt darin `pfx` als Verweis auf den Ordner an, Pfade über `{PREFIX_PATH}/pfx` bleiben gültig. Prefixe, die zuvor mit `proton run` entstanden sind, funktionieren weiter. |
| `PROTONPATH` | Ordner der Proton-Version. |
| `GAMEID` | Mit `umu-0` setzt umu `SteamGameId=0`, sodass `PROTON_LOG=1` in den Startoptionen ein Log schreibt. |
| `UMU_FOLDERS_PATH` | Ablage der Laufzeitumgebung. Sie wird beim ersten Aufruf geladen, etwa 800 MB, und von allen Spielen des Nutzers gemeinsam verwendet. |

Der Schritt in `ON_GAME_INSTALL` legt den Prefix an und lädt dabei die Laufzeitumgebung, damit der erste Start nicht darauf warten muss. umu benötigt Python ab Version 3.10 auf dem Gerät.

## Startoptionen der Nutzer

Startoptionen setzen Nutzer im Client pro Spiel. Sie folgen dem von verbreiteten Launchern bekannten Format.

- Ohne `%command%` wird der gesamte Text als Argumente übergeben und steht als `{LAUNCH_OPTIONS}` bereit.
- Mit `%command%` definiert der Text davor Umgebungsvariablen (`NAME=wert` am Anfang) und Wrapper-Programme, der Text danach wird zu `{LAUNCH_OPTIONS}`.

```
TOOL_LOG=1 perf-wrapper %command% -fullscreen
```

In diesem Beispiel wird `TOOL_LOG=1` für das Spiel gesetzt, der Startbefehl läuft innerhalb von `perf-wrapper`, und `-fullscreen` wird an das Spiel übergeben.

## Beispiele

Beispielpläne liegen in [`examples/execution-plans`](../../examples/execution-plans/README.de.md), dort ist jeder Plan ausführlich erklärt.

So wird ein Beispielplan genutzt.

1. Die JSON-Datei herunterladen.
2. Unter **Runtimes** die Runtimes anlegen, die der Plan braucht.
3. Unter **Game Executors** einen neuen Executor anlegen und den Plan importieren.
4. Die Runtimes in der Reihenfolge verknüpfen, die das Feld `_comment` des Plans nennt. Die Nummer einer Runtime ist das `n` in `{RUNTIME_PATH_n}`.
5. Den Plan an die eigene Umgebung anpassen und den Executor mit den Spielen verknüpfen.

| Plan | Einsatz | Runtimes | Erklärung |
|---|---|---|---|
| [ge-proton-10-6.json](../../examples/execution-plans/ge-proton-10-6.json) | Windows-Spiele ohne Steam, gestartet über Proton | 0 `GE-Proton10-6` | [Proton](../../examples/execution-plans/README.de.md#proton) |
| [fream-steam-emulator-ge-proton-10-6.json](../../examples/execution-plans/fream-steam-emulator-ge-proton-10-6.json) | Windows-Spiele mit dem Fream Steam Emulator, gestartet über Proton | 0 `GE-Proton10-6` | [Fream Steam Emulator mit Proton](../../examples/execution-plans/README.de.md#fream-steam-emulator-mit-proton) |
| [fream-steam-emulator-umu-ge-proton-10-6.json](../../examples/execution-plans/fream-steam-emulator-umu-ge-proton-10-6.json) | Wie davor, gestartet über umu in einer Container-Runtime | 0 `GE-Proton10-6`, 1 `umu-launcher` | [Fream Steam Emulator mit umu](../../examples/execution-plans/README.de.md#fream-steam-emulator-mit-umu) |
| [melonds.json](../../examples/execution-plans/melonds.json) | Spiele des Emulators melonDS | 0 melonDS 1.1 | [melonDS](../../examples/execution-plans/README.de.md#melonds) |
| [ryujinx.json](../../examples/execution-plans/ryujinx.json) | Spiele des Emulators Ryujinx | 0 Ryujinx, 1 `prod.keys`, 2 Firmware | [Ryubing](../../examples/execution-plans/README.de.md#ryubing) |
| [azahar.json](../../examples/execution-plans/azahar.json) | Spiele des Emulators Azahar | 0 Azahar | [Azahar](../../examples/execution-plans/README.de.md#azahar) |

Schlüssel und Firmware stammen immer vom eigenen Gerät. Fream und die Beispielpläne umgehen keinen Kopierschutz.

## Fehler

Schlägt ein Schritt fehl, bricht der Client ab und meldet Phase, Nummer des Schritts, Feld und Ursache. Typische Ursachen sind

- ein unbekannter Platzhalter, mit Vorschlägen ähnlicher Namen
- `{PREFIX_PATH}` genutzt, obwohl `usesPrefix` aus ist
- ein Runtime-Index, den der Executor nicht hat
- ein Programm, das es nicht gibt, oder eine unvollständige Runtime
- ein Befehl, der gescheitert ist, mit dem Ende seiner Ausgabe
- ein Fehler im Dateisystem

Schlägt `ON_GAME_INSTALL` fehl, entfernt der Client den unvollständigen Prefix, sodass der nächste Versuch sauber beginnt. Das gilt beim Start wie bei der Installation. Nach einer fehlgeschlagenen Installation wiederholt der erste Start die Schritte und zeigt den Fehler mit Phase, Schritt und Ursache.

## Einen Plan testen

1. Den Plan im Adminpanel ändern.
2. Im Client unter **Einstellungen > Executor Manager** den Plan neu laden.
3. Das Spiel starten. Das Client-Log protokolliert jeden Schritt mit `[ExecutionRunner]`.

Für Versuche lässt sich ein Plan auch lokal im Client ändern. Lokale Änderungen werden nicht an den Server übertragen.

<!-- page nav -->

---

[‹ Runtimes](runtimes.md) · [Inhalt](../README.md) · [Platzhalter ›](placeholders.md) · [English](../../en/administration/execution-plans.md)
