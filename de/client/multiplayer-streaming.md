# Multiplayer, Calls und Remote Play

Multiplayer, Sprachchats und Remote Play nutzen dieselbe Peer-to-Peer Schicht in `multiplayer/connection.rs`.

## Verbindungsschicht

| Funktion | Beschreibung |
|---|---|
| STUN | Ermittelt öffentliche Adresse und Port über die STUN-Server aus den Server-Einstellungen |
| Signaling | Meldet sich am WebSocket `/api/ws/signaling` an und tauscht Angebote, Antworten und Kandidaten mit anderen Clients aus |
| Hole Punching | Hält UDP-Verbindungen mit kleinen Keepalive-Paketen offen |
| Relay | Leitet Pakete als `RELAY_PACKET` über den Server, wenn keine direkte Verbindung möglich ist |
| Kandidaten | Adressen aus dem Lobby-Subnetz und aus ignorierten Subnetzen werden nie angeboten (`net_config.rs`) |

## Virtuelles LAN

`virtual_lan.rs` (`MultiplayerManager`) legt das TAP-Gerät `fream0` mit der Adresse des Lobby-Mitglieds an. Da hierfür einmalig root Rechte nötig sind, fragt der Client über `pkexec` nach. Ethernet-Frames aus `fream0` gehen an den Peer mit der passenden Ziel-MAC, Broadcasts an alle. Eingehende Frames schreibt der Client zurück in `fream0`, sodass Spiele eine gewöhnliche Netzwerkkarte sehen.

Ändert sich die Mitgliederliste, sendet der Server `MEMBERS_CHANGED` und der Client passt seine Peers an. Nach einer Änderung des Lobby-Subnetzes sorgt `NETWORK_RECONFIGURED` dafür, dass alle Clients ihr LAN neu aufbauen.

## Sprachchats

`call.rs` nimmt Ton über PipeWire (`pacat`) auf und gibt ihn wieder. Die Verarbeitung in Rust umfasst ein Noise Gate mit Vor und Nachlauf, die Lautstärke pro Peer und die Geräteauswahl. Sprachpakete laufen Peer-to-Peer. Die Rechte `call.voice` und `call.screenshare` der Gegenseite prüft der Client anhand der Mitgliederliste.

## Bildschirmübertragung

Bildschirm oder Fenster werden über das Desktop-Portal geteilt. Da der Portal-Token gespeichert bleibt, ist die Quelle nur einmal auszuwählen. Der Aufnahme-Helfer `fream-capture` kodiert H.264, mit MJPEG als Rückfall. Der Zuschauer empfängt die Bilder über einen lokalen WebSocket und dekodiert sie mit dem WebCodecs `VideoDecoder` der Webview. Jede Übertragung schreibt auf beiden Geräten ein Log nach `<Speicher>/Client/logs/stream/`.

### Eingaben der Zuschauer

Der Streamende legt pro Zuschauer fest, ob Controller, Tastatur und Maus ankommen. Diese Rechte stehen in jedem Statuspaket `FREAM_SS` des Streamenden, das alle 750 ms und sofort nach jeder Änderung gesendet wird. Der Zuschauer erfasst nur, was der Streamende annimmt. Eine nicht freigegebene Maus wird nie gesperrt, und Tasten bleiben beim Zuschauer. Streamender und Zuschauer werten die Rechte mit derselben Funktion `InputPermissions::of` aus.

Im Zuschauerfenster lassen sich die Geräte zusätzlich für die laufende Sitzung abschalten.

| Taste | Wirkung |
|---|---|
| `Strg+Alt+M` | Maus übertragen oder freigeben |
| `Strg+Alt+K` | Tastatur übertragen oder freigeben |
| `Strg+Alt+C` | Controller übertragen oder abschalten |
| `Strg+Umschalt+M` | Menü öffnen |

Solange Eingaben übertragen werden, zeigt das Zuschauerfenster oben links die Verzögerung an.

### Schwarzes Bild

