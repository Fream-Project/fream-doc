# Aufbau des Clients

Der Fream Client ist eine Desktopanwendung auf Basis von **Tauri 2**. Frontend und Kern laufen in einem gemeinsamen Prozess.

| Teil | Ordner | Technik | Aufgabe |
|---|---|---|---|
| Frontend | `fream-client/src/` | SvelteKit (TypeScript, Svelte 5) | Oberfläche mit Seiten, Dialogen und Fenstern. Spricht per `fetch` mit dem Server und per Tauri-Commands mit dem Kern. |
| Kern | `fream-client/src-tauri/` | Rust | Systemnahe Aufgaben wie Downloads, Dateizugriffe, Spielstarts, Execution Plans, Spielstände, Netzwerkgeräte, Streaming, Controller, Overlay und Plugin-Programme |

Für Bildschirmaufnahme und Videokodierung kommt der Aufnahme-Helfer `fream-client/fream-capture/` hinzu, ein eigenes Rust-Programm mit GStreamer, das als Sidecar mit dem Client ausgeliefert wird.

## Kommunikation

| Weg | Beschreibung |
|---|---|
| Commands | Das Frontend ruft Funktionen des Kerns mit `invoke('launch_game', {...})` auf. Jeder Command ist eine Rust-Funktion mit `#[tauri::command]`, registriert in `src-tauri/src/lib.rs`. |
| Events | Der Kern sendet Events an die Fenster, etwa Download-Fortschritt oder `game-installed`. Eigene Events tragen Namen wie `fream://pad-nav`. |
| REST API | Das Frontend ruft die API des Servers direkt auf. Der Kern nutzt sie mit demselben Token für Downloads, Plan-Abgleich, Spielstände und Avatare. |

## Fenster

| Fenster | Inhalt |
|---|---|
| Hauptfenster | Alle Seiten des Clients |
| `chat-window` | Chat als eigenes Fenster |
| `multiplayer-window` | Lobbys, Sprache und Mitglieder |
| `game-invite-window` | Einladedialog, wenn ein Spiel ihn anfordert und kein Overlay läuft |
| `stream-viewer-window`, `stream-self-view-window` | Zuschauer für Bildschirmübertragung und Remote Play sowie Vorschau des eigenen Streams |
| Overlay | Eigener Prozess desselben Programms in der gamescope Sitzung eines Spiels, siehe [Overlay im Spiel](overlay.md) |

## Datenablage

| Daten | Ort |
|---|---|
| Login | Serveradresse, Token und Ablaufzeit im Local Storage der Webview |
| Speicherordner | Vom Nutzer gewählt. Ein Unterordner pro Server und Nutzer mit Spielen, Prefixen, Runtimes, Konfigurationen und Logs, dazu `Client/` für die Logs des Clients |
| Gerät | `device.json` im Konfigurationsordner der App mit Geräte-ID und Name |
| Plugin-Cache | Client-Teile von Plugins im Datenordner der App, pro Server, Plugin und Version |

## Quellcode nach Bereichen

| Bereich | Frontend | Kern |
|---|---|---|
| Bibliothek, Downloads, Start | `routes/screens/library`, `downloads`, `lib/tauri/library.ts`, `lib/stores/downloadStore.ts` | `library/` |
| Social, Chat, Profile | `routes/screens/chat`, `profile`, `lib/components/Chat.svelte` | Kein eigener Teil, das Frontend nutzt direkt die REST API des Servers |
| Multiplayer, Sprachchats | `lib/components/Multiplayer.svelte`, `lib/api/multiplayer.ts` | `multiplayer/` |
| Streaming, Remote Play | `lib/stream/`, `lib/components/stream/` | `streaming/`, `input/` |
| Overlay | `routes/overlay`, `lib/components/overlay/` | `overlay/` |
| Plugins | `lib/plugins/`, `lib/components/plugins/` | `plugins/` |
| System | `lib/uiDiagnostics.ts`, `lib/padNav.ts` | `system/`, `input/ui_nav.rs` |

Die Dateien aller Ordner zeigen die [Moduldiagramme](diagrams.md).

<!-- page nav -->

---

[‹ Tests](../backend/testing.md) · [Inhalt](../README.md) · [Frontend (SvelteKit) ›](frontend.md) · [English](../../en/client/overview.md)
