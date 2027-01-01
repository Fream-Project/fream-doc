# Updates and backups

## Update the server

1. Stop the server with `sudo systemctl stop fream`.
2. Create a backup, see below.
3. Replace the jar in `/opt/fream`. If the file name changed, adjust `ExecStart` in the service file.
4. Start the server and check the log with `journalctl -u fream -f`.

At startup the server brings the database to its version with the migrations it contains. Before that it backs up the database to `data/backups/` (setting `app.database.backup-folder`). A server from 0.8 on updates every database from 0.7.0 on.

A newer database cannot be moved back to an older version. To go back, stop the server, restore the backup made before the update and start the old version.

Server and clients must match. If the server brings new endpoints or fields, the clients should be updated as well.

## Update the client

Replace the AppImage or install the new RPM. Installed games, runtimes and saves in the storage folder are kept.

## Backup

| Data | Location |
|---|---|
| Database | `data/freamdb.mv.db` in the working directory, copy while the server is stopped |
| Token key | `data/jwt.secret`, without it all users must log in again |
| Plugins | Folder `plugins/` with plugins, trusted keys and `state.json` |
| Media | Folder of the setting `fream_data_root_path` with covers, profile media, attachments, cloud saves and runtimes |
| Games | Library folders. As they can be packed again from the original files, a backup is optional. |

> **Tip**
>
> Before every update of the database the server automatically backs up the database, to `data/backups/` for a new Fream version and to `plugins/backups/` for plugin installations and updates. On PostgreSQL this needs `pg_dump`. This does not replace a regular backup.
## Lost admin password

Start the server once with `--resetAdmin`. The user `admin` gets a new password and the admin role, and the password is printed once to the terminal. Remove the option afterwards.

<!-- page nav -->

---

[‹ Build from source](from-source.md) · [Contents](../README.md) · [The admin panel ›](../administration/admin-panel.md) · [Deutsch](../../de/installation/update-backup.md)
