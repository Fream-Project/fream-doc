# Tests und Diagnose

## Rust-Tests

Die Unit-Tests des Kerns liegen in `fream-client/src-tauri/tests/` und spiegeln die Ordner von `src/`. Jede Testdatei wird mit `#[path]` in ihr Modul gezogen, damit Tests private Funktionen erreichen.

```bash
cd fream-client/src-tauri
cargo test --lib
```

Manche Tests sind mit `#[ignore]` markiert, weil sie ein echtes Spiel, eine Vorlage oder einen laufenden Server brauchen. Sie lesen ihre Eingaben aus Umgebungsvariablen.

```bash
FREAM_TEST_PLAN=<plan.json> cargo test --lib example_plan_resolves -- --ignored --nocapture
```

| Bereich | Beispiele |
|---|---|
| Execution Plans | Platzhalter, Fehler mit Vorschlägen, Lobby-Schritte, Hintergrundbefehle, Pfad-Variablen |
| Startoptionen | `%command%`, Umgebungsvariablen, Wrapper |
| Downloads | Wiederholungen, Pausieren, Thread-Anzahl live, beschädigte Archive, sicheres Entpacken von Zip-Archiven |
| Spielstände | zwei Geräte gegen eine nachgebaute Cloud, Konflikte, Archive pro Gerät, Sicherheit beim Entpacken |
| Multiplayer | Game Bridge mit einem echten TCP-Client als Emulator, numerische IDs |
| Plugins | Cache, Pfade im Protokoll, Starter für native Programme |
| Bildschirmübertragung | Eingaberechte im Statuspaket, gleiche Regeln bei Streamendem und Zuschauer, Zuordnung der Controller |

Der Aufnahme-Helfer hat eigene Tests, etwa zur Erkennung schwarzer Bilder.

```bash
cd fream-client/fream-capture
cargo test --release
```

## Prüfungen im Frontend

```bash
cd fream-client
npm run check
```

führt `svelte-check` mit TypeScript über alle Komponenten aus. Es muss null Fehler melden.

## Tests der Stream-Logik

```bash
cd fream-client
npm run test:stream
```

führt die Tests in `fream-client/tests/stream/` mit dem Test-Runner von Node aus. Sie prüfen, welche Eingaben ein Zuschauer erfasst und überträgt, die Tastenkürzel im Zuschauerfenster und die Schritte bei schwarzem Bild.

## Ende-zu-Ende-Tests der Bildübertragung

```bash
cd fream-client
tests/stream-e2e/run.sh
```

startet mit `dbus-run-session` und `mutter --headless` einen unsichtbaren Desktop. Der laufende Desktop bleibt unberührt.

| Teil | Prüfung |
|---|---|
| Aufnahme | Der echte `fream-capture` nimmt den virtuellen Monitor über Mutter ScreenCast auf. Geprüft werden der Wechsel zwischen Spiel und Anwendung, eine schwarze Quelle mit Flag und die Antwort auf Bildanforderungen bei ruhendem Bild, jeweils mit H.264 und MJPEG. Jedes Bild wird erneut dekodiert und vermessen. |
| Zuschauer | Der echte `streamClient.ts` läuft in WebKitGTK und erhält eine Aufnahme über den lokalen WebSocket. Geprüft werden Anzeige, Paketverlust, schwarze Bilder mit und ohne Flag, beschädigte Daten und die Eingaberechte bis zu den Paketen, die beim Streamenden ankommen. |

Benötigt werden mutter, GStreamer mit `videotestsrc`, `ximagesink`, `avdec_h264` und `jpegdec`, Python mit dbus, gi, Xlib und websockets sowie Node.js mit den Paketen des Clients.

## Logs

| Log | Wo |
|---|---|
| Client-Terminal | stdout des Clients. Zeilen haben Präfixe wie `[ExecutionRunner]`, `[RunManager]`, `[GameBridge]`, `[Overlay]`. |
| Logs des Clients | `<Speicher>/Client/logs/<Art>/`, zum Beispiel `stream/` mit einer Datei pro Sitzung und Gerät für Remote Play und Bildschirmübertragung. |
| Spiel-Logs | `<Speicher>/<Server>/<Nutzer>/logs/`. |
| Aufnahme-Helfer | `<Speicher>/Client/logs/capture/capture-helper.log`. |
| UI-Blockaden | `[jank]` Zeilen im Terminal, wenn die Oberfläche länger als 250 ms blockiert war. |

<!-- page nav -->

---

[‹ Moduldiagramme](diagrams.md) · [Inhalt](../README.md) · [Was Plugins können ›](../plugins/overview.md) · [English](../../en/client/testing.md)
