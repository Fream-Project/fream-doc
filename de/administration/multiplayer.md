# Multiplayer und Remote Play

## Lobbys und virtuelles LAN

Viele Spiele finden Mitspieler nur im lokalen Netzwerk. Fream stellt dafür über das Internet ein virtuelles LAN bereit. Eine **Lobby** entspricht einem solchen Netzwerk, in dem jedes Mitglied eine eigene Adresse erhält.

![Zwei Clients in einer Lobby](../../diagrams/overview-multiplayer.svg)

1. Ein Nutzer erstellt eine Lobby (`multiplayer.create`) und lädt Freunde ein (`multiplayer.invite`) oder Freunde treten bei (`multiplayer.join`).
2. Der Server vergibt jedem Mitglied eine Adresse aus dem Lobby-Subnetz (`multiplayer.lobby-subnet`).
3. Beim Verbinden legt der Client das Netzwerkgerät `fream0` mit dieser Adresse an. Beim ersten Mal fragt das System über polkit nach dem Passwort.
4. Die Clients tauschen über den Signaling-WebSocket des Servers ihre Verbindungsdaten aus und bauen direkte UDP-Verbindungen auf. STUN-Server helfen bei der Ermittlung öffentlicher Adressen.
5. Ethernet-Frames aus `fream0` werden zwischen den Clients übertragen. Ist keine direkte Verbindung möglich, leitet der Server sie weiter.

Leere Lobbys werden automatisch gelöscht. Moderatoren mit `moderation.lobbies.delete` können jede Lobby löschen.

### Lobby in Execution Plans

Execution Plans können über Platzhalter wie `{VIRTUAL_IP}`, `{LOBBY_HOST_IP}` und `{LOBBY_LIST_...}`, über `runOn` für Host, Gast oder ohne Lobby und über die Phase `ON_MULTIPLAYER_LOBBY_CHANGE` auf die Lobby reagieren. Siehe [Execution Plans](execution-plans.md) und [Platzhalter](placeholders.md).

### Netzwerk

- Das Lobby-Subnetz sollte sich nicht mit den Heimnetzen der Mitglieder überschneiden.
- Bereiche, die nur ein Teil der Mitglieder erreicht, etwa ein Split Tunnel VPN, gehören in `multiplayer.p2p-ignored-subnets`.
- Ohne STUN-Server werden nur lokale Adressen und das Relay genutzt.

## Sprache und Bildschirmübertragung

In Lobbys stehen Sprachchats (`call.voice`) und Bildschirmübertragung (`call.screenshare`) zur Verfügung. Beides läuft Peer-to-Peer. Da der Server diesen Verkehr nicht sieht, prüfen die Clients die Rechte der Gegenseite anhand der Mitgliederliste, die der Server mitliefert. Der Streamende legt pro Zuschauer fest, ob Controller, Tastatur und Maus ankommen. Zuschauer erfassen nur diese Eingaben und können sie mit `Strg+Alt+C`, `Strg+Alt+K` und `Strg+Alt+M` zusätzlich abschalten.

## Spieleinladungen

Mit dem [Fream Steam Emulator](../steam-emulator/overview.md) laufen Einladungen aus dem Spiel über Fream. Öffnet der Spieler im Spiel die Einladefunktion, zeigt Fream die Lobby-Mitglieder im Overlay oder in einem eigenen Fenster, falls das Overlay deaktiviert ist. Die Einladung wird als Chat-Nachricht zugestellt. Nimmt der Freund an, tritt Fream der Lobby bei, verbindet das LAN und startet das Spiel oder übergibt die Einladung an das bereits laufende Spiel. Der Execution Plan muss dazu die Umgebungsvariable `FREAM_BRIDGE={FREAM_BRIDGE}` setzen.

## Remote Play

Remote Play überträgt ein Spiel von einem Gerät (Host) auf ein anderes (Zuschauer). Der Host führt das Spiel in einer unsichtbaren gamescope Sitzung mit der Auflösung des Zuschauers aus. Bild (H.264) und Ton gehen an den Zuschauer, Controller, Tastatur und Maus werden über virtuelle Geräte an das Spiel zurückgegeben. Die Bildrate legt der Zuschauer fest, die Qualität passt sich der Verbindung an. Endet nur die Übertragung, etwa weil der Zuschauer ihr Fenster schließt oder die Verbindung abbricht, läuft das Spiel auf dem Host unsichtbar weiter. Eine neue Remote-Play-Sitzung setzt es dann fort. Wird das Spiel selbst beendet, endet auch die Sitzung. Der Host kann es in seiner Bibliothek wie jedes laufende Spiel beenden.

| Recht | Erlaubt |
|---|---|
| `remoteplay.own` | Streaming zwischen eigenen Geräten, auch von einem anderen Gerät aus gestartet |
| `remoteplay.host` | Anderen das Spielen auf diesem Gerät ermöglichen |
| `remoteplay.join` | Auf dem Gerät anderer spielen |

Der Host benötigt gamescope, GStreamer und PipeWire. Jede Sitzung schreibt pro Gerät ein Log nach `<Speicher>/Client/logs/stream/`.

<!-- page nav -->

---

[‹ Einstellungen](settings.md) · [Inhalt](../README.md) · [Plugins verwalten ›](plugins.md) · [English](../../en/administration/multiplayer.md)
