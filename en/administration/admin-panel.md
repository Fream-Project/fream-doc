# The admin panel

The admin panel is available at the base address of the server, for example `http://<server>:8080/`. Access requires the right `admin.panel`. Which pages and actions are available depends on the other rights of the user.

## Navigation

The side menu lists the pages in the groups Games, Users, System and Plugin pages and shows only the pages the admin has the right for.

## Pages

| Page | Function | Right |
|---|---|---|
| **Games** | Edit, identify and ignore games, maintain pictures, tags, executors and save entries | `admin.games.manage` |
| **Game Executors** | Manage executors and execution plans | `admin.executors.manage` |
| **Runtimes** | Runtime sources, releases, uploads and deletion of runtimes | `admin.runtimes.manage` |
| **Libraries** | Add and scan libraries and review scan results | `admin.libraries.manage` |
| **Platforms** | Create, rename and delete the [platforms](platforms.md) of games | `admin.games.manage` |
| **Users** | Create, edit, lock and delete users, assign roles and personal adjustments | `admin.users.view`, `admin.users.manage`, `admin.roles.manage` |
| **Roles** | Create and order roles with rights and limits | `admin.roles.manage` |
| **Plugins** | Install, update, switch and configure plugins and manage repositories | `admin.plugins.manage` |
| **Settings** | Server settings, SSO providers and restart | `admin.settings.manage`, `admin.sso.manage`, `admin.system.restart` |

Plugins can add own pages with an entry in the group Plugin pages. The entry appears only while the plugin runs and the admin has the right of the page.

## Background tasks

Scans and runtime downloads run in the background. The admin panel shows their progress through the event stream `GET /api/gm/tasks/status`.

## Restart

Plugin changes take effect after a restart. The admin panel restarts the server inside the running process, so the service manager does not notice. This requires a start through the regular main class, which is the case with `java -jar`.

**Check and restart** in the plugin menu restarts at once when nothing needs attention. A window named **Warning** opens first only when a plugin has no trusted signature and is not confirmed for exactly this jar, a plugin has problems, a staged jar is broken or the server reports a warning. Confirmed plugins count as fine. During the restart a window waits until the server answers again and then reloads the page.

<!-- page nav -->

---

[‹ Updates and backups](../installation/update-backup.md) · [Contents](../README.md) · [Libraries and games ›](libraries-games.md) · [Deutsch](../../de/administration/admin-panel.md)
