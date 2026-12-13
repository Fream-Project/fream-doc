# Server unter Linux

Die folgenden Schritte installieren den Fream Server als Systemdienst unter `/opt/fream`. Ein anderes Verzeichnis funktioniert genauso.

## 1. Java installieren

Der Server benötigt Java 26.

```bash
java -version
```

## 2. Nutzer und Verzeichnis anlegen

Der Server sollte unter einem eigenen Systemnutzer laufen.

```bash
sudo useradd --system --home /opt/fream --shell /usr/sbin/nologin fream
sudo mkdir -p /opt/fream /opt/fream/media
sudo cp fream-0.7.0.jar /opt/fream/
sudo chown -R fream:fream /opt/fream
```

Im Arbeitsverzeichnis des Servers entstehen die Datenbank (`data/`) und der Plugin-Ordner (`plugins/`).

## 3. Erster Start

Beim ersten Start gibt der Server das Admin-Passwort einmalig im Terminal aus. Es wird nicht ins Log geschrieben.

```bash
cd /opt/fream
sudo -u fream java -jar fream-0.7.0.jar
```

```
--- Admin Account Created ---
>>> User: admin
>>> Password: ...
```

Anschließend den Server mit `Strg+C` beenden.

## 4. Systemdienst

Datei `/etc/systemd/system/fream.service`

```ini
[Unit]
Description=Fream server
After=network-online.target
Wants=network-online.target

[Service]
User=fream
WorkingDirectory=/opt/fream
ExecStart=/usr/bin/java -jar /opt/fream/fream-0.7.0.jar
Restart=on-failure
SuccessExitStatus=143

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now fream
journalctl -u fream -f
```

## 5. Grundeinstellungen

Nach der Anmeldung unter `http://<server>:8080/` sollten unter **Settings** mindestens diese Werte geprüft werden.

| Einstellung | Empfehlung |
|---|---|
| `fream_data_root_path` | Medienordner, zum Beispiel `/opt/fream/media`, mit Schreibrechten für den Dienstnutzer |
| `registration_enabled` | `false`, wenn Konten nur durch Admins angelegt werden |
| Provider-Keys | Schlüssel der Metadaten und GIF-Provider |
| `multiplayer.lobby-subnet` | Adressbereich des virtuellen LANs, Standard `10.0.0.0/24` |

Alle Einstellungen sind unter [Einstellungen](../administration/settings.md) beschrieben.

## Optionen

| Option | Wirkung |
|---|---|
| `--server.port=9000` | Anderer HTTP-Port |
| `--resetAdmin` | Vergibt dem Nutzer `admin` ein neues Zufallspasswort und die Admin-Rolle. Das Passwort erscheint einmalig im Terminal. Die Option danach wieder entfernen, da sonst jeder Start das Passwort zurücksetzt. |
| Umgebungsvariable `FREAM_JWT_SECRET` | Eigener Token-Schlüssel statt `data/jwt.secret`. Nach einer Änderung müssen sich alle Clients neu anmelden. |
| Umgebungsvariable `FREAM_CORS_ORIGINS` | Kommagetrennte Web Origins, deren Seiten die API aufrufen dürfen, Muster wie `http://localhost:*` sind erlaubt. Standard sind der Client und die Entwicklungsserver von Client und Adminpanel. Der Client und das vom Server ausgelieferte Adminpanel brauchen keinen Eintrag. |

Die üblichen Spring-Boot-Optionen funktionieren ebenfalls, etwa `--spring.datasource.url=...` für eine andere Datenbankdatei.

## HTTPS

Für den Zugriff über das Internet sollte ein Reverse Proxy mit HTTPS verwendet werden. Er muss alle Pfade weiterleiten, `/api/ws/signaling` als WebSocket durchreichen, Antworten nicht puffern, damit Server Sent Events sofort ankommen, und Uploads bis mindestens 500 MB erlauben. Die Clients verwenden dann die HTTPS-Adresse, zum Beispiel `https://fream.example.org`.

Der Proxy muss dem Server die öffentliche Adresse mitteilen, über `X-Forwarded-Proto` und den Host im Header `Host` oder `X-Forwarded-Host`. Der Server wertet diese Header aus (`server.request.header.forwarded.strategy=framework`). Fehlen sie, hält er das Adminpanel unter der Proxy-Adresse für eine fremde Seite und lehnt die Anmeldung mit `403 Invalid CORS request` ab. Auch die Rücksprungadresse für SSO entsteht aus diesen Headern. Läuft der Proxy auf einem anderen Port als 443, gehört der Port in `X-Forwarded-Host`. Ein Beispiel für nginx.

```nginx
location / {
    proxy_pass http://127.0.0.1:8080;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_buffering off;
    client_max_body_size 500m;
}
```

Caddy setzt diese Header von selbst, dort genügt `reverse_proxy 127.0.0.1:8080`.

## Firewall

Freigegeben werden muss nur der HTTP-Port oder der HTTPS-Port des Proxys. Multiplayer und Remote Play laufen per UDP zwischen den Clients und benötigen keinen weiteren Port am Server.

<!-- page nav -->

---

[‹ Voraussetzungen](requirements.md) · [Inhalt](../README.md) · [Client unter Linux ›](client-linux.md) · [English](../../en/installation/server-linux.md)
