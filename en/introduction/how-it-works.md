# How Fream works

![Components of Fream and their connections](../../diagrams/overview-architecture.svg)

## Server and clients

The **server** is the central instance. It manages games, users and rights, the database, the media files and the game folders. All functions are available through a REST API under `/api`, which is used by both the admin panel and the clients.

The **client** runs on the device of the player and is connected to one server at a time. Server and account can be switched. All data of the client is stored in a storage folder chosen by the player, separated by server and user.

> **Note**
>
> The client is only available for Linux. The source code of Fream is source available. Fream supports free software, so clients for proprietary operating systems are currently not planned. Linux-based operating systems are the free alternative. They are independently developed, free of charge and under the control of their users. Third-party clients for other operating systems are possible, but have to use the REST API of the server. See [Using the API](../administration/api.md).

## Games

A **game** is a folder in a library on the server. The folder holds the game in chunks and a manifest with checksums. Both can be created with the script `fream-packer.sh`. The client downloads the chunks, verifies them and reassembles the game while unpacking.

The **catalog** contains all games a user may see. The **library** of a user contains the games the user added. Only games in the library can be downloaded and launched.

## Executors and runtimes

How a game is launched is defined by its **executor**. It consists of three parts.

| Part | Description |
|---|---|
| Operator | Native or with runtimes. |
| Runtimes | Required tools in a fixed order, such as a compatibility layer, an emulator or files, for example a firmware. |
| Execution plan | The steps the client runs. |

A **runtime** is a file on the server, either a release from a source or an upload. Clients download each runtime once and use it for all games.

Every game is linked to one or more executors. If there are several, the user can pick one at any time, as long as it is compatible with the operating system. On its own the client picks an executor whose runtimes are already installed, otherwise the first compatible one.

## Execution plans

An execution plan is a list of steps, each assigned to a **phase**.

| Phase | When |
|---|---|
| `ON_RUNTIME_INSTALL` | after a runtime was downloaded |
| `ON_GAME_INSTALL` | once after a game was installed |
| `ON_GAME_START` | at every launch, the last command starts the game |
| `ON_MULTIPLAYER_LOBBY_CHANGE` | when joining or leaving a lobby while the game runs |
| `ON_GAME_CLOSE` | after the game exited |
| `ON_GAME_UNINSTALL` | when the game is removed |
| `ON_RUNTIME_UNINSTALL` | when a runtime is removed |

Steps create folders, write files, unpack archives, install redistributables or run commands. **Placeholders** such as `{GAME_DIR}`, `{PREFIX_PATH}` or `{RUNTIME_PATH_0}` are replaced by the client right before a step runs. Details are in [Execution plans](../administration/execution-plans.md).

## Rights

Every user has one or more **roles** that allow or deny **rights** and set **limits**. User specific adjustments take precedence over all roles, content rights control the visibility of libraries and tags. The server checks rights on every request, and the clients hide functions a user may not use. See [Roles and rights](../administration/roles-rights.md).

## Peer to peer

Multiplayer, voice chats and Remote Play run directly between the clients. The server brokers the connections through a WebSocket and only relays packets when no direct connection can be established.

## Plugins

Plugins can extend the server as well as the client. A server plugin is a Java jar that the server loads at startup. A client part consists of web pages, styles or scripts that the client downloads and runs. Signatures and user consent can protect against unwanted code. See [What plugins can do](../plugins/overview.md).

<!-- page nav -->

---

[‹ Features](features.md) · [Contents](../README.md) · [Glossary ›](glossary.md) · [Deutsch](../../de/introduction/how-it-works.md)
