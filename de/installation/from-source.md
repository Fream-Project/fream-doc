# Aus dem Quellcode bauen

Fream besteht aus mehreren Repositorys. Sie werden nebeneinander in einen Ordner geklont, dort finden einige Tests und der Build der Dokumentation die anderen Repositorys.

| Repository | Inhalt |
|---|---|
| `fream-backend` | Maven-Projekt mit `fream-plugin-api` und `fream-server`, dem Adminpanel in `fream-server/admin_frontend/` und `fream-packer.sh`, das Spielordner in Chunks packt |
| `fream-client` | Client mit `src/` (SvelteKit), `src-tauri/` (Rust) und `fream-capture/` (Aufnahme-Helfer) |
| `fream-plugin-*` | Ein Repository pro Plugin |
| `fream-example-*` | Vorlagen für eigene Plugins |
| `fream-steam-emulator` | Fream-Build des Steam-API-Emulators |
| `fream-doc` | Diese Dokumentation als Markdown mit ihren Werkzeugen |

## Server

Benötigt werden ein JDK 26 sowie Node.js mit npm für das Adminpanel. Der Maven Wrapper liegt im Repository und lädt Maven 3.9.16.

```bash
cd fream-backend
./mvnw install
```

Das Ergebnis liegt unter `fream-server/target/fream-<version>.jar`, bspw. `fream-0.8.0.jar`. `install` legt zusätzlich `fream-plugin-api` in das lokale Maven-Repository, dort finden die Plugins sie. Der Build führt alle Tests aus, `-DskipTests` überspringt sie. Einzelne Module lassen sich mit `-pl` bauen.

```bash
./mvnw -pl fream-server -am package
```

Für die Entwicklung am Adminpanel startet `npm run dev` in `fream-server/admin_frontend` einen Vite-Server, der Anfragen an `/api` an den laufenden Server weiterleitet. Dessen Adresse steht in `.env.dev`. Die Datei ist nicht im Repository und entsteht als Kopie von `.env.example`.

```bash
cd fream-server/admin_frontend
cp .env.example .env.dev
npm run dev
```

Fehlt `.env.dev`, beantwortet der Vite-Server die Anfragen selbst, und die Anmeldung scheitert mit `404 Not Found`.

## Client

Benötigt werden Rust (stable), Node.js ab 22.17 mit npm, die Build-Abhängigkeiten von Tauri 2 für Linux (WebKitGTK, GTK, libsoup) und für den Aufnahme-Helfer die GStreamer-Entwicklungspakete.

```bash
cd fream-client
npm install
npm run build:capture       # Aufnahme-Helfer, einmalig und nach Änderungen
npm run tauri dev           # Entwicklung mit Hot Reload
npm run tauri build         # Pakete in src-tauri/target/release/bundle/
```

`npm run build:appimage` baut das AppImage in einem Ubuntu 24.04 Container mit podman, sodass es auch auf Systemen mit älterer glibc ab 2.39 läuft. Das Ergebnis liegt in `appimage/out/`. Mit `CONTAINER=docker` wird docker verwendet.

## Steam Emulator

Siehe [Bauen und nutzen](../steam-emulator/building.md).

## Dokumentation

Teile der Dokumentation werden aus dem Code erzeugt. Nach jeder Änderung wird der Build ausgeführt.

```bash
cd fream-doc
python3 tools/build.py
```

Er liest den Code aus `fream-backend` und `fream-client` daneben und erzeugt die Diagramme und die API Reference. Siehe [Mitarbeiten und Doku](../project/contributing.md).

<!-- page nav -->

---

[‹ Client unter Linux](client-linux.md) · [Inhalt](../README.md) · [Updates und Backups ›](update-backup.md) · [English](../../en/installation/from-source.md)
