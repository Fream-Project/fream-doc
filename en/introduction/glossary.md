# Glossary

| Term | Meaning |
|---|---|
| Admin Panel | Web interface of the server for administrators. |
| Archive (save) | All versions of a backed up save entry on the server. |
| Catalog | All games a user may see on the server. |
| Chunk | Part of a packed game. The client downloads and verifies each chunk separately. |
| Client part | Part of a plugin that runs in the Fream client. |
| Content right | Right per library (`content.library.<id>`) or per tag (`content.tag.<id>`). |
| Execution plan | List of steps per phase for installing, launching and closing a game. |
| Executor | Defines how a game starts. Consists of operator, runtimes and execution plan. |
| Game bridge | Local connection between a running game and the Fream client, for example for invites. |
| Library (server) | Folder on the server with one subfolder per game. |
| Library (user) | The games a user added. Only these can be downloaded. |
| Limit | Numeric value per user set by roles, for example the maximum size of chat attachments. |
| Lobby | Virtual network of players in which every member gets an address. |
| Manifest | File `manifest.sha256` of a game with checksum and name of every chunk. |
| Operator | Part of an executor, native or with runtimes. |
| Overlay | Fream window on top of a running game. |
| Phase | Point in time at which a step of an execution plan runs. |
| Placeholder | Name in braces like `{GAME_DIR}` that the client replaces before a step runs. |
| Prefix | Folder per game for data of a compatibility layer or emulator (`{PREFIX_PATH}`). |
| Relay | Forwarding of packets through the server when no direct connection is possible. |
| Remote Play | Streaming and playing a game on another device. |
| Right | Permission for an action, for example `chat.use`. |
| Role | Named set of rights and limits with a priority. |
| Runtime | Tool or file a game requires, such as a compatibility layer, an emulator or firmware. |
| Save entry | Location on the device whose content is synced with the cloud. |
| Staging | Plugin folder for new jars that are taken over at the next start. |
| Storage folder | Folder where the client stores all data, separated by server and user. |
| Versionkey | Checksum of a plugin version. User consents apply per versionkey. |

<!-- page nav -->

---

[‹ How Fream works](how-it-works.md) · [Contents](../README.md) · [Quick Start ›](../quick-start.md) · [Deutsch](../../de/introduction/glossary.md)
