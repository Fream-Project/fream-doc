# Voraussetzungen

## Server

| Komponente | Anforderung |
|---|---|
| Betriebssystem | Linux (getestet) |
| Java | Java 26 (JDK oder JRE) |
| Werkzeuge | `bash`, `tar`, `gzip` und die Core Utilities (`split`, `sha256sum`, `find`, `awk`, `wc`) zum Packen von Spielen auf dem Server, auf den meisten Distributionen vorhanden |
| Arbeitsspeicher | 2 GB für kleine Installationen, mehr bei vielen Nutzern und großen Scans |
| Speicherplatz | Platz für alle Spiele als Chunks sowie für Medien wie Cover, Trailer, Profilmedien, Spielstände und Runtimes |
| Netzwerk | Ein TCP-Port für HTTP, standardmäßig 8080 |

Der Server legt seine Daten im Arbeitsverzeichnis und in einem Medienordner ab.

| Pfad | Inhalt |
|---|---|
| `data/freamdb.mv.db` | Datenbank (H2) |
| `data/jwt.secret` | Schlüssel zum Signieren der Login-Tokens, wird beim ersten Start erzeugt |
| `plugins/` | Installierte Plugins, Uploads, Backups und vertrauenswürdige Schlüssel |
| Einstellung `fream_data_root_path` | Medien wie Cover, Trailer, Profilmedien, Anhänge, Spielstände und Runtimes, Standard `/opt/fream/data` |
| Bibliotheksordner | Die Spiele in Chunks |

## Sandbox

Plugins führen fremde Programme auf dem Server nur in einer Sandbox aus. Ohne sie können sie das nicht. Die Einstellungsseite des Adminpanels zeigt, was der Server aktuell unterstützt.

| Komponente | Zweck |
|---|---|
| bubblewrap (`bwrap`) und User Namespaces | Die Sandbox selbst, nötig |
| Sandbox-Nutzer | Läuft der Server als root, laufen Programme in der Sandbox als dieser Nutzer, Einstellung `sandbox_user`, Standard `fream-sandbox`. Anlegen mit `useradd --system --no-create-home --shell /usr/sbin/nologin fream-sandbox`. |
| `setpriv` (Paket `util-linux`) | Wechselt zum Sandbox-Nutzer, wenn der Server als root läuft |
| systemd 254 oder neuer | Grenzen für Speicher und CPU über `systemd-run --scope` |
| Xvfb | Virtuelle Anzeige für Programme mit Fenster |
| bubblewrap 0.11 und Linux 5.11 oder neuer | Overlays, Ordner, in die ein Programm schreiben darf, während sie auf dem Server unverändert bleiben |

In der Sandbox sieht ein Programm nur `/usr`, `/etc`, `/sys` und die Ordner der Systembibliotheken nur lesbar, leere temporäre Ordner und die Ordner, die sein Job einhängt. Es hat kein Netzwerk, außer der Job verlangt es, und läuft nie als root.

| Umgebung | Hinweise |
|---|---|
| Server, VM, privilegierter LXC | Läuft mit den Paketen oben, auf Debian `apt install bubblewrap xvfb`. |
| Unprivilegierter LXC | Braucht die Option Nesting (`features: nesting=1` in Proxmox) für User Namespaces. |
| Docker | Die Standardprofile von seccomp und AppArmor sperren User Namespaces und Mounts. Der Container braucht `--security-opt seccomp=unconfined` und auf Hosts mit AppArmor `--security-opt apparmor=unconfined`, oder eigene Profile, die beides erlauben. Ohne systemd im Container sind keine Grenzen möglich. |

## Client

| Komponente | Anforderung |
|---|---|
| Betriebssystem | Linux auf x86_64, Wayland oder X11 |
| Speicherplatz | Ein Speicherordner mit Platz für die installierten Spiele |
| gamescope | Für das Overlay im Spiel und für Remote Play als Host |
| GStreamer und PipeWire | Für Bildschirmübertragung und Remote Play |
| polkit (`pkexec`) | Beim ersten Betreten einer Lobby, um das virtuelle Netzwerkgerät `fream0` anzulegen und virtuelle Controller zu erlauben |

> **Hinweis**
>
> Der Client sollte nicht mit `sudo` gestartet werden. Desktop-Portal steht dann nicht zur Verfügung und angelegte Dateien gehören root.
## Netzwerk

- Clients verbinden sich per HTTP oder HTTPS mit dem Server. Für den Zugriff über das Internet empfiehlt sich ein Reverse Proxy mit HTTPS.
- Multiplayer und Remote Play nutzen direkte UDP-Verbindungen zwischen den Clients. STUN-Server ermitteln die öffentliche Adresse, ist keine direkte Verbindung möglich, leitet der Server weiter.
- Ein Reverse Proxy muss WebSockets unter `/api/ws/signaling` durchlassen und darf Server Sent Events nicht puffern.

<!-- page nav -->

---

[‹ Quick Start](../quick-start.md) · [Inhalt](../README.md) · [Server unter Linux ›](server-linux.md) · [English](../../en/installation/requirements.md)
