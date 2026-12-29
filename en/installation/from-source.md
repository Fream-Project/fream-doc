# Build from source

Fream consists of several repositories. They are cloned next to each other into one folder, where some tests and the documentation build find each other.

| Repository | Content |
|---|---|
| `fream-backend` | Maven project with `fream-plugin-api` and `fream-server`, the admin panel in `fream-server/admin_frontend/` and `fream-packer.sh`, which packs game folders into chunks |
| `fream-client` | Client with `src/` (SvelteKit), `src-tauri/` (Rust) and `fream-capture/` (capture helper) |
| `fream-plugin-*` | One repository per plugin |
| `fream-example-*` | Templates for own plugins |
| `fream-steam-emulator` | Fream build of the Steam API emulator |
| `fream-doc` | This documentation as Markdown with its tools |

## Server

A JDK 26 and Node.js with npm for the admin panel are required. The Maven wrapper is part of the repository and downloads Maven 3.9.16.

```bash
cd fream-backend
./mvnw install
```

The result is `fream-server/target/fream-<version>.jar`, for example `fream-0.8.0.jar`. `install` also puts `fream-plugin-api` into the local Maven repository, where the plugins find it. The build runs all tests, `-DskipTests` skips them. Single modules can be built with `-pl`.

```bash
./mvnw -pl fream-server -am package
```

For work on the admin panel, `npm run dev` in `fream-server/admin_frontend` starts a Vite server that forwards requests to `/api` to the running server. Its address is in `.env.dev`. The file is not in the repository and is created as a copy of `.env.example`.

```bash
cd fream-server/admin_frontend
cp .env.example .env.dev
npm run dev
```

Without `.env.dev` the Vite server answers the requests itself, and the login fails with `404 Not Found`.

## Client

Required are Rust (stable), Node.js 22.17 or newer with npm, the build dependencies of Tauri 2 for Linux (WebKitGTK, GTK, libsoup) and, for the capture helper, the GStreamer development packages.

```bash
cd fream-client
npm install
npm run build:capture       # capture helper, once and after changes
npm run tauri dev           # development with hot reload
npm run tauri build         # packages in src-tauri/target/release/bundle/
```

`npm run build:appimage` builds the AppImage in an Ubuntu 24.04 container with podman, so it also runs on systems with an older glibc from 2.39. The result is in `appimage/out/`. With `CONTAINER=docker`, docker is used instead.

## Steam emulator

See [Building and using](../steam-emulator/building.md).

## Documentation

Parts of the documentation are generated from the code. Run the build after every change.

```bash
cd fream-doc
python3 tools/build.py
```

It reads the code from `fream-backend` and `fream-client` next to it and generates the diagrams and the API reference. See [Contributing and docs](../project/contributing.md).

<!-- page nav -->

---

[‹ Client on Linux](client-linux.md) · [Contents](../README.md) · [Updates and backups ›](update-backup.md) · [Deutsch](../../de/installation/from-source.md)
