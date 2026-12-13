# Client unter Linux

Der Fream Client steht als AppImage und als RPM-Paket zur Verfügung. Das AppImage ist dabei primär für Handhelds mit unveränderlichem Basissystem (immutable), auf denen sich Pakete nicht dauerhaft installieren lassen, und für Distributionen ohne RPM-Pakete gedacht. Empfohlen wird die Installation über das RPM-Paket.

## AppImage

```bash
chmod +x Fream_0.7.0_amd64.AppImage
./Fream_0.7.0_amd64.AppImage
```

## RPM

```bash
sudo dnf install ./Fream-0.7.0-1.x86_64.rpm
```

Das Paket installiert GStreamer, die benötigten Plugins und die PipeWire-Anbindung als Abhängigkeiten. Als empfohlene Pakete installiert dnf zusätzlich die 32-Bit-Fassungen von FreeType, Vulkan-Loader und Mesa-Vulkan-Treibern, die 32-Bit-Windows-Spiele unter Proton benötigen. Ein proprietärer Grafiktreiber liefert seine 32-Bit-Bibliotheken in einem eigenen Paket, das passend zur installierten Treiberversion separat installiert sein muss.

## Erster Start

1. Serveradresse eingeben, zum Beispiel `http://192.168.1.10:8080` oder `https://fream.example.org`. Der Client prüft, ob es sich um einen Fream Server handelt.
2. Anmelden mit Name und Passwort, über einen SSO-Provider oder per **Schnelles Anmelden**. Ist die Registrierung offen, kann ein neues Konto angelegt werden.
3. In den **Einstellungen** einen Speicherordner wählen. Der Client legt dort alle Daten ab, getrennt nach Server und Nutzer.

## Schnelles Anmelden

Schnelles Anmelden meldet Geräte über einen Code an.

1. Auf dem neuen Gerät wird für das schnelle Anmelden ein Code mit sechs Zeichen angezeigt.
2. Auf einem bereits angemeldeten Gerät **Schnelles Anmelden** klicken und den Code eingeben.
3. Den Gerätenamen bestätigen. Das neue Gerät sollte angemeldet werden.

Das Recht `account.quickconnect.approve` regelt, welcher Nutzer Schnelles Anmelden verwenden darf.

## Datenablage

| Ort | Inhalt |
|---|---|
| `<Speicher>/<Server_Adresse>/<Nutzer_ID>/` | Spiele, Prefixe, Runtimes, Stand der Spielstände und Logs der Spiele |
| `<Speicher>/Client/logs/` | Logs des Clients nach Art getrennt, etwa `stream/` für Remote Play und Bildschirmübertragung |
| `device.json` im Konfigurationsordner der App | ID und Name des Geräts, gleich für alle Nutzer und Server |
| `~/.config/fream/` | Token für das Portal der Bildschirmübertragung |

## Startoptionen

| Option | Wirkung |
|---|---|
| `--safe-mode` oder `FREAM_SAFE_MODE=1` | Startet ohne Plugins der Stufen ui und native, etwa wenn ein Plugin den Client blockiert |

## Virtuelles LAN und Controller

Beim ersten Betreten einer Lobby fragt das System über polkit nach dem Passwort. Fream legt dann das Netzwerkgerät `fream0` an und erlaubt virtuelle Controller über `/dev/uinput`. Beides wird für Multiplayer und Remote Play benötigt.

<!-- page nav -->

---

[‹ Server unter Linux](server-linux.md) · [Inhalt](../README.md) · [Aus dem Quellcode bauen ›](from-source.md) · [English](../../en/installation/client-linux.md)
