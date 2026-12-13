# Kern (Rust)

Der Kern liegt in `fream-client/src-tauri/src/`. `lib.rs` baut die Tauri-App und registriert den verwalteten Zustand, das Protokoll für Plugin-Dateien, die Setup-Aufgaben und alle Commands. Wurde das Programm als Overlay eines Spiels gestartet, führt `lib.rs` stattdessen das Overlay aus.

## Module

| Modul | Aufgabe |
|---|---|
| `library` | Konfigurationen von Spielen und Executoren, Downloads, Installation, Execution Plans, Starten, Startoptionen, Platzhalter, Cloud Saves, Abgleich mit dem Server. |
| `multiplayer` | Peer-to-Peer Verbindungen (STUN, Signaling, Relay), das virtuelle LAN (`fream0`), Sprachchats, die Game Bridge. |
| `streaming` | Bildschirmübertragung und Remote Play mit Aufnahme-Helfer, Protokoll, Zusammensetzen der Bilder, Spielton und Sitzungslogs |
| `input` | Controller nativ lesen, virtuelle Geräte auf dem Host, der Eingabeweg in ein unsichtbares Spiel, Controller-Navigation der Fenster. |
| `overlay` | Der Overlay-Prozess, seine Brücke zum Client, sein Webbrowser, die Tastenkombination und Controllertaste, die gamescope Anbindung. |
| `plugins` | Cache und Protokoll für Client-Teile von Plugins, der HTTP-Proxy für Plugins, native Plugin-Programme. |
| `system` | Umgebung für gestartete Programme, Geräteidentität, Client-Ordner, Bildschirmgröße, Tastaturlayout, Leistungswerte, WLAN-Tuning, UI-Log. |

## Verwalteter Zustand

| Zustand | Inhalt |
|---|---|
| `ConfigStore` | Konfigurationen von Spielen und Executoren pro Bibliothek. |
| `DownloadManager` | Laufende Downloads und Importe, Anzahl der Worker und Tempolimit. |
| `RunManager` | Laufende Spiele mit Prozess, Prefix und Hintergrundprogrammen. |
| `OverlayHost` | Overlay-Prozesse pro Spiel und ihre Brücken. |
| `NativeHost` | Laufende native Plugin-Programme. |
| `CallManager`, `MultiplayerManager` | Sprachchats und das virtuelle LAN. |
| `SyncManagerState` | Zugangsdaten für die Abgleichsschleife mit dem Server. |
| `GameBridge` | Der lokale Server der Game Bridge. |

## Hintergrundaufgaben beim Start

- die Game Bridge beginnt, auf einem zufälligen lokalen Port zu lauschen
- übrig gebliebene virtuelle Tonausgänge einer abgestürzten Remote-Play-Sitzung werden entfernt
- WLAN-Einstellungen, die eine abgestürzte Remote-Play-Sitzung geändert hat, werden zurückgesetzt
- die Abgleichsschleife mit dem Server startet (Plans, Heartbeats)

Beim Beenden der App werden alle nativen Plugin-Programme gestoppt.

## Commands

Das Frontend erreicht den Kern über fast 100 Commands, gruppiert nach Bereichen.

| Gruppe | Beispiele |
|---|---|
| Bibliothek | `init_library_storage`, `verify_library`, `get_game_config`, `update_game_config`, `uninstall_game`, `reinitialize_game` |
| Downloads | `start_download`, `start_runtime_download`, `pause_download`, `cancel_download`, `start_import`, `set_download_settings` |
| Start | `check_game_readiness`, `launch_game`, `stop_game`, `running_games`, `executor_missing_runtimes`, `run_installer_in_prefix` |
| Spielstände | `sync_savegames`, `list_save_entries`, `restore_save_version`, `apply_save_version` |
| Executoren | `list_executors`, `save_local_executor`, `sync_executor_plan`, `sync_all_executors` |
| Multiplayer | `start_multiplayer_session`, `stop_multiplayer_session`, `update_multiplayer_peers`, `ping_multiplayer_peer` |
| Streaming | `start_screen_stream`, `start_remote_play_host`, `start_remote_play_client`, `send_remote_input` |
| Overlay | `overlay_set_enabled`, `overlay_set_hotkey`, `overlay_set_pad_hotkey`, `overlay_set_pad_exclusive`, `overlay_info` |
| Plugins | `plugin_install`, `plugin_http`, `plugin_native_start`, `plugin_native_send` |
| Game Bridge | `game_bridge_join`, `game_bridge_state` |

Die Diagramme unten listen die Commands jedes Moduls, markiert mit `cmd`.

## Diagramme

![Rust-Wurzel](../../diagrams/client-rust-root.svg)

![Modul library](../../diagrams/client-rust-library.svg)

![Modul multiplayer](../../diagrams/client-rust-multiplayer.svg)

![Modul streaming](../../diagrams/client-rust-streaming.svg)

![Modul input](../../diagrams/client-rust-input.svg)

![Modul overlay](../../diagrams/client-rust-overlay.svg)

![Modul plugins](../../diagrams/client-rust-plugins.svg)

![Modul system](../../diagrams/client-rust-system.svg)

<!-- page nav -->

---

[‹ Frontend (SvelteKit)](frontend.md) · [Inhalt](../README.md) · [Bibliothek, Download und Start ›](library-launch.md) · [English](../../en/client/rust-core.md)
