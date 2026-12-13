# Funktionen

Die einzelnen Bereiche sind in eigenen Kapiteln ausführlich beschrieben.

## Spiele und Bibliothek

| Funktion | Beschreibung |
|---|---|
| Bibliotheken | Ordner auf dem Server mit einem Unterordner pro Spiel. Jeder Spielordner enthält das mit `fream-packer.sh` in Chunks gepackte Spiel. Ein Scan erkennt neue und entfernte Ordner und lädt die Metadaten neuer Spiele. |
| Metadaten | Titel, Beschreibung, Jahr, Genres, Cover, Logo, Banner, Screenshots und Trailer stammen von Metadaten-Providern und lassen sich im Adminpanel anpassen. |
| Katalog und Bibliothek | Der Katalog zeigt alle Spiele, die ein Nutzer sehen darf. Spiele landen per Klick in der eigenen Bibliothek. Ohne das Recht für den Katalog ist nur die eigene Bibliothek sichtbar. |
| Tags | Tags gruppieren Spiele. Über die Rechteverwaltung lassen sich Spiele mit bestimmten Tags für einzelne Nutzer ausblenden. |
| Downloads | Parallele Downloads mit SHA256-Prüfung, Pausieren und Fortsetzen, automatischen Wiederholungen sowie Tempolimit und Thread-Anzahl, die sich im laufenden Betrieb ändern lassen. Spiele lassen sich ebenfalls aus einem lokalen Ordner importieren. |

## Spiele starten

| Funktion | Beschreibung |
|---|---|
| Executoren | Legen fest, wie ein Spiel startet, nativ oder über Runtimes wie einen Compatibility Layer oder einen Emulator. |
| Execution Plans | Schritte für Installation, Start, Lobby-Wechsel, Ende und Deinstallation. Platzhalter wie `{GAME_EXE}` oder `{PREFIX_PATH}` füllt der Client aus. |
| Runtimes | Werden einmal pro Gerät geladen und von allen Spielen gemeinsam genutzt. |
| Startoptionen | Argumente pro Spiel, mit `%command%` auch Umgebungsvariablen und Wrapper. |

## Cloud Saves

Spielstände werden pro Spielstand-Eintrag im Speicher des eigenen Servers versioniert. Einträge können als Ordner oder einzelne Datei definiert sein, zwischen Spielen geteilt werden oder nur zu einem Gerät gehören. Konflikte erkennt der Client vor dem Start und nach dem Ende einer Spielsession. Die Entscheidung, wie verfahren werden soll, trifft der Nutzer. Wie viele ältere Versionen erhalten bleiben, legt ein Limit pro Rolle fest.

## Social

> **Hinweis**
>
> Text- und Sprachchats sowie Videoübertragungen sind nicht Ende-zu-Ende verschlüsselt. Textchats laufen über den Server und werden dort gespeichert, die Verbindung zum Server ist nur mit HTTPS verschlüsselt. Sprach- und Videoübertragungen laufen unverschlüsselt Peer-to-Peer oder über den Server als Relay und werden nicht gespeichert.

Fream bietet Profile mit Bild, animiertem Rahmen, Hintergrund und Kartenhintergrund, dazu Freunde und Freundschaftsanfragen, Nutzersuche, Direkt- und Gruppenchats mit Anhängen und GIFs, Kommentare zu Spielen und Profilen sowie die Anzeige des gerade gespielten Spiels für Freunde.

## Multiplayer, Sprachchats und Remote Play

| Funktion | Beschreibung |
|---|---|
| Lobbys | Jedes Mitglied erhält eine Adresse in einem virtuellen LAN, sodass sich Spiele wie im lokalen Netz finden können. Die Clients verbinden sich Peer-to-Peer und weichen bei Bedarf auf ein Relay über den Server aus. |
| Sprache und Bildschirm | Sprachchats und Bildschirmübertragung innerhalb einer Lobby. Diese funktionieren ebenfalls über die P2P oder Relay-Verbindung. |
| Spieleinladungen | Mit dem Fream Steam Emulator öffnet eine Einladung im Spiel ein Fream-Fenster. Der Freund nimmt im Chat an und das Spiel tritt bei. |
| Remote Play | Ein Gerät führt das Spiel im Hintergrund aus und streamt Bild und Ton auf ein anderes Gerät. Controller, Tastatur und Maus werden zurückgeleitet. |

## Client

- Overlay im Spiel mit Fream-Seiten, Webbrowser, angehefteten Fenstern und Leistungswerten, standardmäßig über Shift+Tab oder die Guide-Taste am Controller (benötigt [Gamescope](https://github.com/ValveSoftware/gamescope))
- Controller-Navigation im gesamten Client und im Overlay
- Schnelles Anmelden zur Anmeldung von Geräten ohne Tastatur per Code
- Gerätebefehle, um bspw. einen Download oder ein Spiel für Remote Play auf einem anderen eigenen Gerät zu starten
- Oberfläche auf Deutsch und Englisch

## Administration

- Adminpanel für Bibliotheken, Spiele, Executoren, Runtimes, Nutzer, Rollen, Einstellungen, SSO und Plugins
- Rollen mit Rechten und Limits, persönliche Anpassungen pro Nutzer, Inhaltsrechte für Bibliotheken und Tags
- Anmeldung mit Name und Passwort, Schnelles Anmelden und OpenID Connect mit Gruppen-Zuordnungen

## Plugins

- Server-Plugins in Java für Endpunkte, Provider, Einstellungen, Rechte und eigene Datenbanktabellen
- Client-Teile in vier Stufen, von abgeschotteten Seiten bis zu eigenen nativen Programmen
- Signaturen, Repositorys mit Auto Update und Zustimmung der Nutzer zu jeder Version

<!-- page nav -->

---

[‹ Was ist Fream](what-is-fream.md) · [Inhalt](../README.md) · [Wie Fream funktioniert ›](how-it-works.md) · [English](../../en/introduction/features.md)
