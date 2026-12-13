# Core packages

All packages lie below `org.fream`. Each section names the important classes and shows the class diagram of the package. The diagrams are generated from the code, see [class diagrams](diagrams.md).

## Root package

`FreamApplication` starts the plugin launcher, then Spring, and offers `restart()` for the restart from the admin panel. If a start with plugins fails, it starts again without plugins.

![Package org.fream](../../diagrams/backend-root.svg)

## authentication

Login and tokens.

| Class | Task |
|---|---|
| `AuthController` | Login, registration, name check, token check. |
| `JwtUtils` | Creates and checks tokens (HMAC). The key comes from `FREAM_JWT_SECRET` or the file `data/jwt.secret`. |
| `JwtAuthenticationFilter` | Turns a token into the user of the request and loads the rights. See [Requests, security and errors](request-flow.md). |
| `AdminSetup` | Creates the first admin, or resets it with `--resetAdmin`. |

![Package authentication](../../diagrams/backend-authentication.svg)

### authentication.quickconnect

`QuickConnectService` keeps waiting sessions in memory. A device without login gets a secret session key and a short code of six characters. A logged in user approves the code, then the waiting device gets a token at its next poll. Wrong codes are rate limited.

![Package authentication.quickconnect](../../diagrams/backend-authentication-quickconnect.svg)

## config

Spring configuration for security, CORS, the signaling WebSocket, the interceptors (`WebConfig`) and error handling (`GlobalExceptionHandler`, `SpaErrorController`).

Two classes ensure that growing value lists remain storable in existing databases.

- `EnumCheckConstraints` removes fixed value lists of enum columns that Hibernate would not update. New enum values can then be stored in an existing database.
- `OpenValueConverters` store the extensible value types (see `OpenValue` below) by name.

![Package config](../../diagrams/backend-config.svg)

## events

Events of the core for plugins and for the core itself.

- `FreamEvent` (plugin API) is the base. `CoreEvents` holds the events of the core, for example `GameAdded`, `GameUpdated`, `ExecutorChanged`, `UserCreated`, `GameSessionEnded` or `SaveArchiveCreated`. Events carry ids, not entities. Plugins send `PluginEvent` to each other through `PluginEvents`, the core sets the sender.
- `FreamEvents` publishes an event.
- `FreamEventDispatcher` delivers it to every `FreamEventListener` after the transaction committed. Events of a rolled back change are never delivered. Each listener runs on its own, a failing listener does not stop the others.

![Package events](../../diagrams/backend-events.svg)

## permission

Roles, rights and limits. The rules are explained in [Roles and rights](../administration/roles-rights.md).

| Class | Task |
|---|---|
| `CorePermissions` | The rights and limits of the core with their defaults. |
| `RoleEntity`, `RoleRepository` | Roles with priority, grants and limits. |
| `PermissionService` | Computes the effective rights of a user, caches them, answers `has`, `limit` and `visible` (games). |
| `RoleService` | Changes of roles and of the roles of users, with the rules against escalation. |
| `PermissionInterceptor` | Checks `@RequiresPermission`. |
| `CurrentUser` | Static helper for checks in code with `has`, `require` and `isAdmin` |
| `RoleBootstrap` | Creates the admin role and, at the first start, the role USER. |
| `RoleController` | Endpoints for roles and the rights of users. |

![Package permission](../../diagrams/backend-permission.svg)

## settings

Settings are declared, not created by hand. A `SettingsContributor` (core, provider or plugin) returns `SettingDefinition`s. At the start `SettingsInitializer` creates missing ones with their default and updates name, category and default of existing ones. The value an admin set stays.

- `SettingValidator` checks a new value before it is saved.
- `SettingUpdatedEvent` informs other parts of the server about a change.
- `SettingCategory` is an extensible value type. Plugins add categories named `plugin.<id>`.

![Package settings](../../diagrams/backend-settings.svg)

## system

`BackendVersion` reads the version from the Maven build. `InfoController` publishes it with the version of the plugin API. `RestartController` triggers the restart.

![Package system](../../diagrams/backend-system.svg)

## Extensible values

Media categories, setting categories, message types and API domains must be extensible by plugins. They are `OpenValue` types instead of Java enums. The core values are constants in capital letters. Plugins add values named `plugin.<id>.<name>`. They are stored by name, so a new value needs no change of the database.

<!-- page nav -->

---

[‹ Requests, security and errors](request-flow.md) · [Contents](../README.md) · [Game management ›](game-management.md) · [Deutsch](../../de/backend/core-packages.md)
