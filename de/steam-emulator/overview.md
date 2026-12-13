# Fream Steam Emulator

Viele Windows-Spiele kommunizieren über die Steam-API mit dem Steam-Client, etwa für Spielernamen, Freunde, Lobbys und Einladungen. Da in Fream kein Steam-Client läuft, beantwortet der **Fream Steam Emulator** diese Aufrufe und verbindet die für das gemeinsame Spielen relevanten Funktionen mit Fream.

## Herkunft

Der Fream Steam Emulator ist ein **Fork von gbe_fork**, einem Open-Source-Emulator der Steam-API. gbe_fork stellt die emulierten Schnittstellen bereit, darunter Nutzer, Freunde, Matchmaking, Netzwerk und Statistiken. Fream übernimmt den Emulator weitgehend unverändert und ergänzt nur die Anbindung an Fream. Basis-Commit und Liste der Änderungen stehen in `fream-steam-emulator/fream/UPSTREAM`.

gbe_fork steht unter der **LGPL 3.0**, die auch für den Fream Steam Emulator gilt. Siehe [Lizenz](../project/license.md).

## Einsatz in Fream

| Funktion | Umsetzung |
|---|---|
| Name und ID des Spielers | Der Execution Plan schreibt den Fream-Nutzernamen und `{USER_NUMID}` in die Einstellungen des Emulators. Ein Nutzer hat auf allen Geräten dieselbe ID. |
| Mitspieler finden | Lobby-Mitglieder befinden sich im selben virtuellen LAN, in dem sich die Emulatoren gegenseitig finden. |
| Einladungen | Einladungen aus dem Spiel laufen über die Fream Game Bridge in den Fream-Chat, angenommene Einladungen zurück ins Spiel. |
| Profilbilder | Das Fream-Profilbild erscheint als Bild des Spielers im Spiel. |

## Einbindung

Der Emulator wird wie jede andere Runtime eingebunden, in der Regel zusammen mit einem Compatibility Layer.

1. `ON_GAME_START` kopiert den Emulator in den Spielordner und schreibt seine Einstellungen mit Name, ID, Avatar und den Adressen der Lobby-Mitglieder.
2. Der Plan setzt die Umgebungsvariable `FREAM_BRIDGE={FREAM_BRIDGE}`, über die sich der Emulator mit der Game Bridge des Clients verbindet.
3. Das Spiel startet und kommuniziert mit dem Emulator wie mit dem Steam-Client.

Die Ergänzungen des Forks beschreibt [Änderungen von Fream](changes.md), den Build [Bauen und nutzen](building.md).

<!-- page nav -->

---

[‹ Die Beispiel-Plugins](../plugins/examples.md) · [Inhalt](../README.md) · [Änderungen von Fream ›](changes.md) · [English](../../en/steam-emulator/overview.md)
