# Wie Fream funktioniert

![Komponenten von Fream und ihre Verbindungen](../../diagrams/overview-architecture.svg)

## Server und Clients

Der **Server** ist die zentrale Instanz. Er verwaltet Spiele, Nutzer und Rechte, die Datenbank, die Mediendateien und die Spielordner. Alle Funktionen stehen über eine REST API unter `/api` bereit, die sowohl das Adminpanel als auch die Clients verwenden.

Der **Client** läuft auf dem Gerät des Spielers und ist jeweils mit einem Server verbunden. Server und Konto lassen sich wechseln. Alle Daten des Clients liegen in einem frei wählbaren Speicherordner, getrennt nach Server und Nutzer.

> **Hinweis**
>
> Der Client ist nur für Linux verfügbar. Der Quellcode von Fream ist Source Available. Fream unterstützt freie Software, weswegen Clients für proprietäre Betriebssysteme aktuell nicht geplant sind. Linux-basierte Betriebssysteme sind die freie Alternative. Sie sind unabhängig entwickelt, kostenlos und unter der Kontrolle ihrer Nutzenden. Clients von Drittanbietern für andere Betriebssysteme sind möglich, müssen aber die REST API des Servers verwenden. Siehe [Die API nutzen](../administration/api.md).

## Spiele

Ein **Spiel** ist ein Ordner in einer Bibliothek auf dem Server. Der Ordner enthält das Spiel in Chunks und ein Manifest mit Prüfsummen. Beides kann mit dem Skript `fream-packer.sh` erzeugt werden. Der Client lädt die Chunks, prüft sie und setzt das Spiel beim Entpacken wieder zusammen.

Der **Katalog** umfasst alle Spiele, die ein Nutzer sehen darf. Die **Bibliothek** eines Nutzers enthält die Spiele, die er hinzugefügt hat. Nur Spiele aus der Bibliothek lassen sich herunterladen und starten.

## Executoren und Runtimes

Wie ein Spiel gestartet wird, legt der **Executor** fest. Er besteht aus drei Teilen.

| Teil | Beschreibung |
|---|---|
| Operator | Nativ oder mit Runtimes. |
| Runtimes | Benötigte Werkzeuge in fester Reihenfolge, etwa ein Compatibility Layer, ein Emulator oder Dateien, bspw. eine Firmware. |
| Execution Plan | Die Schritte, die der Client ausführt. |

Eine **Runtime** ist eine Datei auf dem Server, entweder ein Release aus einer Quelle oder ein Upload. Clients laden jede Runtime einmal und nutzen sie für alle Spiele.

Jedes Spiel ist mit einem oder mehreren Executoren verknüpft. Bei mehreren kann der Nutzer jederzeit einen auswählen, solange er mit dem Betriebssystem kompatibel ist. Automatisch wählt der Client einen Executor, dessen Runtimes bereits installiert sind, sonst den ersten kompatiblen.

## Execution Plans

Ein Execution Plan ist eine Liste von Schritten, die jeweils einer **Phase** zugeordnet sind.

| Phase | Zeitpunkt |
|---|---|
| `ON_RUNTIME_INSTALL` | nach dem Download einer Runtime |
| `ON_GAME_INSTALL` | einmalig nach der Installation eines Spiels |
| `ON_GAME_START` | bei jedem Start, der letzte Befehl startet das Spiel |
| `ON_MULTIPLAYER_LOBBY_CHANGE` | beim Betreten oder Verlassen einer Lobby während das Spiel läuft |
| `ON_GAME_CLOSE` | nach dem Beenden des Spiels |
| `ON_GAME_UNINSTALL` | beim Entfernen des Spiels |
| `ON_RUNTIME_UNINSTALL` | beim Entfernen einer Runtime |

Schritte legen Ordner an, schreiben Dateien, entpacken Archive, installieren Redistributables oder führen Befehle aus. **Platzhalter** wie `{GAME_DIR}`, `{PREFIX_PATH}` oder `{RUNTIME_PATH_0}` ersetzt der Client unmittelbar vor der Ausführung. Details stehen unter [Execution Plans](../administration/execution-plans.md).

## Rechte

Jeder Nutzer hat eine oder mehrere **Rollen**, die **Rechte** erlauben oder verbieten und **Limits** setzen. Nutzerspezifische Anpassungen gehen allen Rollen vor, Inhaltsrechte steuern die Sichtbarkeit von Bibliotheken und Tags. Der Server prüft die Rechte bei jeder Anfrage, die Clients blenden nicht erlaubte Funktionen aus. Siehe [Rollen und Rechte](../administration/roles-rights.md).

## Peer-to-Peer

Multiplayer, Sprachchats und Remote Play laufen direkt zwischen den Clients. Der Server vermittelt die Verbindungen über einen WebSocket und leitet Pakete nur dann weiter, wenn keine direkte Verbindung zustande kommt.

## Plugins

Plugins können sowohl den Server als auch den Client erweitern. Ein Server-Plugin ist eine Java-Jar, die der Server beim Start lädt. Ein Client-Teil besteht aus Webseiten, Styles oder Skripten, die der Client herunterlädt und ausführt. Signaturen und die Zustimmung der Nutzer können vor unerwünschtem Code schützen. Siehe [Was Plugins können](../plugins/overview.md).

<!-- page nav -->

---

[‹ Funktionen](features.md) · [Inhalt](../README.md) · [Begriffe ›](glossary.md) · [English](../../en/introduction/how-it-works.md)