Der Aufnahme-Helfer prüft jedes Quellbild und markiert ein schwarzes Bild mit dem Flag `0x20` im H.264 Frame. Der Zuschauer misst das angezeigte Bild alle 400 ms. Bleibt es länger als 1,5 Sekunden schwarz, obwohl der Streamende kein schwarzes Bild meldet, folgen diese Schritte nacheinander.

1. Decoder neu starten und ein Keyframe anfordern.
2. Ohne Hardwarebeschleunigung dekodieren. Das Gerät merkt sich diese Wahl für spätere Sitzungen.
3. MJPEG beim Streamenden anfordern. Im Call stellt der Streamende die Übertragung dann für alle Zuschauer um und erhält einen Hinweis.

Dieselben Schritte greifen, wenn der Decoder drei Sekunden lang Bilder erhält und keines anzeigt, sowie nach wiederholten Fehlern des Decoders. Bis zum ersten angezeigten Bild sieht der Zuschauer den Wartebildschirm mit Diagnosedaten statt einer schwarzen Fläche.

Bei ruhendem Bild sendet der Aufnahme-Helfer das letzte Bild jede Sekunde erneut. Fordert ein Zuschauer ein Bild an, antwortet er sofort.

## Remote Play

Auf dem Host (`streaming/remote_play.rs`) laufen diese Schritte.

1. Auflösung des Zuschauers registrieren, Peer-to-Peer Tunnel aufbauen und den WLAN-Modus für niedrige Latenz aktivieren.
2. Das Spiel in einem auf dem Host nicht sichtbaren **gamescope** mit Auflösung und Bildrate des Zuschauers starten, mit eigenem virtuellem, auf dem Host nicht hörbarem Tonausgang.
3. Den PipeWire-Stream von gamescope direkt ohne Portal aufnehmen, ebenso den Monitor des Tonausgangs.
4. Eingaben des Zuschauers an virtuelle Geräte weitergeben, mit einem virtuellen Controller pro Spieler sowie Tastatur und Maus über libei. Physische Controller des Hosts werden während der Sitzung exklusiv belegt.

Der Zuschauer liest Controller nativ über evdev statt über den Browser. Bilder werden aus Chunks zusammengesetzt, verlorene Chunks erneut angefordert und Hänger erkannt (`assembler.rs`). Die maximale Bildrate wählt der Zuschauer, die Qualität passt sich der gemessenen Verbindung an.

Endet nur die Übertragung, etwa weil der Zuschauer ihr Fenster schließt oder die Verbindung abbricht, läuft das Spiel auf dem Host unsichtbar weiter, und eine neue Sitzung setzt es fort. Wird das Spiel beendet, endet auch die Sitzung. Jede Sitzung schreibt pro Gerät ein Log nach `<Speicher>/Client/logs/stream/`, einschließlich Zählern für jede Stufe des Eingabewegs.

## Game Bridge

`game_bridge.rs` lauscht auf einem zufälligen Port von `127.0.0.1`. Die Adresse erhält ein Spiel über den Platzhalter `{FREAM_BRIDGE}` im Execution Plan. Das Protokoll ist unabhängig vom Emulator und überträgt ein JSON-Objekt pro Zeile.

| Richtung | Nachricht |
|---|---|
| Spiel an Fream | `hello` mit Protokollversion, Spiel, Emulator, Nutzer und Fähigkeiten |
| Spiel an Fream | `session` mit dem aktuellen Join Token |
| Spiel an Fream | `invite_dialog`, `invite_sent`, `invite_received` |
| Fream an Spiel | `join` mit Join Token und Absender |

Den Join Token interpretiert nur der Emulator, Fream reicht ihn unverändert weiter. Verbindungen mit anderer Protokollversion oder ohne Spiel-ID werden geschlossen. Siehe [Fream Steam Emulator](../steam-emulator/overview.md).

![Spieleinladung über die Game Bridge](../../diagrams/sequence-game-invite.svg)

<!-- page nav -->

---

[‹ Bibliothek, Download und Start](library-launch.md) · [Inhalt](../README.md) · [Overlay im Spiel ›](overlay.md) · [English](../../en/client/multiplayer-streaming.md)
