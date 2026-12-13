# What is Fream

Fream is a self hosted platform for a personal game collection. The Fream server runs on a private machine or server and manages the games, user accounts and data. The Fream client runs on the Linux devices of the players. It shows the games, downloads them, keeps saves in sync and starts them with the right tools.

Beyond that, Fream offers many features on the self hosted server.

- catalog and library with covers, trailers and descriptions
- downloads in chunks with pause and resume
- launch configurations for native games, compatibility layers and emulators
- cloud saves with versions and conflict handling
- friends, profiles, chat, comments and voice chats
- multiplayer lobbies that connect players in a virtual LAN
- Remote Play between devices
- an in game overlay
- plugins for server and client

## Components

| Component | Description |
|---|---|
| Fream Server | Manages games, users and data and provides the REST API and the admin panel. Java with Spring Boot. |
| Admin Panel | Web interface of the server for libraries, executors, runtimes, users, roles, settings and plugins. |
| Fream Client | Desktop application for Linux based on Tauri. The core is written in Rust, the interface in SvelteKit. |
| Fream Steam Emulator | Modified build of an open source emulator of the Steam API. Connects games that expect Steam with Fream, for example for invites. |
| Plugins | Extensions for server and client, such as additional endpoints, providers, pages or themes. |

> **Note**
>
> Fream is in active development. This documentation describes version 0.7.0.

## Further reading

- [Features](features.md) gives a complete overview.
- [How Fream works](how-it-works.md) describes games, executors, runtimes and execution plans.
- [Quick Start](../quick-start.md) walks through the first setup.

<!-- page nav -->

---

[Contents](../README.md) · [Features ›](features.md) · [Deutsch](../../de/introduction/what-is-fream.md)
