# Server on Linux

The following steps install the Fream server as a system service under `/opt/fream`. Any other directory works the same way.

## 1. Install Java

The server requires Java 26.

```bash
java -version
```

## 2. Create user and directory

The server should run under its own system user.

```bash
sudo useradd --system --home /opt/fream --shell /usr/sbin/nologin fream
sudo mkdir -p /opt/fream /opt/fream/media
sudo cp fream-0.7.0.jar /opt/fream/
sudo chown -R fream:fream /opt/fream
```

The database (`data/`) and the plugin folder (`plugins/`) are created in the working directory of the server.

## 3. First start

On the first start the server prints the admin password once to the terminal. It is not written to the log.

```bash
cd /opt/fream
sudo -u fream java -jar fream-0.7.0.jar
```

```
--- Admin Account Created ---
>>> User: admin
>>> Password: ...
```

Then stop the server with `Ctrl+C`.

## 4. System service

File `/etc/systemd/system/fream.service`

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

## 5. Basic settings

After logging in at `http://<server>:8080/`, at least these values under **Settings** should be checked.

| Setting | Recommendation |
|---|---|
| `fream_data_root_path` | Media folder, for example `/opt/fream/media`, writable by the service user |
| `registration_enabled` | `false` if only admins create accounts |
| Provider keys | Keys of the metadata and GIF providers |
| `multiplayer.lobby-subnet` | Address range of the virtual LAN, default `10.0.0.0/24` |

All settings are described in [Settings](../administration/settings.md).

## Options

| Option | Effect |
|---|---|
| `--server.port=9000` | Different HTTP port |
| `--resetAdmin` | Gives the user `admin` a new random password and the admin role. The password is printed once to the terminal. Remove the option afterwards, otherwise every start resets the password. |
| Environment variable `FREAM_JWT_SECRET` | Own token key instead of `data/jwt.secret`. After a change all clients must log in again. |
| Environment variable `FREAM_CORS_ORIGINS` | Comma separated web origins whose pages may call the API, patterns like `http://localhost:*` are allowed. Default is the client and the dev servers of client and admin panel. The client and the admin panel served by the server need no entry. |

The usual Spring Boot options work as well, such as `--spring.datasource.url=...` for another database file.

## HTTPS

For access over the internet a reverse proxy with HTTPS should be used. It must forward all paths, pass `/api/ws/signaling` as WebSocket, not buffer responses so that Server Sent Events arrive immediately, and allow uploads of at least 500 MB. Clients then use the HTTPS address, for example `https://fream.example.org`.

The proxy must tell the server the public address, through `X-Forwarded-Proto` and the host in the header `Host` or `X-Forwarded-Host`. The server evaluates these headers (`server.request.header.forwarded.strategy=framework`). Without them it takes the admin panel under the proxy address for a foreign page and refuses the login with `403 Invalid CORS request`. The return address for SSO is built from these headers as well. If the proxy runs on a port other than 443, the port belongs in `X-Forwarded-Host`. An example for nginx.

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

Caddy sets these headers on its own, there `reverse_proxy 127.0.0.1:8080` is enough.

## Firewall

Only the HTTP port, or the HTTPS port of the proxy, needs to be opened. Multiplayer and Remote Play use UDP between the clients and need no additional port on the server.

<!-- page nav -->

---

[‹ Requirements](requirements.md) · [Contents](../README.md) · [Client on Linux ›](client-linux.md) · [Deutsch](../../de/installation/server-linux.md)
