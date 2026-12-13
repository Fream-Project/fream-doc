# Was ist Fream

Fream ist eine selbst gehostete Plattform für die eigene Spielesammlung. Der Fream Server läuft auf einem eigenen Rechner oder Server und verwaltet die eigenen Spiele, die Nutzeraccounts und Daten. Der Fream Client läuft auf den Linux-Geräten der Spieler. Er zeigt die Spiele an, lädt sie herunter, gleicht Spielstände ab und startet sie mit den passenden Werkzeugen.

Darüber hinaus bietet Fream viele Funktionen auf dem eigenen Server.

- Katalog und Bibliothek mit Covern, Trailern und Beschreibungen
- Downloads in Chunks mit Pausieren und Fortsetzen
- Startkonfigurationen für native Spiele, Compatibility Layer und Emulatoren
- Cloud Saves mit Versionen und Konfliktbehandlung
- Freunde, Profile, Chat, Kommentare und Sprachchats
- Multiplayer-Lobbys, die die Spieler in einem virtuellen LAN verbinden
- Remote Play zwischen Geräten
- ein Overlay im Spiel
- Plugins für Server und Client

## Komponenten

| Komponente | Beschreibung |
|---|---|
| Fream Server | Verwaltet Spiele, Nutzer und Daten und stellt die REST API und das Adminpanel bereit. Java mit Spring Boot. |
| Adminpanel | Weboberfläche des Servers für Bibliotheken, Executoren, Runtimes, Nutzer, Rollen, Einstellungen und Plugins. |
| Fream Client | Desktopanwendung für Linux auf Basis von Tauri. Der Kern ist in Rust geschrieben, die Oberfläche in SvelteKit. |
| Fream Steam Emulator | Angepasster Build eines Open-Source-Emulators der Steam-API. Verbindet Spiele, die Steam erwarten, mit Fream, zum Beispiel für Einladungen. |
| Plugins | Erweiterungen für Server und Client, etwa zusätzliche Endpunkte, Provider, Seiten oder Themes. |

> **Hinweis**
>
> Fream befindet sich in aktiver Entwicklung. Diese Dokumentation beschreibt Version 0.7.0.

## Weiterlesen

- [Funktionen](features.md) gibt einen vollständigen Überblick.
- [Wie Fream funktioniert](how-it-works.md) beschreibt Spiele, Executoren, Runtimes und Execution Plans.
- [Quick Start](../quick-start.md) führt durch die erste Einrichtung.

<!-- page nav -->

---

[Inhalt](../README.md) · [Funktionen ›](features.md) · [English](../../en/introduction/what-is-fream.md)
