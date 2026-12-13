# Overlay im Spiel

Das Overlay blendet Fream über einem laufenden Spiel ein, mit Chat, Freunden, Lobbys, Webbrowser, angehefteten Fenstern und Leistungswerten. Es öffnet sich standardmäßig mit Shift+Tab oder der Guide-Taste in der Mitte des Controllers. Beide lassen sich in den Einstellungen ändern, am Controller auch als Kombination aus bis zu vier Tasten.

## Bedienung mit dem Controller

Solange das Overlay offen ist, schickt der Client die Controller-Navigation an das Overlay statt an seine eigenen Fenster.

| Taste | Wirkung |
|---|---|
| Steuerkreuz, linker Stick, A, B, rechter Stick, LT, RT | Wie im Client, in der Leiste und den Knöpfen des Overlays oder auf der Seite des Fensters, das den Controller hat |
| Y | Betritt das vorderste Fenster oder verlässt das aktuelle |
| LB, RB | Vorheriges oder nächstes offenes Fenster bekommt den Controller |
| B im Overlay selbst | Schließt das Overlay |
| B in einem Fenster | Zurück, wie im Client. Gibt es nichts zu schließen und keine vorherige Seite, geht der Controller zurück an das Overlay. |

Das Fenster mit dem Controller hat einen blauen Rahmen. Der Webbrowser und die Seiten von Plugins selbst lassen sich nicht mit dem Controller bedienen.

Die Einstellung **Controller nur für das Overlay**, standardmäßig an, sperrt die Controller, solange das Overlay offen ist. Der Client greift dazu exklusiv auf die Eventgeräte der Controller zu (`EVIOCGRAB`), andere Programme bekommen in dieser Zeit keine Eingaben. Ein Spiel, das den Controller direkt als HID-Gerät liest, bekommt sie trotzdem. Einen virtuellen Controller wie bei Steam bräuchte es nur, um auch diese Spiele zu sperren.

## Aufbau

Damit ein Fenster über einem Vollbildspiel erscheinen kann, startet Fream-Spiele in **gamescope**.

- Auf einem normalen Desktop läuft das Spiel in einem verschachtelten gamescope Fenster auf dem Bildschirm des Fream-Hauptfensters.
- Läuft Fream bereits in einer gamescope Sitzung, nutzt das Overlay diese Sitzung.
- Remote-Play-Spiele laufen in einem unsichtbaren gamescope und haben kein Overlay.

Das Overlay ist ein **zweiter Prozess desselben Programms**, der pro Spiel mit der Umgebungsvariable `FREAM_OVERLAY_SOCKET` gestartet wird. Er zeigt ein transparentes Vollbildfenster mit der Route `/overlay`, das gamescope über dem Spiel darstellt.

Innerhalb der gamescope Sitzung laufen zwei Xwayland-Server, einer für das Overlay und einer für das Spiel. Dadurch behält das Spiel den Eingabefokus, solange das Overlay geschlossen ist, und Vollbildspiele minimieren sich beim Öffnen nicht.

## Verbindung zum Client

Das Overlay dient als entfernte Oberfläche des Clients. Beide kommunizieren über einen Unix-Socket mit einem JSON-Objekt pro Zeile (`overlay/bridge.rs`). Commands einer Overlay-Seite werden im Client ausgeführt, die Antwort kommt auf demselben Weg zurück, und Events des Clients werden in das Overlay gespiegelt. Overlay-Seiten sehen dadurch denselben Stand wie das Hauptfenster, ohne eigenen Login. Nur die eigenen Commands des Overlay-Prozesses laufen im Overlay selbst, etwa für Fenster, Browser und Tastenkombination. Die Liste steht in `src/app.html` und muss zu `overlay/app.rs` passen. Einstellungen wie **Controller nur für das Overlay** wirken dadurch auch aus dem Einstellungsfenster des Overlays sofort.

## Module

| Datei | Aufgabe |
|---|---|
| `overlay/host.rs` | Clientseite. Legt fest, wie ein Spiel für das Overlay gestartet wird, startet den Overlay-Prozess und bedient dessen Verbindung. |
| `overlay/app.rs` | Overlay-Prozess mit Fenster und Event-Schleife |
| `overlay/x11.rs` | Kennzeichnet das Fenster für gamescope als Overlay, setzt beim Öffnen den Eingabefokus und stellt minimierte Spielfenster wieder her |
| `overlay/browser.rs` | Webbrowser mit Tabs, eine Webview pro Tab |
| `overlay/hotkey.rs` | Tastenkombination aus Modifiern und physischer Taste |
| `overlay/pad_hotkey.rs` | Controllertaste oder Tastenkombination am Controller. Der Client liest die Controller und schickt dem Overlay beim Drücken `Toggle` über die Verbindung. Bei offenem Overlay schickt er ihm die Controller-Navigation und sperrt die Controller für das Spiel. |
| `system/perf.rs` | CPU, GPU, Speicher und Akkuwerte aus den Schnittstellen des Kernels |
| `system/vkfps.rs` | Vulkan-Layer von Fream zur Messung der Bildzeit für die FPS-Anzeige. Im Client eingebaut und nur bei Spielen mit Overlay aktiv. |
| `system/screen.rs` | Tatsächliche Auflösung des Bildschirms, auf dem das Spiel startet |

## Voraussetzungen

gamescope muss installiert sein. Ohne gamescope starten Spiele ohne Overlay. In den Einstellungen des Clients lässt sich prüfen, ob gamescope installiert ist. Fehlt es, zeigen die Einstellungen einen Hinweis.

<!-- page nav -->

---

[‹ Multiplayer, Sprachchats und Remote Play](multiplayer-streaming.md) · [Inhalt](../README.md) · [Plugin-Host ›](plugin-host.md) · [English](../../en/client/overlay.md)
