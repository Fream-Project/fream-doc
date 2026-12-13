# Updates and backups

## Update the server

1. Stop the server with `sudo systemctl stop fream`.
2. Create a backup, see below.
3. Replace the jar in `/opt/fream`. If the file name changed, adjust `ExecStart` in the service file.
4. Start the server and check the log with `journalctl -u fream -f`.

The database schema is updated at startup. During development, formats can change without a migration. The release notes then describe the required adjustments.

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
> Before every plugin installation and update the server automatically backs up the database to `plugins/backups/`. This does not replace a regular backup.
## Lost admin password

Start the server once with `--resetAdmin`. The user `admin` gets a new password and the admin role, and the password is printed once to the terminal. Remove the option afterwards.

<!-- page nav -->

---

[‹ Build from source](from-source.md) · [Contents](../README.md) · [The admin panel ›](../administration/admin-panel.md) · [Deutsch](../../de/installation/update-backup.md)
