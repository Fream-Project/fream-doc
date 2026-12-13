# Updates und Backups

## Server aktualisieren

1. Server stoppen mit `sudo systemctl stop fream`.
2. Backup anlegen, siehe unten.
3. Die Jar in `/opt/fream` ersetzen. Bei geändertem Dateinamen `ExecStart` in der Dienstdatei anpassen.
4. Server starten und das Log prüfen mit `journalctl -u fream -f`.

Das Datenbankschema wird beim Start aktualisiert. Während der Entwicklung können sich Formate ohne Migration ändern. Die Release Notes beschreiben in diesem Fall die nötigen Anpassungen.

Server und Clients müssen zueinander passen. Bringt der Server neue Endpunkte oder Felder mit, sollten auch die Clients aktualisiert werden.

## Client aktualisieren

AppImage ersetzen oder das neue RPM installieren. Installierte Spiele, Runtimes und Spielstände im Speicherordner bleiben erhalten.

## Backup

| Daten | Ort |
|---|---|
| Datenbank | `data/freamdb.mv.db` im Arbeitsverzeichnis, bei gestopptem Server kopieren |
| Token-Schlüssel | `data/jwt.secret`, ohne ihn müssen sich alle Nutzer neu anmelden |
| Plugins | Ordner `plugins/` mit Plugins, vertrauenswürdigen Schlüsseln und `state.json` |
| Medien | Ordner der Einstellung `fream_data_root_path` mit Covern, Profilmedien, Anhängen, Cloud Saves und Runtimes |
| Spiele | Bibliotheksordner. Da sie sich aus den Originaldateien neu packen lassen, ist ein Backup optional. |

> **Tipp**
>
> Vor jeder Plugin-Installation und jedem Plugin-Update sichert der Server die Datenbank automatisch nach `plugins/backups/`. Ein reguläres Backup ersetzt das nicht.
## Admin-Passwort vergessen

Den Server einmal mit `--resetAdmin` starten. Der Nutzer `admin` erhält ein neues Passwort und die Admin-Rolle, das Passwort erscheint einmalig im Terminal. Die Option danach wieder entfernen.

<!-- page nav -->

---

[‹ Aus dem Quellcode bauen](from-source.md) · [Inhalt](../README.md) · [Das Adminpanel ›](../administration/admin-panel.md) · [English](../../en/installation/update-backup.md)
