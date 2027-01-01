# Structure of the backend

The backend is a Maven project in the repository `fream-backend` with Spring Boot 4.2 on Java 26. It has two modules. Plugins live in repositories of their own and build against the plugin API.

Tomcat, Hibernate, the PostgreSQL driver and Objenesis are set to newer versions in the `pom.xml` of `fream-backend` than Spring Boot 4.2.0 brings, because these versions close security holes. The comment there names the CVEs. As soon as Spring Boot itself brings the same or newer versions, the entries are removed. Plugins whose tests start the server need the same entries.

JSONAssert is excluded from the test starters of `fream-server`. The tests do not use it, and it brings `android-json`, a package unmaintained since 2013 with the hole CVE-2026-110974 that will never get a fix. For JSON in tests there are Jackson and `jsonPath`.

| Module | Content |
|---|---|
| `fream-plugin-api` | Public interface for plugins with service interfaces, domain interfaces, value types, events, the plugin contract and tools. Contains neither entities nor server code. |
| `fream-server` | The server with controllers, entities, repositories, service implementations, security, plugin system and admin panel. Depends on the plugin API. |

## Interface and implementation

The split between the two modules is a central design rule. For every area the plugin API holds two kinds of interfaces.

- a **domain interface**, for example `Game`, `User` or `Media`, which describes what other code may read and change
- a **service interface**, for example `GameServiceInterface`, with the operations

The server holds the **entity** (`GameEntity implements Game`), the **repository** and the **service** (`GameService implements GameServiceInterface`). Controllers and other services talk to each other only through the interfaces. So plugins use the same operations as the core, and the server can change its database model without breaking plugins.

Some operations only make sense inside the server, for example uploads from a multipart request. They live in a second interface with the suffix `Internal` in the server, for example `UserServiceInternal`. The bean is the same.

In the diagrams of this chapter, classes of the plugin API have a green head and the stereotype `API`. Classes of the server have a blue head.

## Start of the server

`FreamApplication.main` starts the server in several steps.

1. **Before Spring**, the `PluginLauncher` looks at the folder `plugins/`. It takes over new jars from `staging/`, checks signatures, manifests and dependencies, and decides which jars are loaded. The result goes to `plugins/state.json`.
2. A class loader is built that sees the allowed plugin jars.
3. Spring starts with this class loader. Plugin classes are found like any other bean, because their packages lie below `org.fream.plugins`.
4. Before Hibernate maps the tables, the server backs up the database if plugins changed, creates the schema of each plugin and runs its migrations.
5. Initializers create missing settings, the admin role, the first admin and the content rights.

A restart from the admin panel closes the Spring context and runs these steps again in the same process. If the start with plugins fails, the server starts once more without plugins and reports the error in the plugin menu.

## Data

| Data | Storage |
|---|---|
| Database | H2 as a file in `data/` by default, PostgreSQL also possible. At startup `CoreSchemaMigrator` runs the Flyway migrations in `db/migration/<vendor>/`, after a backup to `data/backups/`. |
| Media | Below the setting `fream_data_root_path`, one folder per media category |
| Games | Library folders, read only access |
| Plugins | Own database schema and key value store per plugin |

## Package map

| Package | Chapter |
|---|---|
| `authentication`, `config`, `events`, `permission`, `settings`, `system` | [Core packages](core-packages.md) |
| `gamemanagement`, `mediamanagement`, `api` | [Game management](game-management.md) |
| `user`, `social` | [Users and social](social-users.md) |
| `features.multiplayer`, `features.savegamesynchro`, `features.ytdownloader` | [Features](features.md) |
| `plugin` | [Plugin system](plugin-system.md) |

The [class diagrams](diagrams.md) list the diagram of every package.

<!-- page nav -->

---

[‹ Using the API](../administration/api.md) · [Contents](../README.md) · [Requests, security and errors ›](request-flow.md) · [Deutsch](../../de/backend/overview.md)
