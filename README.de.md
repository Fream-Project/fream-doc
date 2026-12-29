<div align="center">

# FREAM

**The Revolutionary Selfhosted Game Platform**

Verwalte DRM freie Spiele

[Repositories](https://github.com/Fream-Project) · [Dokumentation](de/README.md) · [English](README.md)

</div>

## Was ist Fream?

Mit Fream lassen sich die eigenen Spiele sammeln, verwalten und spielen. Der Fream Server läuft auf dem eigenen System und bildet ein vollständiges, offenes Spielesystem.

## Features

| Feature | Beschreibung |
|---|---|
| **Games** | Die ganze Sammlung in einer Bibliothek mit Covern, Details und Installation per Klick. |
| **Emulators** | Konsolensicherungen mit Emulatoren spielen, die Fream einrichtet und startet. |
| **Online Gaming** | Eine Lobby öffnen und mit Freunden über ein virtuelles Netzwerk spielen, als wäre man im selben Netzwerk. |
| **Savegame Synchro** | Spielstände werden zwischen den eigenen Geräten synchronisiert. |
| **Voice, Video and Play Together** | Mit Freunden sprechen, den Bildschirm teilen und über einen PC zusammen spielen. |
| **Remote Play** | Ein Spiel von einem eigenen Rechner auf jedes andere Gerät streamen. |
| **Linux Support** | Linux-Client mit Kompatibilitätsschichten für Emulatoren und Windows-Spiele. |

## Client

### Katalog

<img src="img/catalog.png" alt="Katalog" width="800">

Alle Spiele des Servers auf einen Blick, oben empfohlene Spiele, dazu Suche und Filter.

<img src="img/catalog_game.png" alt="Spielseite im Katalog" width="800">

Die Spielseite zeigt Screenshots, Beschreibung, Genres, Bewertung, Downloadgröße, etc.

### Bibliothek

<img src="img/library.png" alt="Bibliothek" width="800">

Die eigenen Spiele, mit Suche und Filtern.

<img src="img/library_game.png" alt="Spielseite in der Bibliothek" width="800">

Ein Spiel installieren, starten und verwalten, mit Import, Informationen und Kommentaren.

### Downloads

<img src="img/download.png" alt="Downloads" width="800">

Der laufende Download mit Netzwerk- und Festplattengeschwindigkeit, Warteschlange und abgeschlossene Downloads.

### Profil

<img src="img/profile_with_custom_background.png" alt="Profil mit eigenem Hintergrund" width="800">

Das eigene Profil mit konfigurierbarem Avatar und Hintergrund, letzten Aktivitäten, Kommentaren und Freunden.

### Chat

<img src="img/chat.png" alt="Chat" width="800">

Chats mit Freunden, mit Anhängen, Emojis und GIFs.

### Mehrspieler

<img src="img/multiplayer_lobby.png" alt="Mehrspieler-Lobby" width="800">

Ein virtuelles LAN zum gemeinsamen Spielen, mit Sprachchat und Bildschirmfreigabe.

## Dokumentation

Die Dokumentation ist in [Englisch](README.md) und [Deutsch](README.de.md) verfügbar. Das [Inhaltsverzeichnis](de/README.md) listet alle Inhalte der Dokumentation auf. Beispiele für Execution Plans liegen in [examples](examples/execution-plans/README.de.md).

## Mitmachen

Jeder kann helfen, Fream zu verbessern. Mit Code, Plugins, Übersetzungen, Dokumentation, Tests, Fehlermeldungen oder auch Tutorials. Der gesamte Quellcode liegt in den [Repositories auf GitHub](https://github.com/Fream-Project).

Am einfachsten lässt sich Fream mit einem Plugin erweitern. Plugins erweitern den Server, den Client oder beides und liegen in einem eigenen Repository, eines lässt sich also bauen, ohne den Kern anzufassen.

- [Überblick über Plugins](de/plugins/overview.md)
- [Das erste Plugin](de/plugins/getting-started.md)
- [Beispiel-Plugins als Vorlage](de/plugins/examples.md)

Mehr Informationen dazu stehen in der [Anleitung zum Mitmachen](de/project/contributing.md).

## Fehler melden

Jeder Teil von Fream hat ein eigenes Repository. Fehler werden als Issue im Repository des betroffenen Teils gemeldet. Bei Unsicherheit oder Fragen hilft der Bug Report Help Chat im Fream [Matrix Space](https://matrix.to/#/#fream:matrix.org).

| Teil | Issues |
|---|---|
| Server, Adminpanel und Plugin-Schnittstelle | [`fream-backend`](https://github.com/Fream-Project/fream-backend/issues) |
| Desktop-App, Downloads, Streaming und Mehrspieler | [`fream-client`](https://github.com/Fream-Project/fream-client/issues) |
| Steam-API-Emulator für Mehrspieler | [`fream-steam-emulator`](https://github.com/Fream-Project/fream-steam-emulator/issues) |
| Dokumentation | [`fream-doc`](https://github.com/Fream-Project/fream-doc/issues) |

## Spenden
#### Monero:
```text
4ASDsMQjfAtPuTWecnLPC4eNMHm6jH36rGsC7ovUbrFndfUjJGhNnGLZ8uX8HFjmZN8eNMVbbv9ZS2FuzYDw346J7QPX9q8
```
#### Bitcoin:
```text
bc1qc7x9dw5mqjlx7v5yvasm9f9zuwgfh84ufn9jen
```

## Lizenz

`CC BY-NC-SA 4.0`, siehe [LICENSE](LICENSE) und [NOTICE](NOTICE).
