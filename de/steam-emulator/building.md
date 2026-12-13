# Bauen und nutzen

## Download

Die [Releases von fream-steam-emulator](https://github.com/Fream-Project/fream-steam-emulator/releases) enthalten `fream-steam-emulator-<version>.zip` mit `steam_api.dll` (32-Bit-Spiele), `steam_api64.dll` (64-Bit-Spiele) und der Lizenz. Bauen ist nur für eigene Änderungen.

## Build

`fream-steam-emulator/fream/build.sh` baut den Emulator für Windows-Spiele unter Linux. Benötigt werden git, cmake, gcc und g++ sowie die MinGW Cross Compiler für 32 und 64 Bit mit C++ Unterstützung und statischer pthread Bibliothek.

```bash
cd fream-steam-emulator
fream/build.sh               # normaler Build
fream/build.sh --debug-log   # protokolliert jeden API-Aufruf
```

Beim ersten Lauf lädt das Skript die Quellen der Abhängigkeiten zu einem festen Commit und baut sie statisch für beide Architekturen. Folgende Läufe verwenden sie wieder.

| Datei | Verwendung |
|---|---|
| `out/steam_api.dll` | 32-Bit-Spiele |
| `out/steam_api64.dll` | 64-Bit-Spiele |

Beide Bibliotheken exportieren dieselben Funktionen wie das Original. Die Ordner `out/`, `.build/`, `proto_gen/` und `third-party/` sind nicht Teil des Repositorys.

## Einsatz in einem Executor

1. Das Zip aus dem Release oder die gebauten Bibliotheken als Runtime hochladen, zum Beispiel als Zip mit beiden Dateien.
2. Einen Executor mit einem Compatibility Layer und dieser Runtime anlegen.
3. Im Execution Plan die passende Bibliothek in `ON_GAME_START` in den Spielordner kopieren.
4. Die Einstellungen des Emulators mit `CREATE_TEXT_FILE` schreiben, mit Name (`{USERNAME}` mit passenden Text-Optionen), ID (`{USER_NUMID}`) und den Lobby-Mitgliedern als Broadcast-Ziele (`{LOBBY_LIST_IP_"\n"}`).
5. `{USER_AVATAR}` als Kontobild kopieren, sofern vorhanden, und das Bild in den Einstellungen aktivieren.
6. Die Umgebungsvariable `FREAM_BRIDGE={FREAM_BRIDGE}` setzen.
7. Einen Spielstand-Eintrag für den Datenordner des Emulators anlegen, damit dessen Spielstände synchronisiert werden.

Plan-Schritte laufen ohne Shell. Bedingungen wie "Bild nur kopieren, wenn vorhanden" werden deshalb mit `sh -c "..."` umgesetzt.

## Beim Installieren ersetzen

Ein Plugin, das Spiele installiert, kann die Bibliotheken gleich in ein Spiel setzen. Es ersetzt `steam_api.dll` und `steam_api64.dll` des installierten Spiels durch die der Emulator-Runtime und behält die Originale als `<name>.original`. Die Einstellungen des Emulators schreibt weiterhin der Execution Plan beim Start des Spiels.

## Funktionsprüfung

Nach dem Start eines Spiels aus Fream erscheint im Terminal des Clients eine Zeile dieser Form.

```
[GameBridge] game <id> connected (<emulator>, ...)
```

Fehlt sie, liegt im Spielordner nicht die Fream-Bibliothek oder der Plan setzt `FREAM_BRIDGE` nicht.

<!-- page nav -->

---

[‹ Änderungen von Fream](changes.md) · [Inhalt](../README.md) · [Lizenz ›](../project/license.md) · [English](../../en/steam-emulator/building.md)
