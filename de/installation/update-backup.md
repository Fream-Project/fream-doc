# Updates und Backups

## Server aktualisieren

1. Server stoppen mit `sudo systemctl stop fream`.
2. Backup anlegen, siehe unten.
3. Die Jar in `/opt/fream` ersetzen. Bei geändertem Dateinamen `ExecStart` in der Dienstdatei anpassen.
4. Server starten und das Log prüfen mit `journalctl -u fream -f`.

Beim Start bringt der Server die Datenbank mit den mitgelieferten Migrationen auf seine Version. Vorher sichert er die Datenbank nach `data/backups/` (Einstellung `app.database.backup-folder`). Ein Server ab 0.8 aktualisiert jede Datenbank ab 0.7.0.

Eine neuere Datenbank lässt sich nicht auf eine ältere Version zurückführen. Für den Weg zurück den Server stoppen, das Backup von vor dem Update zurückspielen und die alte Version starten.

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
> Vor jeder Änderung an der Datenbank sichert der Server sie automatisch, bei einer neuen Fream-Version nach `data/backups/`, bei Plugin-Installationen und -Updates nach `plugins/backups/`. Bei PostgreSQL braucht das `pg_dump`. Ein reguläres Backup ersetzt das nicht.
## Admin-Passwort vergessen

Den Server einmal mit `--resetAdmin` starten. Der Nutzer `admin` erhält ein neues Passwort und die Admin-Rolle, das Passwort erscheint einmalig im Terminal. Die Option danach wieder entfernen.

<!-- page nav -->

---

[‹ Aus dem Quellcode bauen](from-source.md) · [Inhalt](../README.md) · [Das Adminpanel ›](../administration/admin-panel.md) · [English](../../en/installation/update-backup.md)
