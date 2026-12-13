# Structure of the client

The Fream client is a desktop application based on **Tauri 2**. Frontend and core run in a shared process.

| Part | Folder | Technology | Task |
|---|---|---|---|
| Frontend | `fream-client/src/` | SvelteKit (TypeScript, Svelte 5) | User interface with pages, dialogs and windows. Talks to the server with `fetch` and to the core with Tauri commands. |
| Core | `fream-client/src-tauri/` | Rust | System level tasks such as downloads, file access, game launches, execution plans, saves, network devices, streaming, controllers, overlay and plugin programs |

Screen capture and video encoding are handled by the capture helper `fream-client/fream-capture/`, a separate Rust program with GStreamer that ships with the client as a sidecar.

## Communication

| Channel | Description |
|---|---|
| Commands | The frontend calls functions of the core with `invoke('launch_game', {...})`. Every command is a Rust function marked `#[tauri::command]` and registered in `src-tauri/src/lib.rs`. |
| Events | The core sends events to the windows, for example download progress or `game-installed`. Own events use names like `fream://pad-nav`. |
| REST API | The frontend calls the API of the server directly. The core uses it with the same token for downloads, plan sync, saves and avatars. |

## Windows

| Window | Content |
|---|---|
| Main window | All pages of the client |
| `chat-window` | Chat as a separate window |
| `multiplayer-window` | Lobbies, voice and members |
| `game-invite-window` | Invite dialog when a game requests it and no overlay is running |
| `stream-viewer-window`, `stream-self-view-window` | Viewer for screen sharing and Remote Play and preview of the own stream |
| Overlay | Separate process of the same program inside the gamescope session of a game, see [In game overlay](overlay.md) |

## Data storage

| Data | Location |
|---|---|
| Login | Server address, token and expiry in the local storage of the web view |
| Storage folder | Chosen by the user. One subfolder per server and user with games, prefixes, runtimes, configs and logs, plus `Client/` for the logs of the client |
| Device | `device.json` in the config folder of the app with device ID and name |
| Plugin cache | Client parts of plugins in the data folder of the app, per server, plugin and version |

## Source code by area

| Area | Frontend | Core |
|---|---|---|
| Library, downloads, launch | `routes/screens/library`, `downloads`, `lib/tauri/library.ts`, `lib/stores/downloadStore.ts` | `library/` |
| Social, chat, profiles | `routes/screens/chat`, `profile`, `lib/components/Chat.svelte` | No part of its own, the frontend uses the REST API of the server directly |
| Multiplayer, voice chats | `lib/components/Multiplayer.svelte`, `lib/api/multiplayer.ts` | `multiplayer/` |
| Streaming, Remote Play | `lib/stream/`, `lib/components/stream/` | `streaming/`, `input/` |
| Overlay | `routes/overlay`, `lib/components/overlay/` | `overlay/` |
| Plugins | `lib/plugins/`, `lib/components/plugins/` | `plugins/` |
| System | `lib/uiDiagnostics.ts`, `lib/padNav.ts` | `system/`, `input/ui_nav.rs` |

The files of all folders are shown in the [module diagrams](diagrams.md).

<!-- page nav -->

---

[‹ Tests](../backend/testing.md) · [Contents](../README.md) · [Frontend (SvelteKit) ›](frontend.md) · [Deutsch](../../de/client/overview.md)
