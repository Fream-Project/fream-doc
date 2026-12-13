# Library, download and launch

## Local library

The client keeps one library per **scope**, consisting of storage folder, server and user. Without a storage folder no install starts. The game page then shows a hint with a link to the settings.

| Folder | Content |
|---|---|
| `games/<game id>/` | Installed game |
| `prefixes/<game id>/` | Prefix of the game, if the plan uses one |
| `tmp/<game id>/` | Chunks of running downloads and imports |
| `compatibilitytools.d/` | One folder per runtime and version |
| `metadata/` | Additional data, such as the avatar for `{USER_AVATAR}` |
| `logs/` | Game logs |

`ConfigStore` (Rust) stores per game the selected executor, the launch options, the install state and the state of each save archive. Executors and plans exist per library, either as copy from the server or as local adjustment.

Every ten seconds and when the window gets focus, the client compares the folders with the configs. A manually created game folder counts as installed, a missing or empty one as not installed. Running downloads, imports and uninstalls are left untouched.

## Download

![Download of a game](../../diagrams/sequence-download.svg)

1. The client loads the manifest of the game.
2. Several workers download the chunks in parallel and verify each SHA256 checksum.
3. Failed chunks are requested again after 1, 5, 10, 30 and 60 seconds. Network errors, timeouts and the status codes 5xx, 408 and 429 count as temporary. Errors such as 404 or a full disk abort immediately.
4. After the last chunk the client unpacks the game into the game folder.
5. If all runtimes are present and set up for the executor, the steps of `ON_GAME_INSTALL` run afterwards, otherwise at the first launch. If a step fails, the client removes the new prefix, the first launch then repeats the steps and shows the error. The event `game-installed` informs the windows.

Thread count and speed limit take effect immediately. Additional threads start new workers, with fewer threads surplus workers stop before their next chunk. Pausing also applies during a running request or retry wait.

An **import** reads the chunks from a local folder instead of the server, with the same checks, and can delete them after unpacking.

Before the first launch the client checks which runtimes the executor needs. Missing ones are downloaded through `GET /api/media/{mediaId}`, followed by `ON_RUNTIME_INSTALL`. A runtime also counts as missing if it is downloaded but the `ON_RUNTIME_INSTALL` steps of this executor never ran for it or ran in an older state. For this `library.json` lists under `setups` of each runtime the executor id with a hash of its steps.

## Launch

![Launch of a game](../../diagrams/sequence-game-start.svg)

`launch_game` runs these steps.

1. Load config, executor and plan. A local plan takes precedence over the server copy.
2. Check that the game is installed, the runtimes are complete and set up for the executor and the start file exists.
3. Create the prefix and run `ON_GAME_INSTALL` if needed. On failure the incomplete prefix is removed.
4. Sync cloud saves. On a conflict the launch aborts, the caller asks the user and starts again with the decision.
5. Build placeholders and environment variables and include the launch options of the user.
6. Run the steps of `ON_GAME_START`. Background commands are started and recorded, the last applicable command starts the game.
7. With the overlay enabled, the game runs in a gamescope session on the screen of the main window, for Remote Play in an invisible gamescope with the resolution of the viewer.
8. Report the playing state to the server.

While a game runs, the client holds an inhibition through `org.freedesktop.ScreenSaver`. Screensaver, screen lock and automatic suspend stay off until the game ends. Desktops without this service, such as a gamescope session, are left unchanged.

After the game exits, the client stops the background commands with SIGTERM and after two seconds with SIGKILL, runs `ON_GAME_CLOSE`, uploads changed saves and reports the end to the server. Upload problems appear as a notification.

If a lobby is joined or left while the game runs, `ON_MULTIPLAYER_LOBBY_CHANGE` runs with the new lobby values.

## Plan errors

Plan errors reach the frontend as `LaunchError::PlanFailed` with phase, step number, field, template and cause. `lib/planError.ts` turns them into a message in the language of the user. The terminal shows matching lines with `[ExecutionRunner ERROR]` and `[RunManager ERROR]`.

<!-- page nav -->

---

[‹ Core (Rust)](rust-core.md) · [Contents](../README.md) · [Multiplayer, voice chats and Remote Play ›](multiplayer-streaming.md) · [Deutsch](../../de/client/library-launch.md)
