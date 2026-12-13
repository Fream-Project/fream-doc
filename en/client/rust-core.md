# Core (Rust)

The core lives in `fream-client/src-tauri/src/`. `lib.rs` builds the Tauri app and registers the managed state, the protocol for plugin files, the setup tasks and all commands. When the program was started as overlay of a game, `lib.rs` runs the overlay instead.

## Modules

| Module | Task |
|---|---|
| `library` | Configs of games and executors, downloads, installation, execution plans, launching, launch options, placeholders, cloud saves, server sync. |
| `multiplayer` | Peer to peer connections (STUN, signaling, relay), the virtual LAN (`fream0`), voice chats, the game bridge. |
| `streaming` | Screen sharing and Remote Play with capture helper, protocol, frame assembly, game audio and session logs |
| `input` | Controllers read natively, virtual devices on the host, the input path into a headless game, controller navigation of the windows. |
| `overlay` | The overlay process, its bridge to the client, its web browser, the hotkey and controller button, the gamescope integration. |
| `plugins` | Cache and protocol for plugin client parts, the HTTP proxy of plugins, native plugin programs. |
| `system` | Host environment for started programs, device identity, client folder, screen size, keyboard layout, performance values, Wi Fi tuning, UI log. |

## Managed state

| State | Content |
|---|---|
| `ConfigStore` | Configs of games and executors per library. |
| `DownloadManager` | Running downloads and imports, worker count and speed limit. |
| `RunManager` | Running games with their process, prefix and background programs. |
| `OverlayHost` | Overlay processes per game and their bridges. |
| `NativeHost` | Running native plugin programs. |
| `CallManager`, `MultiplayerManager` | Voice chats and the virtual LAN. |
| `SyncManagerState` | Credentials for the sync loop with the server. |
| `GameBridge` | The local server of the game bridge. |

## Background tasks at the start

- the game bridge starts listening on a random local port
- leftover virtual audio outputs of a crashed Remote Play session are removed
- Wi Fi settings changed by a crashed Remote Play session are restored
- the sync loop with the server starts (plans, heartbeats)

When the app exits, all native plugin programs are stopped.

## Commands

The frontend reaches the core through nearly 100 commands, grouped by area.

| Group | Examples |
|---|---|
| Library | `init_library_storage`, `verify_library`, `get_game_config`, `update_game_config`, `uninstall_game`, `reinitialize_game` |
| Downloads | `start_download`, `start_runtime_download`, `pause_download`, `cancel_download`, `start_import`, `set_download_settings` |
| Launch | `check_game_readiness`, `launch_game`, `stop_game`, `running_games`, `executor_missing_runtimes`, `run_installer_in_prefix` |
| Saves | `sync_savegames`, `list_save_entries`, `restore_save_version`, `apply_save_version` |
| Executors | `list_executors`, `save_local_executor`, `sync_executor_plan`, `sync_all_executors` |
| Multiplayer | `start_multiplayer_session`, `stop_multiplayer_session`, `update_multiplayer_peers`, `ping_multiplayer_peer` |
| Streaming | `start_screen_stream`, `start_remote_play_host`, `start_remote_play_client`, `send_remote_input` |
| Overlay | `overlay_set_enabled`, `overlay_set_hotkey`, `overlay_set_pad_hotkey`, `overlay_set_pad_exclusive`, `overlay_info` |
| Plugins | `plugin_install`, `plugin_http`, `plugin_native_start`, `plugin_native_send` |
| Game bridge | `game_bridge_join`, `game_bridge_state` |

The diagrams below list the commands of each module, marked with `cmd`.

## Diagrams

![Rust root](../../diagrams/client-rust-root.svg)

![Module library](../../diagrams/client-rust-library.svg)

![Module multiplayer](../../diagrams/client-rust-multiplayer.svg)

![Module streaming](../../diagrams/client-rust-streaming.svg)

![Module input](../../diagrams/client-rust-input.svg)

![Module overlay](../../diagrams/client-rust-overlay.svg)

![Module plugins](../../diagrams/client-rust-plugins.svg)

![Module system](../../diagrams/client-rust-system.svg)

<!-- page nav -->

---

[‹ Frontend (SvelteKit)](frontend.md) · [Contents](../README.md) · [Library, download and launch ›](library-launch.md) · [Deutsch](../../de/client/rust-core.md)
