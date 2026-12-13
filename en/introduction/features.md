# Features

Each area is described in detail in its own chapter.

## Games and library

| Feature | Description |
|---|---|
| Libraries | Folders on the server with one subfolder per game. Each game folder holds the game packed into chunks by `fream-packer.sh`. A scan detects new and removed folders and loads the metadata of new games. |
| Metadata | Title, description, year, genres, cover, logo, banner, screenshots and trailers come from metadata providers and can be adjusted in the admin panel. |
| Catalog and library | The catalog shows all games a user may see. Games are added to the own library with one click. Without the right for the catalog, only the own library is visible. |
| Tags | Tags group games. The rights management can hide games with certain tags from individual users. |
| Downloads | Parallel downloads with SHA256 checks, pause and resume, automatic retries, and a speed limit and thread count that can be changed at runtime. Games can also be imported from a local folder. |

## Launching games

| Feature | Description |
|---|---|
| Executors | Define how a game starts, natively or through runtimes such as a compatibility layer or an emulator. |
| Execution plans | Steps for install, launch, lobby changes, exit and uninstall. Placeholders like `{GAME_EXE}` or `{PREFIX_PATH}` are filled in by the client. |
| Runtimes | Downloaded once per device and shared by all games. |
| Launch options | Arguments per game, with `%command%` also environment variables and wrappers. |

## Cloud saves

Saves are versioned per save entry in the storage of the Fream server. Entries can be folders or single files, can be shared between games or belong to a single device. The client detects conflicts before the launch and after the end of a game session. The user decides how to proceed. A limit per role defines how many older versions are kept.

## Social

> **Note**
>
> Text and voice chats as well as video streams are not end to end encrypted. Text chats go through the server and are stored there, the connection to the server is only encrypted with HTTPS. Voice and video streams run unencrypted peer to peer or through the server as relay and are not stored.

Fream offers profiles with picture, animated frame, background and card background, friends and friend requests, user search, direct and group chats with attachments and GIFs, comments on games and profiles, and shows friends which game is being played.

## Multiplayer, voice chats and Remote Play

| Feature | Description |
|---|---|
| Lobbies | Every member gets an address in a virtual LAN, so games can find each other as in a local network. Clients connect peer to peer and fall back to a relay through the server when needed. |
| Voice and screen | Voice chats and screen sharing within a lobby. They also run over the P2P or relay connection. |
| Game invites | With the Fream Steam Emulator, an invite inside a game opens a Fream window. The friend accepts in the chat and the game joins. |
| Remote Play | One device runs the game in the background and streams picture and sound to another device. Controller, keyboard and mouse input is sent back. |

## Client

- in game overlay with Fream pages, web browser, pinned windows and performance values, opened with Shift+Tab or the guide button of the controller by default (requires [gamescope](https://github.com/ValveSoftware/gamescope))
- controller navigation throughout the client and in the overlay
- Quick Connect for logging in devices without a keyboard by code
- device commands, for example to start a download or a game for Remote Play on another own device
- interface in German and English

## Administration

- admin panel for libraries, games, executors, runtimes, users, roles, settings, SSO and plugins
- roles with rights and limits, personal adjustments per user, content rights for libraries and tags
- login with name and password, Quick Connect and OpenID Connect with group mappings

## Plugins

- server plugins in Java for endpoints, providers, settings, rights and own database tables
- client parts in four levels, from isolated pages to own native programs
- signatures, repositories with auto update, and user consent for every version

<!-- page nav -->

---

[‹ What is Fream](what-is-fream.md) · [Contents](../README.md) · [How Fream works ›](how-it-works.md) · [Deutsch](../../de/introduction/features.md)
