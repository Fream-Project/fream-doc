# Änderungen von Fream

Gegenüber gbe_fork enthält der Fream Steam Emulator die folgenden Änderungen. Der übrige Code entspricht dem Original.

## Client der Game Bridge

Die neuen Dateien `dll/fream_bridge.cpp` und `dll/dll/fream_bridge.h` verbinden den Emulator mit der Game Bridge des Fream Clients.

- Die Anbindung ist nur aktiv, wenn die Umgebung des Spiels `FREAM_BRIDGE=<host>:<port>/<Spiel ID>` enthält. Andernfalls verhält sich der Emulator wie gbe_fork.
- Die Verbindung läuft per TCP mit Protokollversion 1 und einem JSON-Objekt pro Zeile.
- `hello` meldet Protokollversion, Spiel-ID, Emulator, eigene ID und Fähigkeiten.
- `session` meldet beim Öffnen oder Verlassen einer Lobby den aktuellen Join Token.
- `join` von Fream wird im Callback-Thread des Spiels an das Spiel weitergegeben.

Der Join Token ist ein JSON-Objekt mit Lobby-ID und Connect String des Spiels. Fream wertet ihn nicht aus und überträgt ihn nur vom einladenden zum eingeladenen Emulator.

## Einladungen

Die Änderungen betreffen `dll/steam_friends.cpp` und `dll/steam_matchmaking.cpp`.

| Situation | gbe_fork | Fream-Build |
|---|---|---|
| Spiel öffnet den Einladedialog | Overlay des Emulators oder automatischer Versand | Sendet `invite_dialog`, Fream öffnet ein Fenster mit den Lobby-Mitgliedern. |
| Spiel lädt einen Spieler ein | Einladung im Netz der Emulatoren | Sendet zusätzlich `invite_sent`, Fream stellt die Einladung im Chat zu. |
| Einladung trifft ein | Sofortiger Beitritt | Sendet `invite_received`, Fream fragt den Spieler und sendet bei Annahme `join`. |
| Fream sendet `join` | | Das Spiel erhält den passenden Join Callback, mit Connect String als Rich-Presence-Beitritt, sonst als Lobby-Beitritt. |

## Freunde

Neue Freunde meldet der Emulator mit den Kennzeichen für Name und "online gekommen", da manche Spiele Freunde nur bei diesem Ereignis aufnehmen. Freunde, die die Sitzung verlassen, werden als "offline gegangen" gemeldet.

## Profilbilder

Enthält eine Freundesnachricht ein Bild, legt der Emulator zuerst das Bild ab und meldet anschließend neben Name und Status das Kennzeichen für einen geänderten Avatar. Spiele, die Bilder nur bei diesem Kennzeichen neu laden, zeigen so das Fream-Profilbild. Der Client stellt das Bild über `{USER_AVATAR}` bereit, der Plan kopiert es in den Einstellungsordner des Emulators.

## MinGW-Kompatibilität

Der Fream-Build entsteht unter Linux mit MinGW statt MSVC. Zwei Unterschiede in der binären Schnittstelle führten bei 32-Bit-Spielen mit C++ Interfaces zu Abstürzen. Beide sind nur für MinGW-Builds korrigiert, MSVC Builds bleiben unverändert.

1. **Rückgabe von Strukturen.** MSVC gibt jede Struktur aus einer Memberfunktion über einen versteckten Zeiger nach `this` zurück, GCC kleine Strukturen in Registern. Die SDK-Header verwenden dafür das Makro `STEAM_STRUCT_RETURN_VIRTUAL` mit passenden Überladungen, interne Aufrufe `STEAM_STRUCT_RETURN_CALL`.
2. **Reihenfolge überladener Methoden in der vtable.** MSVC gruppiert überladene virtuelle Methoden an der Position der ersten und in umgekehrter Deklarationsreihenfolge. Das Skript `fream/msvc_overload_order.py` bringt die SDK-Header für MinGW in diese Reihenfolge und deckt 79 Gruppen ab.

## Build

`fream/build.sh` baut den Emulator ausschließlich mit Werkzeugen des Systems, siehe [Bauen und nutzen](building.md). Mit `--debug-log` protokolliert der Emulator jeden API-Aufruf in einer Datei neben der Bibliothek, was bei der Analyse der Probleme oben geholfen hat.

<!-- page nav -->

---

[‹ Überblick](overview.md) · [Inhalt](../README.md) · [Bauen und nutzen ›](building.md) · [English](../../en/steam-emulator/changes.md)
