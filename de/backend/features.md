# Features

## features.multiplayer

Lobbys als virtuelle Netzwerke und das Signaling für alle Peer-to-Peer Verbindungen.

| Klasse | Aufgabe |
|---|---|
| `VirtualNetwork`, `VirtualNetworkMember` | Eine Lobby mit Host, Adressbereich und Mitgliedern mit Adresse und MAC. |
| `VirtualNetworkService` | Erstellen, beitreten, einladen, verlassen, löschen. Beitritte zur selben Lobby laufen nacheinander, damit nie zwei Spieler dieselbe Adresse bekommen. Leere Lobbys werden gelöscht. |
| `MultiplayerSettings` | Lobby-Subnetz, ignorierte Subnetze, STUN-Server, erzwungenes Relay. Mit Prüfung. |
| `Ipv4Subnet` | Liest und teilt Adressbereiche. |
| `SignalingWebSocketHandler` | Der WebSocket `/api/ws/signaling`. |
| `SignalingSessionManager` | Offene Signaling-Sitzungen nach Identität. |
| `SignalingAuthHandshakeInterceptor` | Prüft den Token beim Handshake. |
| `LobbyMembersChangedEvent`, `LobbySubnetChangedEvent` | Informieren verbundene Clients über Änderungen. |

### Signaling-Protokoll

Clients schicken `REGISTER`, `BYE`, `OFFER`, `ANSWER`, `ICE_CANDIDATE`, `RELAY_PACKET` und `BROADCAST_CHAT`. Der Server schickt zusätzlich `PEER_ONLINE`, `PEER_OFFLINE`, `MEMBERS_CHANGED` und `NETWORK_RECONFIGURED`.

Absender jeder Nachricht ist die Identität, mit der sich ihre Sitzung registriert hat, geprüft gegen den Token. Ein Feld `senderId`, das der Client schreibt, wird ignoriert. Nachrichten erreichen nur Sitzungen derselben Lobby oder Remote-Play-Sitzung. `RELAY_PACKET` trägt Daten, wenn keine direkte Verbindung klappt.

![Package features.multiplayer](../../diagrams/backend-features-multiplayer.svg)

## features.savegamesynchro

Cloud Saves auf der Serverseite. Den eigentlichen Abgleich macht der Client, der Server speichert Versionen.

| Klasse | Aufgabe |
|---|---|
| `SaveSlot` | Identität eines Archivs aus Bindung, Spiel, Share Key, Eintragsname und Gerät |
| `SaveGame`, `SaveGameEntity` | Eine Version eines Archivs, als Medium gespeichert. Tabelle `save_archive`. |
| `SaveGameService` | Upload, Liste, Wiederherstellen, Löschen, Verlaufslimit pro Rolle. Lehnt einen Upload ab, der eine andere Art hat als das Archiv. |
| `SaveGameController` | Die Endpunkte unter `/api/user/save-game`. |

![Package features.savegamesynchro](../../diagrams/backend-features-savegamesynchro.svg)

### features.savegamesynchro.entry

Die Spielstandeinträge von Spielen und Plans. `SaveConfigValidator` prüft Einträge und Pfad-Variablen, beim Speichern eines Spiels oder Plans auf Namen, Arten, erlaubte Platzhalter und Zyklen. `SavePlaceholders` listet die Platzhalter des Clients. Die Liste muss zum Client passen.

![Package features.savegamesynchro.entry](../../diagrams/backend-features-savegamesynchro-entry.svg)

## features.ytdownloader

Lädt Trailer Videos von Spielen mit yt-dlp von einer Videoplattform, wenn ein Admin sie hinzufügt. So liegen sie wie jedes andere Medium auf dem Server.

![Package features.ytdownloader](../../diagrams/backend-features-ytdownloader.svg)

<!-- page nav -->

---

[‹ Nutzer und Social](social-users.md) · [Inhalt](../README.md) · [Plugin-System ›](plugin-system.md) · [English](../../en/backend/features.md)
