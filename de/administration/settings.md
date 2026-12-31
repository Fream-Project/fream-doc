# Einstellungen

Server-Einstellungen liegen in der Datenbank und werden im Adminpanel unter **Settings** gepflegt (Recht `admin.settings.manage`). Sie sind nach Kategorien gruppiert, und jede Einstellung hat einen Standardwert.

Schlüssel, Tokens und Passwörter sind geheime Einstellungen, nämlich `igdb_secret`, `steam_api_key`, `giphy_api_key`, `github_api_token` und die, die Plugins als geheim deklarieren. Das Adminpanel zeigt nur, ob ein Wert gesetzt ist. Ein neuer Wert ersetzt den alten, **Remove** löscht ihn. Weder die API noch Plugins bekommen den Wert zurück. Dasselbe gilt für das Client Secret von SSO-Providern.

## Allgemein

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `registration_enabled` | `true` | Nutzer dürfen sich mit Name und Passwort registrieren. SSO hat einen eigenen Schalter pro Provider. |
| `sandbox_user` | `fream-sandbox` | Nutzer für Programme in der Sandbox, wenn der Server als root läuft, siehe [Voraussetzungen](../installation/requirements.md). |

## Bibliothek

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `fream_data_root_path` | `/opt/fream/data` | Ordner für alle Medien wie Cover, Trailer, Profilmedien, Anhänge, Cloud Saves, Runtimes und Plugin-Medien |
| `needed_confidence_level` | `90` | Mindesttreffer in Prozent, wenn ein Scan die Metadaten eines Ordnernamens sucht. |

## API-Provider

| Schlüssel | Bedeutung |
|---|---|
| `main_game_api_provider` | Name des Metadaten-Providers für Scans und Suchen. |
| Schlüssel und Tokens der Provider | Jeder eingebaute oder Plugin-Provider bringt die Einstellungen mit, die er braucht, zum Beispiel einen API-Key. Optionale Tokens heben Rate Limits an. |

## Trailer-Download

Trailer werden mit [yt-dlp](https://github.com/yt-dlp/yt-dlp) geladen. Auf dem Server müssen yt-dlp, ffmpeg und eine JavaScript-Laufzeit wie node installiert sein.

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `yt_dlp_path` | `yt-dlp` | Pfad oder Name des Programms yt-dlp. |
| `yt_dlp_arguments` | siehe unten | Argumente für yt-dlp, getrennt durch Leerzeichen oder Zeilenumbrüche. `"..."` und `'...'` fassen zusammen, `\` maskiert das nächste Zeichen. Es läuft keine Shell. Leer heißt keine Argumente. |
| `yt_dlp_auto_download` | `false` | Trailer des Providers beim Identifizieren eines Spiels laden. |

Der Standard von `yt_dlp_arguments` lädt bei einer Playlist-URL nur das Video selbst, das beste Video und den besten Ton bis 1080p und bevorzugt h264 und aac, weil jeder Player sie abspielt. Gibt es nichts bis 1080p, nimmt yt-dlp die nächste Auflösung, statt abzubrechen. Das Ergebnis wird zu einer mp4 zusammengeführt:

```
--no-playlist --no-cache-dir --force-ipv4 --js-runtimes node -f "bv*+ba/b" -S "res:1080,vcodec:h264,acodec:aac" --merge-output-format mp4
```

Fream fügt nur die Ausgabedatei und die URL hinzu. Deshalb werden `-o`/`--output`, `-P`/`--paths`, `-a`/`--batch-file`, `--load-info-json` und `--` abgelehnt. Alles andere, etwa `--ffmpeg-location`, `--js-runtimes node:/pfad/zu/node`, `--proxy` oder `--extractor-args`, lässt sich hier einstellen.

Schlägt ein Download fehl, zeigt das Adminpanel den letzten Fehler von yt-dlp.

## Multiplayer

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `multiplayer.lobby-subnet` | `10.0.0.0/24` | Adressbereich für alle Lobbys. Jede Lobby bekommt einen Teil davon. Der Bereich darf sich nicht mit genutzten Netzen überschneiden. |
| `multiplayer.p2p-ignored-subnets` | leer | Durch Komma getrennte Bereiche, die Clients nie als Peer-to-Peer Adresse anbieten, zum Beispiel ein VPN, das nur manche Mitglieder haben. |
| `multiplayer.stun-servers` | öffentliche Server | Durch Komma getrennte Liste `host[:port]`. STUN ermittelt die öffentliche Adresse eines Clients. Ohne Eintrag werden nur lokale Adressen und das Relay genutzt. |
| `multiplayer.force-relay` | `false` | Allen Verkehr über den Server schicken. Nur für Tests. |

## Plugins

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `plugin_upload_max_mb` | `100` | Größte Plugin-Jar für Uploads. |
| `plugin_media_max_mb` | `50` | Größte Mediendatei, die ein Plugin speichern darf. |
| `plugin_client_max_mb` | `50` | Größter Client-Teil eines Plugins, alle Dateien zusammen. Der Client übernimmt die Grenze vom Server. |
| `plugin_native_max_mb` | `40` | Größtes natives Programm eines Plugins. Gilt ab dem nächsten Laden des Plugins. |
| `plugin_catalog_max_mb` | `5` | Größter Katalog eines Plugin-Repositorys. |
| `plugin.<id>.enabled` | | Schalter eines Plugins. Wird auf der Plugin-Seite geändert, nicht hier. |
| `plugin.<id>.<name>` | | Einstellungen von Plugins. Nutzer mit `admin.plugins.manage` dürfen sie auch ändern. |

## Prüfung

Manche Einstellungen werden vor dem Speichern geprüft, zum Beispiel die Subnetze. Ein falscher Wert wird mit einer Meldung abgelehnt, die den Grund nennt. Plugins können eigene Prüfungen für ihre Einstellungen mitbringen.

## Limits pro Nutzer

Werte wie die Größe von Chat-Anhängen oder die Zahl der aufbewahrten Spielstände sind keine Einstellungen. Sie sind **Limits** und werden pro Rolle gesetzt. Siehe [Rollen und Rechte](roles-rights.md).

<!-- page nav -->

---

[‹ Single Sign On](sso.md) · [Inhalt](../README.md) · [Multiplayer und Remote Play ›](multiplayer.md) · [English](../../en/administration/settings.md)
