# Game management

Games, libraries, executors, runtimes, media and the external providers.

## gamemanagement

The controllers and admin services of the game area.

| Class | Task |
|---|---|
| `GameController` | Catalog, own library, game details, editing, identifying, media of games, executors of games. |
| `LibraryController`, `LibraryAdminService` | Libraries and their scans. |
| `LibraryWatchtower` | Runs scans. Compares the folders on disk with the known games, looks up metadata for new folders and removes games without a folder. Only one scan runs at a time. |
| `GameAdminService` | Builds the game data for the API, edits games, adds media, validates save entries. |
| `GameExecutorController` | Executors and their execution plans. Validates path variables and save entries before saving. |
| `RuntimeController` | Runtime sources, releases, download and upload of runtimes. |
| `DownloadController` | Manifest and chunks of a game. Rejects chunk names with a path. |
| `TagController` | Tags and the tags of games. Creates and removes the content right of each tag. |
| `TaskProgressService` | Progress of background tasks as Server Sent Events. Disables proxy buffering for these responses. |
| `GameSizeCache` | Caches the size of game folders, because walking big folders for every list request is slow. |

![Package gamemanagement](../../diagrams/backend-gamemanagement.svg)

### gamemanagement.database

One sub package per entity, each with interface (plugin API), entity, repository and service.

| Package | Content |
|---|---|
| `game` | `Game`, `GameEntity`, `GameMetadata`. A game knows its library, folder, metadata, media, genres, tags, executors, provider ids and save entries. |
| `library` | `Library`, `LibraryEntity`, `ScannedFolder`. |
| `genre` | Genres of games. |
| `tag` | `TagEntity`. Tags only exist in the server. |
| `executor` | `GameExecutor` with its `Operator` and execution plan. |
| `executor.operators` | `NativeOperator` and `CompatibilityRuntimeOperator` (ordered runtime ids). |
| `runtime` | `GameRuntime` (a stored runtime file) and `RuntimeSource` (a release source). |
| `runtime.execution` | `ExecutionPlanForm`, `ExecutionStepForm` and `StepPhase` define the format of execution plans. The client has the same model in Rust. |

![Package gamemanagement.database.game](../../diagrams/backend-gamemanagement-database-game.svg)

![Package gamemanagement.database.executor](../../diagrams/backend-gamemanagement-database-executor.svg)

![Package gamemanagement.database.runtime](../../diagrams/backend-gamemanagement-database-runtime.svg)

![Package gamemanagement.database.runtime.execution](../../diagrams/backend-gamemanagement-database-runtime-execution.svg)

## mediamanagement

All files the server stores apart from games are **media**, including covers, trailers, profile media, attachments, cloud saves, runtimes and plugin files.

| Class | Task |
|---|---|
| `Media`, `MediaEntity` | A stored file with category, type, owner, size and original name. |
| `MediaCategory` | Extensible value type. Decides the folder below `fream_data_root_path`. |
| `MediaService` | Upload, download from a URL, delete, physical path. |
| `MediaController` | Streams media with range requests and checks who may read which category. |
| `FileUpload` | An upload independent of the web layer. The server wraps multipart files, plugins can create one from bytes. |
| `MediaSchemaMigration` | Makes new categories storable in existing databases. |

![Package mediamanagement](../../diagrams/backend-mediamanagement.svg)

## api

Connections to external services. Every provider is a Spring bean that implements `ExternalApiProvider` and declares its own settings. `ApiProviderRegistry` finds all of them, also those of plugins, and hands out the right one.

| Package | Content |
|---|---|
| `api` | `ApiProviderRegistry`, `ExternalApiProvider`, `ApiDomain`, `OpenValue`, `HttpJson`. |
| `api.game` | `AbstractGameApiProvider` and the built in metadata providers. `TitleSimilarity` rates how well a found title matches a folder name. `ProviderGame` is the provider independent result. |
| `api.gif` | `AbstractGifApiProvider` and the built in GIF provider. |
| `api.runtime` | `AbstractRuntimeApiProvider` and the provider for release pages of code repositories. |
| `api.dto` | Result records of searches. |

![Package api](../../diagrams/backend-api.svg)

![Package api.game](../../diagrams/backend-api-game.svg)

<!-- page nav -->

---

[‹ Core packages](core-packages.md) · [Contents](../README.md) · [Users and social ›](social-users.md) · [Deutsch](../../de/backend/game-management.md)
