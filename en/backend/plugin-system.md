# Plugin system

The server loads, checks and manages plugins across several packages. Developing own plugins is described in the chapter [Plugins](../plugins/overview.md).

## plugin

The interfaces of the plugin API and the registry of the server.

| Class | Side | Task |
|---|---|---|
| `FreamPlugin` | API | The plugin with `descriptor()`, `onEnable()` and `onDisable()`, a Spring bean in the package of the plugin |
| `PluginDescriptor` | API | Id, name, version, requirements, dependencies, rights, limits, client part, config page. |
| `PluginManifest` | API | The file `fream-plugin.properties` in the jar. Read before any code of the plugin is loaded. |
| `SemVer`, `VersionRange` | API | Versions and ranges like `>=0.1.0 <0.2.0`. |
| `PluginApi` | API | Version of the plugin API. |
| `PermissionDefinition`, `LimitDefinition`, `PermissionContributor` | API | Rights and limits of plugins. |
| `RequiresPermission`, `PermissionCheck`, `CurrentUserAccess` | API | Checks in endpoints and the current user. |
| `PluginMessenger` | API | Send messages to the clients of a user. Delivered as system message `plugin.<id>.<type>`. |
| `PluginSignature` | API | Ed25519 signatures over the SHA256 of the jar. |
| `PluginRegistry` | Server | Finds all `FreamPlugin` beans, checks them, enables them in dependency order, switches them. The switch is the setting `plugin.<id>.enabled`. |
| `PluginChecks` | Server | The rules a plugin must meet. Pure logic, each rule tested on its own. |
| `PluginCodeRules` | Server | Checks the classes of a plugin by reflection without running them. No classes in core packages, entities only in the own schema and without relations to core entities. |
| `ClientOnlyPlugin` | Server | Stands for a jar with `type=client` that has no Java code. |
| `PluginEndpointInterceptor` | Server | Closes endpoints of plugins that do not run. |
| `PluginAssetController` | Server | Serves the files of `fream-admin/` and `fream-client/` of a running plugin. |

A plugin is in one of the states `ENABLED`, `DISABLED`, `WAITING_FOR_DEPENDENCY` (switched on, but a needed plugin is not ENABLED) and `REJECTED` (requirements not met).

![Package plugin](../../diagrams/backend-plugin.svg)

## plugin.launch

Everything that happens before Spring starts, and the plugin folder.

| Class | Task |
|---|---|
| `PluginDirectory` | The folder `plugins/` next to `data/`, or the folder of `FREAM_PLUGINS_DIR`. |
| `PluginLauncher` | Takes over jars from `staging/`, checks signatures and confirmations, manifests, versions and dependencies. Decides which jars go on the class path. Writes `state.json`. |
| `PluginBootstrap` | Runs the launcher and builds the class loader. A broken plugin folder never stops the server. |
| `LaunchState`, `LaunchRecord` | Content of `state.json` with jar, checksum, signature status, confirmations, problems and warnings per plugin |
| `SignatureStatus` | `SIGNED_TRUSTED`, `SIGNED_UNKNOWN_KEY`, `UNSIGNED`, `SIGNATURE_INVALID`. |
| `PluginLaunchService` | Provides the admin panel with the last start decision, the check before a restart and confirmations |
| `PluginUploadService` | Puts uploaded or downloaded jars into `staging/`. A newer jar replaces an older staged jar of the same plugin. |
| `PluginRepositoryService` | Repository catalogs, install with dependencies, origin of each plugin, auto update timer. |
| `PluginBeanNameGenerator` | Bean names are full class names, so two plugins may have classes with the same simple name. |

![Package plugin.launch](../../diagrams/backend-plugin-launch.svg)

## plugin.data

Data of plugins.

| Class | Task |
|---|---|
| `PluginSchema` | Each plugin gets the database schema `plugin_<id>`. Its own entities live there. |
| `PluginSchemaInitializer`, `PluginDataConfig` | Run before Hibernate maps the tables. Back up the database if plugins changed, create schemas and run the migrations from `db/plugin/<id>/`. |
| `PluginDataStore`, `PluginDataStores` | A key value store per plugin for small data, without own tables. |
| `DatabaseBackupService` | Copy of the database before installs and updates, kept in `plugins/backups/`. Lives in `system.database` and also backs up before core migrations. |
| `PluginDataDeletionService` | Deletes schema, store entries, media and settings of a switched off plugin |

![Package plugin.data](../../diagrams/backend-plugin-data.svg)

## plugin.client

The client parts.

| Class | Task |
|---|---|
| `ClientManifest` | Reads `fream-client/plugin.json` with level, title, pages, theme, script, native programs and network targets and checks sizes and paths |
| `ClientPluginController` | List of plugins for a user, the client part as zip, consents and user settings. |
| `ClientPluginConsentEntity` | The answer of a user for one version key. |
| `ClientPluginSettingsEntity` | Settings of a user for a plugin, a JSON object up to 64 KB. |

The **version key** is a checksum of the installed jar. Every new jar gives a new key, so users confirm every new version.

![Package plugin.client](../../diagrams/backend-plugin-client.svg)

## plugin.repository

Tables of the repositories (`plugin_repositories`) and of the origin of installed plugins (`plugin_origins`, with the auto update switch).

![Package plugin.repository](../../diagrams/backend-plugin-repository.svg)

## plugin.tools

`PluginSigner` is a command line tool in the plugin API jar. It creates key pairs and signs jars. See [Signing and distribution](../plugins/signing-distribution.md).

![Package plugin.tools](../../diagrams/backend-plugin-tools.svg)

<!-- page nav -->

---

[‹ Features](features.md) · [Contents](../README.md) · [Class diagrams ›](diagrams.md) · [Deutsch](../../de/backend/plugin-system.md)
